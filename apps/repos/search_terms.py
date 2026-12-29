"""Turn what people type into the search box into something the catalog can answer."""

import re
from collections import Counter
from difflib import SequenceMatcher, get_close_matches

from django.core.cache import cache
from django.db.models import Case, F, FloatField, Q, Value, When
from django.db.models.functions import Ln

MAX_TERMS = 12
VOCABULARY_CACHE_KEY = "repos:search-vocabulary:v1"
VOCABULARY_CACHE_SECONDS = 6 * 60 * 60
VOCABULARY_TOPICS = 40_000
MIN_VOCABULARY_COUNT = 3
MIN_SPELLING_LENGTH = 4
SPELLING_CUTOFF = 0.82

QUERY_TERM = re.compile(r'"([^"]+)"|(\S+)')
GITHUB_QUERY = re.compile(
    r"^(?:https?://)?(?:www\.)?github\.com/([a-z0-9-]+)(?:/([a-z0-9_.-]+))?(?:[/?#]\S*)?$",
    re.IGNORECASE | re.ASCII,
)

# First path segments of github.com pages that are not accounts.
GITHUB_SITE_SECTIONS = frozenset(
    "about apps collections customer-stories enterprise events explore features issues login "
    "marketplace new notifications orgs pricing pulls search security settings signup sponsors "
    "stars topics trending users".split()
)


def github_query(q: str) -> tuple[str, str] | None:
    """Return (owner, repository) for a pasted GitHub address; repository can be empty."""
    match = GITHUB_QUERY.match(q.strip())
    if match is None or match[1].lower() in GITHUB_SITE_SECTIONS:
        return None
    return match[1], (match[2] or "").removesuffix(".git")


def search_terms(q: str) -> list[str]:
    """Split a query into words, keeping "quoted text" together."""
    terms = [(quoted or word).strip('" ') for quoted, word in QUERY_TERM.findall(q)]
    # Only punctuation left: search for it as typed instead of matching everything.
    return list(dict.fromkeys(term for term in terms if term))[:MAX_TERMS] or [q]


def every_term_filter(q: str, fields: tuple[str, ...]) -> Q:
    """Match rows where each term appears in at least one of the fields."""
    terms = search_terms(q)
    combined = Q()
    whole_words = False
    for term in terms:
        if len(terms) > 1 and len(term) <= 3 and term.isascii() and term.isalnum():
            # Next to other words, "go" should not match "mongodb".
            whole_words = True
            combined &= _any_field(fields, "iregex", rf"\m{term}s?\M")
        else:
            combined &= _any_field(fields, "icontains", term)
    if whole_words and '"' not in q:
        # Text that contains the query exactly as typed always matches.
        combined |= _any_field(fields, "icontains", q)
    return combined


def _word_pattern(text: str, pattern: str) -> str:
    """Match a regular expression for text as whole words, allowing a plural."""
    start = r"\m" if text[0].isalnum() else ""
    end = r"s?\M" if text[-1].isalnum() else ""
    return f"{start}{pattern}{end}"


def search_relevance(q: str):
    """Score a repository for a query: where the words appear, plus its popularity.

    Ln(stars) runs from 0 to about 13, so ten times the stars is worth about as much as
    the whole query appearing together in the description.
    """
    terms = search_terms(q)
    words = " ".join(terms).split()
    phrase = "[-_. ]?".join(re.escape(word) for word in words)
    signals = [
        (2.5, Q(owner__iregex=f"^{phrase}$")),
        (1.5, Q(name__iregex=f"^{phrase}$")),
        (1.5, Q(topics__contains=["-".join(words).lower()])),
    ]
    if len(words) > 1:
        whole_phrase = _word_pattern(words[0] + words[-1], phrase)
        signals.append((2.0, Q(description__iregex=whole_phrase)))
    for term in terms:
        pattern = _word_pattern(term, re.escape(term))
        for weight, field in ((2.0, "full_name"), (1.5, "topics"), (1.5, "description")):
            signals.append((weight / len(terms), Q(**{f"{field}__iregex": pattern})))
    score = Ln(F("stars") + 1.0)
    for weight, condition in signals:
        score += Case(
            When(condition, then=Value(weight)), default=Value(0.0), output_field=FloatField()
        )
    return score


def _any_field(fields: tuple[str, ...], lookup: str, value: str) -> Q:
    matches = Q()
    for field in fields:
        matches |= Q(**{f"{field}__{lookup}": value})
    return matches


def search_vocabulary() -> dict[str, int]:
    """Words used in repository topics, with how many repositories use each."""
    words = cache.get(VOCABULARY_CACHE_KEY)
    if words is None:
        from apps.repos.services import repository_json_value_counts

        counts = Counter()
        for topic in repository_json_value_counts("topics", limit=VOCABULARY_TOPICS):
            for word in str(topic["name"]).lower().split("-"):
                if len(word) >= MIN_SPELLING_LENGTH and word.isalpha():
                    counts[word] += topic["count"]
        words = {word: n for word, n in counts.items() if n >= MIN_VOCABULARY_COUNT}
        cache.set(VOCABULARY_CACHE_KEY, words, VOCABULARY_CACHE_SECONDS)
    return words


def spelling_suggestion(q: str) -> str:
    """Replace unknown words with the closest topic word; empty when nothing changes."""
    if '"' in q or github_query(q):
        return ""
    vocabulary = search_vocabulary()
    words = search_terms(q)
    corrected = []
    for word in words:
        lowered = word.lower()
        if len(lowered) >= MIN_SPELLING_LENGTH and lowered.isalpha() and lowered not in vocabulary:
            close = get_close_matches(lowered, vocabulary, n=5, cutoff=SPELLING_CUTOFF)
            if close:
                # Equally close words: prefer the one more repositories use.
                word = max(
                    close,
                    key=lambda item: (
                        round(SequenceMatcher(None, item, lowered).ratio(), 2),
                        vocabulary[item],
                    ),
                )
        corrected.append(word)
    return " ".join(corrected) if corrected != words else ""
