"""Find awesome lists by the projects inside them, using GitHub topics.

A list's own name and description rarely say everything it covers. No tracked list is about
Linux apps, for example, but several hold more than a hundred projects tagged "linux".
"""

from django.db.models import Count, Q

from apps.repos.list_mentions import uncounted_lists
from apps.repos.models import AwesomeList, AwesomeListItem
from apps.repos.search_terms import (
    LIST_FILLER_WORDS,
    github_query,
    search_terms,
    subject_words,
)
from apps.repos.services import visible_repository_queryset

MAX_LISTS = 6
MIN_PROJECTS = 3
MAX_TOPIC_WORDS = 4

TOPIC_SPELLINGS = {"c++": "cpp", "c#": "csharp", "f#": "fsharp", ".net": "dotnet"}


def topic_candidates(q: str) -> list[str]:
    """Return the ways GitHub projects may write the subject of a search as one topic."""
    if github_query(q):
        return []
    words = []
    for term in search_terms(q):
        for word in term.lower().removeprefix("awesome-").split():
            if word not in LIST_FILLER_WORDS:
                words.append(TOPIC_SPELLINGS.get(word, word.replace(".", "")))
    if not words or len(words) > MAX_TOPIC_WORDS:
        return []
    words = subject_words(" ".join(words))
    topic = "-".join(words)
    forms = [topic, f"{topic}s", "".join(words)]
    if topic.endswith("s") and not topic.endswith("ss"):
        forms.append(topic[:-1])
    return list(dict.fromkeys(forms))


def best_topic(q: str) -> str:
    """Return the candidate used by the most projects, or an empty string."""
    forms = topic_candidates(q)
    if not forms:
        return ""
    in_use = Q()
    totals = {}
    for index, form in enumerate(forms):
        uses_form = Q(topics__contains=[form])
        in_use |= uses_form
        totals[f"form_{index}"] = Count("pk", filter=uses_form)
    counts = visible_repository_queryset().filter(in_use).aggregate(**totals)
    total, index = max((counts[f"form_{index}"], -index) for index in range(len(forms)))
    return forms[-index] if total else ""


def lists_with_topic(q: str, *, exclude=()) -> dict | None:
    """Return the lists that hold the most projects tagged with the searched topic.

    Leave out the lists whose ids are in exclude.
    """
    topic = best_topic(q)
    if not topic:
        return None
    projects = visible_repository_queryset()
    rows = (
        AwesomeListItem.objects.filter(
            awesome_list__is_active=True,
            repository__in=projects.filter(topics__contains=[topic]),
        )
        .exclude(awesome_list__in=uncounted_lists().values("pk"))
        .exclude(awesome_list__in=list(exclude))
        .order_by()
        .values("awesome_list")
        .annotate(tagged=Count("id"))
        .filter(tagged__gte=MIN_PROJECTS)
        .order_by("-tagged", "awesome_list__name")[:MAX_LISTS]
    )
    tagged = {row["awesome_list"]: row["tagged"] for row in rows}
    if not tagged:
        return None
    totals = dict(
        AwesomeListItem.objects.filter(awesome_list__in=tagged, repository__in=projects)
        .order_by()
        .values_list("awesome_list")
        .annotate(Count("id"))
    )
    awesome_lists = AwesomeList.objects.in_bulk(tagged)
    return {
        "topic": topic,
        "lists": [
            {"awesome_list": awesome_lists[pk], "tagged": count, "total": totals[pk]}
            for pk, count in tagged.items()
        ],
    }
