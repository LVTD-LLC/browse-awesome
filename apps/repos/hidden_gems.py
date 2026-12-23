"""Topic sections for the public /hidden-gems/ page, built from awesome-list membership."""

from collections import Counter, defaultdict
from dataclasses import dataclass

from django.core.cache import cache
from django.db.models import Count, Q

from apps.repos.explore import HIDDEN_GEM_MIN_LISTS, hidden_gem_queryset
from apps.repos.models import AwesomeListItem
from apps.repos.services import visible_repository_queryset

HIDDEN_GEMS_PER_TOPIC = 8
HIDDEN_GEMS_MIN_PER_TOPIC = 3
HIDDEN_GEMS_LISTS_SHOWN = 4
HIDDEN_GEMS_CACHE_KEY = "repos:hidden-gems-page:v2"
HIDDEN_GEMS_TIMEOUT_SECONDS = 6 * 60 * 60

# Lists that must not count as a second opinion, by the GitHub URL they were added with.
# The stored full name follows GitHub renames, so match both.
# - Correia-jpv/fucking-awesome-mac republishes jaywcjlove/awesome-mac with star counts added.
# - miantiao-me/awesome-homelab was renamed agili-app/Awesome.Metrix.Bar and now holds
#   dashboards for a hardware display, so the repositories stored from its former README are
#   no longer picks.
UNCOUNTED_LIST_SOURCES = (
    "Correia-jpv/fucking-awesome-mac",
    "miantiao-me/awesome-homelab",
    "agili-app/Awesome.Metrix.Bar",
)


@dataclass(frozen=True)
class GemTopic:
    key: str
    label: str
    intro: str
    lists: frozenset[str]


def _topic(key, label, intro, lists):
    return GemTopic(key, label, intro, frozenset(lists.split()))


# A repository on any AI list goes in the AI section, so agent tools do not crowd out the
# rest. Everything else goes to the topic that most of its lists belong to; on a tie the
# earlier topic wins.
AI_TOPIC_KEY = "ai"
GEM_TOPICS = (
    _topic(
        "self-hosted",
        "Self-hosted apps",
        "Web apps and services you run on your own server.",
        "awesome-selfhosted awesome-docker awesome-home-assistant awesome-raspberry-pi "
        "awesome-oss-alternatives open-source-alternatives openalternative awesome-privacy",
    ),
    _topic(
        "terminal",
        "Terminal tools",
        "Command-line programs, text interfaces and shell helpers.",
        "awesome-cli-apps awesome-tuis awesome-zsh-plugins awesome-neovim",
    ),
    _topic(
        "databases",
        "Databases and data pipelines",
        "Database clients, backup and monitoring tools, and data pipelines.",
        "awesome-bigdata awesome-data-engineering awesome-db-tools awesome-duckdb "
        "awesome-mongodb awesome-mysql awesome-postgres awesome-sqlite",
    ),
    _topic(
        "devops",
        "DevOps and testing",
        "Build, deploy, test and monitor software and servers.",
        "awesome-ci awesome-devops awesome-kubernetes awesome-observability "
        "awesome-opentelemetry awesome-ops awesome-sre awesome-sre-tools awesome-sysadmin "
        "awesome-testing awesome-rust-cloud-native toolsofthetrade",
    ),
    _topic(
        "apps",
        "Mac and phone apps",
        "Desktop and mobile apps, plus libraries for building them.",
        "awesome-mac open-source-mac-os-apps open-source-ios-apps "
        "awesome-open-source-flutter-apps awesome-ios awesome-swift awesome-kotlin",
    ),
    _topic(
        "web",
        "Web development",
        "Components, framework add-ons and libraries for websites and web apps.",
        "awesome-css awesome-django awesome-flask awesome-graphql awesome-javascript "
        "awesome-lit awesome-nodejs awesome-php awesome-rails awesome-rails-gems awesome-react "
        "awesome-react-components awesome-rest awesome-svelte awesome-vue "
        "awesome-web-components awesome-webextensions awesome-webrtc",
    ),
    _topic(
        "games",
        "Games and emulators",
        "Playable open-source games, emulators and game development tools.",
        "awesome-bevy awesome-emulators awesome-game-security awesome-gbdev awesome-godot "
        "awesome-open-source-games magictools open-source-games",
    ),
    _topic(
        "audio-video",
        "Audio and video",
        "Edit, convert, tag, analyze and play media.",
        "awesome-video awesome-python-scientific-audio awesome-music awesome-musicdsp "
        "awesome-rtc awesome-streaming-tools awesome-webaudio awesome-mpv awesome-vlc "
        "awesome-livecoding awesome-sheet-music",
    ),
    _topic(
        "maps",
        "Maps and geospatial",
        "Work with maps, satellite images and location data.",
        "awesome-coastal awesome-earthobservation-code awesome-frontend-gis awesome-georust "
        "awesome-geospatial awesome-gis awesome-open-geoscience awesome-openstreetmap "
        "awesome-transit",
    ),
    _topic(
        "data-science",
        "Data science and math",
        "Libraries for statistics, optimization, language data and finance.",
        "awesome-machine-learning awesome-nlp awesome-python-data-science awesome-quant "
        "awesome-scientific-computing awesome-bioinformatics awesome-robotics-libraries "
        "awesome-math",
    ),
    _topic(
        AI_TOPIC_KEY,
        "AI agents and LLM tools",
        "Coding agents, model tools and apps built on language models. Most are new, so check "
        "the first-commit year.",
        "agentic-ai-wiki awesome-agent-harness awesome-agents awesome-ai awesome-ai-agents "
        "awesome-ai-sdks awesome-ai-tools awesome-aitools awesome-artificial-intelligence "
        "awesome-chatgpt awesome-chatgpt-repositories awesome-claws awesome-cli-coding-agents "
        "awesome-codex-plugins awesome-copilot awesome-cursorrules awesome-deep-research "
        "awesome-deepseek-integration awesome-harness-engineering awesome-llm awesome-llm-apps "
        "awesome-mcp-servers awesome-mcp-servers-2 awesome-openclaw awesome-opensource-ai "
        "awesome-openrouter awesome-prompts promptschat",
    ),
)
_TOPIC_BY_LIST = {slug: topic.key for topic in GEM_TOPICS for slug in topic.lists}
_TOPIC_POSITION = {topic.key: position for position, topic in enumerate(GEM_TOPICS)}


