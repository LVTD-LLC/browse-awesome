"""Titles for catalog pages narrowed to a topic, a language, or both.

People and AI assistants open these pages directly, so the page should say what it
shows. Other filter combinations keep the general heading.
"""

from apps.repos.services import normalize_repository_tag


def filter_heading(params, active_names, repositories, total, *, list_name="") -> dict | None:
    """Return title and description, or None when the general heading fits better.

    Only pages with results are named, so a made-up filter value never becomes a title.
    """
    names = set(active_names)
    # A view such as hidden gems drops repositories, so its count is not the topic's count.
    if params.get("view") or not repositories or not names or not names <= {"topic", "language"}:
        return None
    topic = normalize_repository_tag(params.get("topic") or "")
    if "topic" in names and not topic:
        return None
    # The stored spelling, whatever case the URL used.
    language = repositories[0].language if "language" in names else ""
    title = f"{language} projects" if language else "projects"
    if topic:
        title += f" tagged {topic}"
    if list_name:
        title = f"{list_name}: {title}"
        source = f"in {list_name}"
    else:
        title = title.replace("projects", "GitHub projects", 1)
        source = "from curated awesome lists"
    noun = "GitHub repository" if total == 1 else "GitHub repositories"
    examples = ", ".join(repository.full_name for repository in repositories[:3])
    kind = f"{language} {noun}" if language else noun
    tagged = f" tagged {topic}" if topic else ""
    return {
        "title": title,
        "description": f"{total:,} {kind}{tagged} {source}, including {examples}.",
    }
