"""Markdown-backed editorial intros for awesome-list pages.

Each ``apps/repos/list_intros/<slug>.md`` file holds a short, human-reviewed
introduction that renders above the repository table on ``/lists/<slug>/``.
Lists without a file render exactly as before.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date, datetime
from functools import lru_cache
from pathlib import Path

from django.conf import settings

from apps.blog.markdown import render_blog_markdown
from apps.blog.services import BlogPostValidationError, _split_frontmatter, is_blog_slug

LIST_INTRO_REQUIRED_FRONTMATTER = ("slug", "source", "updated", "reviewed_by")
GITHUB_REPOSITORY_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


class ListIntroValidationError(ValueError):
    pass


@dataclass(frozen=True)
class ListIntro:
    slug: str
    source: str
    title: str
    updated: date
    reviewed_by: str
    html: str
    source_path: Path


def get_list_intros_dir() -> Path:
    return Path(
        getattr(settings, "LIST_INTROS_DIR", settings.BASE_DIR / "apps" / "repos" / "list_intros")
    )


def _coerce_date(value, source_path: Path) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value.strip())
        except ValueError:
            pass
    raise ListIntroValidationError(f"{source_path}: 'updated' must be a YYYY-MM-DD date.")


def load_list_intro(source_path: Path) -> ListIntro:
    try:
        metadata, body = _split_frontmatter(source_path)
    except BlogPostValidationError as exc:
        raise ListIntroValidationError(str(exc)) from exc

    missing = [
        field
        for field in LIST_INTRO_REQUIRED_FRONTMATTER
        if not str(metadata.get(field) or "").strip()
    ]
    if missing:
        raise ListIntroValidationError(
            f"{source_path}: missing required frontmatter: {', '.join(missing)}."
        )
    slug = str(metadata["slug"]).strip()
    if not is_blog_slug(slug) or slug != source_path.stem:
        raise ListIntroValidationError(
            f"{source_path}: slug must be a lowercase list slug that matches the filename."
        )
    source = str(metadata["source"]).strip()
    if not GITHUB_REPOSITORY_PATTERN.fullmatch(source):
        raise ListIntroValidationError(f"{source_path}: source must be a GitHub owner/name.")
    if not body:
        raise ListIntroValidationError(f"{source_path}: intro body is empty.")

    return ListIntro(
        slug=slug,
        source=source,
        title=str(metadata.get("title") or "").strip(),
        updated=_coerce_date(metadata["updated"], source_path),
        reviewed_by=str(metadata["reviewed_by"]).strip(),
        html=render_blog_markdown(body),
        source_path=source_path,
    )


@lru_cache(maxsize=4)
def _list_intro_index(content_dir: str) -> dict[str, ListIntro]:
    directory = Path(content_dir)
    if not directory.is_dir():
        return {}
    return {
        intro.slug: intro
        for intro in (load_list_intro(path) for path in sorted(directory.glob("*.md")))
    }


def get_list_intro(slug: str, repo_full_name: str = "") -> ListIntro | None:
    """Return the intro for a list, but only while the slug still tracks the reviewed repo."""
    intro = _list_intro_index(str(get_list_intros_dir().resolve())).get(slug)
    if intro is None or intro.source.lower() != (repo_full_name or "").lower():
        return None
    return intro


def list_intro_slugs() -> list[str]:
    """Return the slugs of every list that has a reviewed intro file."""
    return list(_list_intro_index(str(get_list_intros_dir().resolve())))


def iter_list_intro_validation_errors() -> list[ListIntroValidationError]:
    directory = get_list_intros_dir()
    if not directory.is_dir():
        return []
    errors = []
    for path in sorted(directory.glob("*.md")):
        try:
            load_list_intro(path)
        except ListIntroValidationError as exc:
            errors.append(exc)
    return errors
