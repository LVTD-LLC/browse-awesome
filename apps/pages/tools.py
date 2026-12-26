"""Public server-rendered tools. No upstream fetching or catalog mutations."""

import re

from django import forms
from django.conf import settings
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.http import require_safe

from apps.blog.services import json_ld
from apps.repos.comparison import (
    EXAMPLE_IDENTITIES,
    MAX_IDENTITY_LENGTH,
    comparison_columns,
    parse_repository_identity,
)
from apps.repos.list_mentions import list_mention_count
from apps.repos.services import similar_repositories_for_repository, visible_repository_queryset

SIMILAR_RESULT_LIMIT = 12
SIMILAR_EXAMPLE_IDENTITY = "psf/requests"


class RepositoryComparisonForm(forms.Form):
    first = forms.CharField(max_length=MAX_IDENTITY_LENGTH, strip=False)
    second = forms.CharField(max_length=MAX_IDENTITY_LENGTH, strip=False)

    def clean(self):
        cleaned = super().clean()
        for field in ("first", "second"):
            if field not in cleaned:
                continue
            try:
                cleaned[field] = parse_repository_identity(cleaned[field])
            except ValueError as exc:
                self.add_error(field, str(exc))
        if cleaned.get("first") and cleaned.get("first") == cleaned.get("second"):
            self.add_error("second", "Choose a different repository for the second column.")
        return cleaned


def _tool_schema(
    *,
    url_name="compare_repositories",
    name="Browse Awesome GitHub repository comparison",
    description=(
        "Compare two indexed GitHub repositories using stored catalog "
        "metadata, observation dates and awesome-list source membership."
    ),
    crumb="Compare GitHub repositories",
):
    origin = settings.SITE_URL.rstrip("/")
    path = reverse(url_name)
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": name,
                "url": f"{origin}{path}",
                "applicationCategory": "DeveloperApplication",
                "operatingSystem": "Any",
                "description": description,
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": origin + "/"},
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "Tools",
                        "item": origin + reverse("tools"),
                    },
                    {
                        "@type": "ListItem",
                        "position": 3,
                        "name": crumb,
                        "item": origin + path,
                    },
                ],
            },
        ],
    }


@require_safe
def tools_index(request):
    return render(request, "pages/tools.html")


def _prepared_identity(params):
    # A contextual link supplies just the first choice; an actual form submit
    # always includes both fields, including an empty second field.
    if "second" in params or len(params.getlist("first")) != 1:
        return None
    try:
        return parse_repository_identity(params["first"])
    except ValueError:
        return None


@require_safe
def compare_repositories(request):
    # Any query string is a result/variant, not a new indexable landing page.
    has_query = bool(request.GET)
    submitted = "first" in request.GET or "second" in request.GET
    form = RepositoryComparisonForm(request.GET if submitted else None)
    columns = []
    is_example = False
    prepared_identity = _prepared_identity(request.GET)
    comparison_state = "empty"
    if prepared_identity:
        form = RepositoryComparisonForm(initial={"first": prepared_identity})
        comparison_state = "prepared"
    elif submitted:
        comparison_state = "invalid"
        # Do not silently resolve ambiguous duplicate query keys.
        if any(len(request.GET.getlist(field)) > 1 for field in ("first", "second")):
            form.is_valid()
            form.add_error(None, "Enter exactly one identity in each repository field.")
        elif form.is_valid():
            columns = comparison_columns((form.cleaned_data["first"], form.cleaned_data["second"]))
            comparison_state = (
                "compared"
                if all(column["repository"] is not None for column in columns)
                else "unobserved"
            )
    else:
        example_columns = comparison_columns(EXAMPLE_IDENTITIES)
        if all(column["repository"] is not None for column in example_columns):
            columns = example_columns
            is_example = True
            comparison_state = "example"
            form = RepositoryComparisonForm(
                initial={"first": EXAMPLE_IDENTITIES[0], "second": EXAMPLE_IDENTITIES[1]}
            )
    response = render(
        request,
        "pages/compare_repositories.html",
        {
            "form": form,
            "first_value": str(form["first"].value() or "")[:MAX_IDENTITY_LENGTH],
            "second_value": str(form["second"].value() or "")[:MAX_IDENTITY_LENGTH],
            "columns": columns,
            "is_example": is_example,
            "comparison_state": comparison_state,
            "robots": "noindex, follow" if has_query else "index, follow",
            "schema_json": json_ld(_tool_schema()),
            "canonical_path": reverse("compare_repositories"),
        },
    )
    if has_query:
        response.headers["X-Robots-Tag"] = "noindex, follow"
    return response


