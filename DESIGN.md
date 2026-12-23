---
version: alpha
name: "Browse Awesome"
description: "A full-width field guide to repositories across curated awesome lists."
colors:
  brand-ink: "#162D25"
  brand-lime: "#D5F36A"
  primary: "#162D25"
  primary-hover: "#0F211B"
  primary-soft: "#E6F4EA"
  secondary: "#101A15"
  secondary-soft: "#E2E6DE"
  accent: "#17694A"
  neutral: "#F7F8F5"
  surface: "#FFFFFF"
  surface-muted: "#EFF1EC"
  surface-dark: "#0B110E"
  border: "#E2E6DE"
  border-dark: "#223029"
  text: "#101A15"
  text-muted: "#4E5A52"
  text-inverse: "#FFFFFF"
  success: "#166534"
  warning: "#F59E0B"
  danger: "#DC2626"
  signal-source: "oklch(54.6% 0.215 262.9)"
  signal-stack: "oklch(54.1% 0.281 293.0)"
  signal-momentum: "oklch(66.6% 0.179 58.3)"
  chart-stars: "#17694A"
  chart-commits: "#2563EB"
  chart-border: "#E2E6DE"
  chart-border-dark: "#314239"
  chart-grid: "#EFF1EC"
  chart-grid-dark: "#223029"
  chart-hover-line: "#98A39A"
  chart-hover-line-dark: "#6A766D"
  chart-muted: "#6A766D"
  chart-muted-dark: "#8A988F"
  chart-surface: "#FFFFFF"
  chart-surface-dark: "#111A16"
  chart-text: "#101A15"
  chart-text-dark: "#E9EFEA"
typography:
  headline-display:
    fontFamily: Geist Variable, ui-sans-serif, system-ui, sans-serif
    fontSize: 60px
    fontWeight: 800
    lineHeight: 1
    letterSpacing: -0.04em
  headline-lg:
    fontFamily: Geist Variable, ui-sans-serif, system-ui, sans-serif
    fontSize: 48px
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: -0.035em
  headline-md:
    fontFamily: Geist Variable, ui-sans-serif, system-ui, sans-serif
    fontSize: 30px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: -0.025em
  headline-sm:
    fontFamily: Geist Variable, ui-sans-serif, system-ui, sans-serif
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: -0.015em
  body-lg:
    fontFamily: Geist Variable, ui-sans-serif, system-ui, sans-serif
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.65
  body-md:
    fontFamily: Geist Variable, ui-sans-serif, system-ui, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.65
  body-sm:
    fontFamily: Geist Variable, ui-sans-serif, system-ui, sans-serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55
  label-md:
    fontFamily: Geist Variable, ui-sans-serif, system-ui, sans-serif
    fontSize: 14px
    fontWeight: 600
    lineHeight: 1.3
  label-caps:
    fontFamily: Geist Variable, ui-sans-serif, system-ui, sans-serif
    fontSize: 12px
    fontWeight: 700
    lineHeight: 1
    letterSpacing: 0.14em
  code-sm:
    fontFamily: Geist Mono Variable, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.6
rounded:
  none: 0px
  sm: 6px
  md: 10px
  lg: 14px
  xl: 20px
  full: 9999px
