# Blog Posts

Published blog posts live in `apps/blog/posts` as Markdown files. Every `*.md`
file in that directory is public on deploy at `/blog/{filename-slug}/`.

Required frontmatter:

```yaml
---
title: Best Django repositories
description: A concise search snippet for the article.
published_at: 2026-07-03
---
```

Optional frontmatter:

```yaml
updated_at: 2026-07-04
author: Rasul Kireev
author_type: Person
seo_title: Best Django Repositories - Browse Awesome
meta_description: Find maintained Django repositories from awesome lists.
keywords:
  - Django
  - repository discovery
categories:
  - Django
tags:
  - pSEO
canonical_url: https://browseawesome.com/blog/best-django-repositories/
image: https://example.com/images/django-projects.png
image_alt: The featured Django projects
robots: index, follow
```

Use lowercase filename slugs such as `best-django-repositories.md`. There is no
draft status or database sync path; keep unfinished posts outside this folder.

`author_type` defaults to `Person`; use `Organization` for an editorial-team
byline. These are the only accepted values.

Omit `image` and `image_alt` to use the Browse Awesome link card and its description.

## Evergreen `/best/` guides

Ranked repository guides live in `apps/blog/best` and are public at
`/best/{filename-slug}/`. They use the same frontmatter as blog posts plus
`edition` (the data month of the current ranking, e.g. `November 2026`).
Refresh a guide in place each month: update the data, the "What changed in this
edition" section, `edition` and `updated_at`. Do not create a new dated URL.
When a guide replaces an older blog URL, add it to `LEGACY_BLOG_TO_BEST_SLUGS`
in `services.py` so the old URL redirects permanently.

## `/guides/` index

Both sections share one index at `/guides/`: `/best/` pages first, then blog
how-tos. `/blog/` and `/best/` permanently redirect there; article URLs do not
change. Each card's topic chip is its first category other than `Best of`
(`Repository discovery` and `Repository evaluation` show as "Finding repos" and
"Evaluating repos"). Hub copy lives in the `GUIDES_*` constants in `services.py`.
