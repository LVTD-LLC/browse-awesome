"""Presentation helpers shared by catalog templates."""

from django import template
from django.utils import timezone

from apps.repos.explore import is_hidden_gem

register = template.Library()

# GitHub Linguist colors for the languages that dominate the catalog.
LANGUAGE_COLORS = {
    "Python": "#3572A5",
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "Go": "#00ADD8",
    "Rust": "#dea584",
    "Java": "#b07219",
    "C": "#555555",
    "C++": "#f34b7d",
    "C#": "#178600",
    "Ruby": "#701516",
    "PHP": "#4F5D95",
    "Swift": "#F05138",
    "Kotlin": "#A97BFF",
    "Shell": "#89e051",
    "HTML": "#e34c26",
    "CSS": "#663399",
    "SCSS": "#c6538c",
    "Vue": "#41b883",
    "Svelte": "#ff3e00",
    "Dart": "#00B4AB",
    "Elixir": "#6e4a7e",
    "Erlang": "#B83998",
    "Haskell": "#5e5086",
    "Scala": "#c22d40",
    "Clojure": "#db5855",
    "Lua": "#000080",
    "Perl": "#0298c3",
    "R": "#198CE7",
    "Julia": "#a270ba",
    "Zig": "#ec915c",
    "Nim": "#ffc200",
    "OCaml": "#ef7a08",
    "F#": "#b845fc",
    "Objective-C": "#438eff",
    "Jupyter Notebook": "#DA5B0B",
    "Dockerfile": "#384d54",
    "Makefile": "#427819",
    "Nix": "#7e7eff",
    "Vim Script": "#199f4b",
    "Emacs Lisp": "#c065db",
    "PowerShell": "#012456",
    "TeX": "#3D6117",
    "MDX": "#fcb32c",
    "Astro": "#ff5a03",
    "HCL": "#844FBA",
    "Solidity": "#AA6746",
    "Crystal": "#000100",
    "Groovy": "#4298b8",
    "Assembly": "#6E4C13",
    "V": "#4f87c4",
    "Gleam": "#ffaff3",
    "Mojo": "#ff4c1f",
    "Markdown": "#083fa1",
    "Roff": "#ecdebe",
    "Batchfile": "#C1F12E",
    "CoffeeScript": "#244776",
    "Common Lisp": "#3fb68b",
    "Fortran": "#4d41b1",
    "GDScript": "#355570",
    "Odin": "#60AFFE",
}
FALLBACK_LANGUAGE_COLOR = "#8a988f"


@register.filter
def language_color(language: str) -> str:
    return LANGUAGE_COLORS.get(language or "", FALLBACK_LANGUAGE_COLOR)


@register.filter
def compact_number(value) -> str:
    """1234 -> 1.2k, 15300 -> 15.3k, 153000 -> 153k, 1250000 -> 1.3M."""
    try:
        number = int(value)
    except (TypeError, ValueError):
        return "–"
    sign = "-" if number < 0 else ""
    number = abs(number)
    if number < 1000:
        return f"{sign}{number}"
    for divisor, suffix in ((1_000_000_000, "B"), (1_000_000, "M"), (1_000, "k")):
        if number >= divisor:
            scaled = number / divisor
            text = f"{scaled:.0f}" if scaled >= 100 else f"{scaled:.1f}".removesuffix(".0")
            if text == "1000" and suffix == "k":
                return f"{sign}1M"
            return f"{sign}{text}{suffix}"
    return f"{sign}{number}"


@register.filter
def signed_compact(value) -> str:
    try:
        number = int(value)
    except (TypeError, ValueError):
        return "–"
    return f"+{compact_number(number)}" if number > 0 else compact_number(number)


@register.filter
def ago(value) -> str:
    """Short relative time: today, 3d ago, 5mo ago, 2y ago."""
    if not value:
        return ""
    delta = timezone.now() - value
    days = delta.days
    if days < 0:
        return "today"
    if days == 0:
        hours = delta.seconds // 3600
        return f"{hours}h ago" if hours else "just now"
    if days < 30:
        return f"{days}d ago"
    if days < 365:
        return f"{days // 30}mo ago"
    years = days / 365
    return f"{years:.1f}".removesuffix(".0") + "y ago"


@register.filter
def freshness(value) -> str:
    """Bucket a push date so rows can signal activity without relying on color alone."""
    if not value:
        return "unknown"
    days = (timezone.now() - value).days
    if days <= 30:
        return "active"
    if days <= 365:
        return "steady"
    return "quiet"


@register.filter
def owner_avatar(owner: str, size: int = 80) -> str:
    return f"https://github.com/{owner}.png?size={size}"


@register.filter
def hidden_gem(repository) -> bool:
    return is_hidden_gem(repository)


@register.filter
def attr(obj, name: str):
    return getattr(obj, name, None)
