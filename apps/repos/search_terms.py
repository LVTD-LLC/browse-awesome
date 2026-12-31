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

# Words people add to a list search that say nothing about the list's subject.
LIST_FILLER_WORDS = frozenset(
    "a an and awesome best curated for github in list lists of the top with".split()
)
FEW_LISTS = 3
# Words that say what kind of thing is wanted, not what it is about.
GENERIC_WORDS = frozenset(
    "app apps application applications library libraries package packages plugin plugins "
    "program programs project projects resource resources software tool tools".split()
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


def subject_words(q: str) -> list[str]:
    """Drop generic words such as "apps" unless nothing else is left."""
    words = search_terms(q)
    return [word for word in words if word.lower() not in GENERIC_WORDS] or words


def _singular(word: str) -> str:
    lowered = word.lower()
    if len(word) <= 3 or not lowered.endswith("s") or lowered.endswith("ss"):
        return word
    return f"{word[:-3]}y" if len(word) > 4 and lowered.endswith("ies") else word[:-1]


def only_filler(q: str) -> bool:
    """Whether a list search names no subject, like "awesome" or "the best list"."""
    return all(term.lower() in LIST_FILLER_WORDS for term in search_terms(q))


def list_query(q: str) -> str:
    """Drop filler from a list search: "awesome linux apps" becomes "linux app".

    Matching allows a plural, so the singular finds both. Quoted text and searches made
    only of filler stay as typed.
    """
    if '"' in q:
        return q
    words = []
    for term in search_terms(q):
        word = re.sub(r"^awesome-(?=.)", "", term, flags=re.IGNORECASE)
        if word.lower() not in LIST_FILLER_WORDS:
            words.append(_singular(word))
    return " ".join(words) or q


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
    return _score(signals)


def _score(signals: list[tuple[float, Q]]):
    """Add the weight of every matching condition to the logarithm of the stars."""
    score = Ln(F("stars") + 1.0)
    for weight, condition in signals:
        score += Case(
            When(condition, then=Value(weight)), default=Value(0.0), output_field=FloatField()
        )
    return score


def list_search(q: str, awesome_lists) -> tuple[Q, object]:
    """Return a filter and a score for finding awesome lists.

    Generic words only affect the score, so "design tools" finds Awesome Design. Matches
    inside words come last, and only when few lists have the whole word. Words of up to three
    letters are inside too many others, so for them that happens only when nothing else matches.
    """
    fields = ("name", "description", "repo_full_name", "topics")
    words = list_query(q)
    subject = words if '"' in words else " ".join(subject_words(words))
    whole_words = Q()
    for term in search_terms(subject):
        whole_words &= _any_field(fields, "iregex", _list_word_pattern(term))
    matches = whole_words
    found = awesome_lists.filter(whole_words)[:FEW_LISTS].count()
    if not found or (found < FEW_LISTS and all(len(t) > 3 for t in search_terms(subject))):
        matches = whole_words | every_term_filter(subject, fields)
    score = _list_relevance(words, subject)
    return matches, score + Case(
        When(whole_words, then=Value(100.0)), default=Value(0.0), output_field=FloatField()
    )


def _list_word_pattern(term: str) -> str:
    """Match a whole word; "test" also finds "testing" and "hack" finds "hackers"."""
    if len(term) > 3 and term.isalpha() and term.lower().endswith("y"):
        return rf"\m{re.escape(term[:-1])}(y|ies)\M"
    if len(term) > 3 and term.isalpha():
        return rf"\m{re.escape(term)}(s|es|ing|ers?)?\M"
    return _word_pattern(term, re.escape(term))


def _list_relevance(words: str, subject: str):
    signals = []
    for text in {words, subject}:
        phrase = "[-_. ]?".join(re.escape(word) for word in " ".join(search_terms(text)).split())
        signals.append((3.0, Q(name__iregex=rf"^(awesome )?{phrase}s?$")))
    terms = search_terms(words)
    for term in terms:
        pattern = _list_word_pattern(term)
        for weight, field in ((3.0, "name"), (1.5, "topics"), (1.5, "description")):
            signals.append((weight / len(terms), Q(**{f"{field}__iregex": pattern})))
    return _score(signals)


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