class SimilarRepositoryForm(forms.Form):
    repo = forms.CharField(max_length=MAX_IDENTITY_LENGTH, strip=False)

    def clean_repo(self):
        try:
            value = self.cleaned_data["repo"].strip()
            if value.lower().startswith("https://github.com/"):
                # URLs copied from the address bar often carry ?tab=… or #readme.
                value = re.split(r"[?#]", value, maxsplit=1)[0]
            return parse_repository_identity(value)
        except ValueError as exc:
            raise forms.ValidationError(str(exc)) from exc


def _indexed_repository(identity):
    # GitHub identities are case-insensitive; prefer the most-starred stored spelling.
    return (
        visible_repository_queryset()
        .filter(full_name__iexact=identity)
        .annotate(awesome_count=list_mention_count())
        .order_by("-stars", "full_name")
        .first()
    )


def similar_repository_result(identity):
    """Return (repository, neighbours, state) from stored catalog data only."""
    repository = _indexed_repository(identity)
    if repository is None:
        return None, [], "unobserved"
    neighbours = list(similar_repositories_for_repository(repository, limit=SIMILAR_RESULT_LIMIT))
    return repository, neighbours, "found" if neighbours else "unavailable"


@require_safe
def similar_repositories(request):
    # Any query string is a lookup result, not a new indexable landing page.
    has_query = bool(request.GET)
    submitted = "repo" in request.GET
    form = SimilarRepositoryForm(request.GET if submitted else None)
    repository = None
    neighbours = []
    identity = ""
    state = "empty"
    if submitted:
        state = "invalid"
        if len(request.GET.getlist("repo")) > 1:
            form.is_valid()
            form.add_error(None, "Enter exactly one repository.")
        elif form.is_valid():
            identity = form.cleaned_data["repo"]
            repository, neighbours, state = similar_repository_result(identity)
    else:
        example = similar_repository_result(SIMILAR_EXAMPLE_IDENTITY)
        if example[2] == "found":
            repository, neighbours, _ = example
            identity = SIMILAR_EXAMPLE_IDENTITY
            state = "example"
            form = SimilarRepositoryForm(initial={"repo": SIMILAR_EXAMPLE_IDENTITY})
    response = render(
        request,
        "pages/similar_repositories.html",
        {
            "form": form,
            "repo_value": str(form["repo"].value() or "")[:MAX_IDENTITY_LENGTH],
            "identity": identity,
            "identity_name": identity.partition("/")[2],
            "repository": repository,
            "neighbours": neighbours,
            "similar_state": state,
            "result_limit": SIMILAR_RESULT_LIMIT,
            "robots": "noindex, follow" if has_query else "index, follow",
            "schema_json": json_ld(
                _tool_schema(
                    url_name="similar_repositories",
                    name="Browse Awesome similar GitHub repository finder",
                    description=(
                        "Find GitHub repositories similar to one you know, using embeddings "
                        "of stored descriptions and READMEs for repositories listed in "
                        "curated awesome lists."
                    ),
                    crumb="Find similar GitHub repositories",
                )
            ),
            "canonical_path": reverse("similar_repositories"),
        },
    )
    if has_query:
        response.headers["X-Robots-Tag"] = "noindex, follow"
    return response


@require_safe
def repo_check(request):
    """Render the page only. The check runs in the visitor's browser against GitHub."""
    return render(
        request,
        "pages/repo_check.html",
        {
            "schema_json": json_ld(
                _tool_schema(
                    url_name="repo_check",
                    name="Browse Awesome GitHub repo safety check",
                    description=(
                        "Lists the files in a public GitHub repository that can run code when "
                        "you install, open or build it, and shows the commands inside them. "
                        "It is not a malware scanner."
                    ),
                    crumb="GitHub repo safety check",
                )
            ),
            "canonical_path": reverse("repo_check"),
        },
    )