spacing:
  xs: 4px
  sm: 8px
  control: 12px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 48px
  3xl: 64px
  section-y: 96px
  page-x: 24px
  container: 100%
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.text-inverse}"
    typography: "{typography.label-md}"
    rounded: "{rounded.full}"
    padding: "{spacing.control}"
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.text-inverse}"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    typography: "{typography.label-md}"
    rounded: "{rounded.full}"
    padding: "{spacing.control}"
  button-danger:
    backgroundColor: "{colors.danger}"
    textColor: "{colors.text-inverse}"
    typography: "{typography.label-md}"
    rounded: "{rounded.full}"
    padding: "{spacing.control}"
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.xl}"
    padding: "{spacing.lg}"
  card-muted:
    backgroundColor: "{colors.surface-muted}"
    textColor: "{colors.text}"
    rounded: "{rounded.xl}"
    padding: "{spacing.lg}"
  app-shell:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.text}"
  nav:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.full}"
  input:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.md}"
    padding: "{spacing.control}"
  badge-success:
    backgroundColor: "{colors.primary-soft}"
    textColor: "{colors.success}"
    typography: "{typography.label-caps}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm}"
  badge-warning:
    backgroundColor: "{colors.warning}"
    textColor: "{colors.surface-dark}"
    typography: "{typography.label-caps}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm}"
  badge-neutral:
    backgroundColor: "{colors.secondary-soft}"
    textColor: "{colors.secondary}"
    typography: "{typography.label-caps}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm}"
  link:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.accent}"
    typography: "{typography.body-md}"
  divider-light:
    backgroundColor: "{colors.border}"
    height: 1px
  divider-dark:
    backgroundColor: "{colors.border-dark}"
    height: 1px
  muted-copy:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    typography: "{typography.body-sm}"
---

# Awesome Design System

## Identity

Use the established binoculars wordmark for navigation and the engraved field glasses on the discovery masthead. The media kit pairs deep ink green (`#162D25`) with lime (`#D5F36A`). Reserve lime for the illustration and active discovery controls. Keep the catalog background neutral and support light and dark themes.

## Color and type

Neutrals are sage-tinted (`--color-gray-*` in `frontend/src/styles/catalog.css`) so every gray sits with the ink-green brand. In light mode the primary action is ink green; in dark mode it is lime on near-black green. Body text and headings use Geist Variable. Counts, dates and eyebrow labels use Geist Mono Variable with tabular numerals. Both fonts are self-hosted from `frontend/static/vendors/fonts/` and copied there by `npm run build`.

## Catalog components

Catalog pages (repositories, lists, updates, liked) are built from the `ba-*` classes in `frontend/src/styles/catalog.css`. Reuse them before writing new utility strings.

- `ba-hero`: the ink-green page header holding the title, one-line summary and the search bar.
- `ba-btn` with `ba-btn-primary`, `ba-btn-secondary` or `ba-btn-ghost`; `ba-icon-btn` for like and GitHub actions.
- `ba-searchbar`, `ba-input`, `ba-seg` (two- or three-way toggles) and `ba-toolbar` for filters.
- `ba-pill` for anything a visitor can follow to a new search: language (with a `ba-dot` in the language's GitHub color), topic, list, tag. `ba-pill-gem`, `ba-pill-warn` and `ba-pill-active` mark state.
- `ba-tabs` for lenses and sort orders. A tab is a link, so every view has a URL.
- `ba-repo` rows: avatar, name, two-line description, one meta line, then a sparkline, one headline number and actions. Everything else sits behind "Lists, topics and stats".
- `ba-tile` for list, similar-repository and update cards. `ba-statgrid` for the few numbers that describe a page.
- `ba-prose` for README previews and update posts. `ba-chart` wraps a D3 history chart.
- `ba-menu` and `ba-menu-item` for the account and mobile menus; `ba-section`, `ba-deflist` and `ba-rowlist` for settings-style panels; `ba-table` for admin tables.
- `ba-mini` rows in a `ba-shelf` for short previews that hand off to a full catalog view, as on the homepage.

## Layout and type

Let navigation and catalog pages fill the viewport with consistent responsive gutters. Give long-form text and account forms a readable measure. Use a wide ranking table and a narrower stream of recent additions on desktop. Stack them on small screens. Use sans-serif headings and monospace, tabular numerals for comparable counts.

## Discovery controls

Put the repository search and results ahead of guides and account prompts. Offer lenses (Popular, Trending, Hidden gems, New, Most active, Curators' picks) as tabs above results; a lens fills in filters and a sort the visitor has not set and states its rule in one line. Show one headline metric per row that matches the active lens or sort, plus a 90-day star sparkline. Every language, topic, tag and list name is a link to more repositories. Use awesome-list membership for category filters. Keep dates and descriptions near the project name, and align numeric columns for comparison.
