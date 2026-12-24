"""Which awesome lists count when the site says how many lists include a repository."""

from django.db.models import Count, IntegerField, OuterRef, Prefetch, Q, Subquery, Value
from django.db.models.functions import Coalesce

from apps.repos.models import AwesomeList, AwesomeListItem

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


def uncounted_lists():
    matches = Q()
    for source in UNCOUNTED_LIST_SOURCES:
        matches |= Q(repo_full_name__iexact=source)
        matches |= Q(source_url__iexact=f"https://github.com/{source}")
    return AwesomeList.objects.filter(matches).order_by()


def counted_list_items():
    """Return the list memberships that count as mentions."""
    return AwesomeListItem.objects.exclude(awesome_list__in=uncounted_lists().values("pk"))


def list_mention_count():
    """Return an annotation with the number of counted lists for each repository."""
    totals = (
        counted_list_items()
        .filter(repository=OuterRef("pk"))
        .order_by()
        .values("repository")
        .annotate(total=Count("id"))
        .values("total")
    )
    return Coalesce(Subquery(totals, output_field=IntegerField()), Value(0))


def counted_list_items_prefetch():
    """Prefetch only counted memberships, so shown lists match the shown number."""
    return Prefetch("awesome_items", queryset=counted_list_items().select_related("awesome_list"))