def gem_topic_key(list_slugs) -> str | None:
    """Return the topic for a repository from the slugs of the lists that include it."""
    votes = Counter(_TOPIC_BY_LIST[slug] for slug in list_slugs if slug in _TOPIC_BY_LIST)
    if not votes:
        return None
    if votes[AI_TOPIC_KEY]:
        return AI_TOPIC_KEY
    return min(votes, key=lambda key: (-votes[key], _TOPIC_POSITION[key]))


def _counted_items(prefix: str = "") -> Q:
    counted = Q(
        **{f"{prefix}awesome_list__is_active": True, f"{prefix}awesome_list__is_disabled": False}
    )
    for source in UNCOUNTED_LIST_SOURCES:
        counted &= ~Q(**{f"{prefix}awesome_list__repo_full_name__iexact": source})
        counted &= ~Q(
            **{f"{prefix}awesome_list__source_url__iexact": f"https://github.com/{source}"}
        )
    return counted


def _build_hidden_gem_page() -> dict:
    repositories = {
        repository.pk: repository
        for repository in hidden_gem_queryset(visible_repository_queryset())
        .annotate(
            counted_lists=Count(
                "awesome_items", filter=_counted_items("awesome_items__"), distinct=True
            )
        )
        .filter(counted_lists__gte=HIDDEN_GEM_MIN_LISTS)
        .only(
            "owner",
            "name",
            "full_name",
            "url",
            "description",
            "language",
            "stars",
            "first_commit_at",
            "github_pushed_at",
        )
        .order_by("-counted_lists", "-stars", "full_name")
    }
    memberships = defaultdict(list)
    for repository_id, slug, name in (
        AwesomeListItem.objects.filter(_counted_items(), repository_id__in=list(repositories))
        .order_by("awesome_list__name", "awesome_list__slug")
        .values_list("repository_id", "awesome_list__slug", "awesome_list__name")
    ):
        memberships[repository_id].append({"slug": slug, "name": name})

    by_topic = defaultdict(list)
    for pk, repository in repositories.items():
        lists = memberships[pk]
        key = gem_topic_key(entry["slug"] for entry in lists)
        if key is None or len(by_topic[key]) >= HIDDEN_GEMS_PER_TOPIC:
            continue
        by_topic[key].append(
            {
                "owner": repository.owner,
                "name": repository.name,
                "full_name": repository.full_name,
                "path": repository.get_absolute_url(),
                "url": repository.url,
                "description": repository.description,
                "language": repository.language,
                "stars": repository.stars,
                "first_commit_at": repository.first_commit_at,
                "pushed_at": repository.github_pushed_at,
                "list_count": len(lists),
                "lists": lists[:HIDDEN_GEMS_LISTS_SHOWN],
                "more_lists": max(len(lists) - HIDDEN_GEMS_LISTS_SHOWN, 0),
            }
        )
    return {
        "total": len(repositories),
        "topics": [
            {
                "key": topic.key,
                "label": topic.label,
                "intro": topic.intro,
                "repositories": by_topic[topic.key],
            }
            for topic in GEM_TOPICS
            if len(by_topic[topic.key]) >= HIDDEN_GEMS_MIN_PER_TOPIC
        ],
    }


def hidden_gem_page() -> dict:
    """Return the cached page data; it is rebuilt at most every six hours."""
    page = cache.get(HIDDEN_GEMS_CACHE_KEY)
    if page is None:
        page = _build_hidden_gem_page()
        cache.set(HIDDEN_GEMS_CACHE_KEY, page, HIDDEN_GEMS_TIMEOUT_SECONDS)
    return page
