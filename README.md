<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="frontend/static/brand/browse-awesome-logo-reverse.svg">
    <img src="frontend/static/brand/awesome-repos-logo.svg" width="360" alt="Browse Awesome">
  </picture>
</p>

<div align="center">
  <strong>Search and monitor GitHub repositories listed across awesome lists.</strong>
</div>

## What is Browse Awesome?

Browse Awesome is a free, open-source discovery tool for GitHub projects that appear in curated
awesome lists.

Browse Awesome ingests GitHub awesome-list READMEs, extracts repository links, enriches those
repositories with GitHub metadata, and gives people one searchable place to find projects
that are maintained, relevant, and repeatedly recommended by curators.

Logo files, social graphics, and usage notes are in the [media kit](docs/media-kit/README.md).

## Why this exists

Awesome lists are valuable, but they are scattered across GitHub and hard to compare.
The goal of this project is to make that ecosystem easier to explore:

- Find repositories across many awesome lists from one search surface.
- Compare projects by stars, age, freshness, archive status, language, topics, tags, and
  list mentions.
- Spot strong cross-list recommendations instead of relying on a single README.
- Keep the tool free for users while keeping the codebase open for inspection and
  contribution.

## What the app does today

- Indexes GitHub awesome lists and the repositories linked from their READMEs.
- Stores repository metadata, README content, topics, generated tags, and historical
  snapshots.
- Provides repository search, awesome-list search, detail pages, filters, and sorting.
- Website repository search can combine a task or stack with an exact stored GitHub
  license label. These labels are discovery metadata, not a license audit; verify
  the current upstream terms before reuse.
- Shows repository history, similar repositories, and list membership where data is
  available.
- Lets users request new awesome lists to add to the catalog.
- Exposes an authenticated API and a public MCP surface for integrations and
  AI-agent workflows.

## Project status

Browse Awesome is actively evolving. The product is intended to be used as a hosted free tool,
not as a self-hosted application, so this README focuses on the project, contribution
workflow, and local development basics instead of production deployment recipes.

## Repository layout

- `apps/repos/` - awesome-list ingestion, repository metadata, search services, tasks,
  and repository tests.
- `apps/api/` - authenticated API schemas, routers, and shared search payloads.
- `apps/blog/` - Markdown-backed public blog posts, validation checks, services,
  and templates.
- `apps/mcp_server/` - MCP transport and tools for agent access.
- `apps/core/` - shared application views, auth-adjacent flows, profiles, forms, and
  common tests.
- `apps/pages/` - static pages and simple marketing pages.
- `frontend/templates/` - Django templates.
- `frontend/src/styles/` - Tailwind CSS source.
- `frontend/src/js/` - small browser modules copied into Django static assets.
- `DESIGN.md` - design-system guidance for humans and coding agents.
- `AGENTS.md` - contributor and coding-agent workflow guidance.

## Local development

Prerequisites are managed through the project tooling. For normal local work:

```bash
cp .env.example .env
uv sync
npm install
npm run build
uv run python manage.py migrate
make serve
```

Useful checks:

```bash
uv run python manage.py check
uv run pytest -q
make pyscn-check
npm run lint
npm run build
```

If you change models, create and inspect migrations before opening a pull request:

```bash
uv run python manage.py makemigrations
uv run python manage.py makemigrations --check --dry-run
```

### CI checks

GitHub Actions runs Python quality checks, frontend checks, and pytest in
parallel. Pytest uses `awesome_repos.test_settings`, which keeps test cache,
media, and task-queue state local to the test process while preserving the
PostgreSQL-backed migration path in CI.

### Stripe payment smoke checks

The normal payment tests mock Stripe's API and run in CI. An opt-in smoke suite
can also create and immediately expire real Stripe Checkout Sessions in test
mode for sponsor ads, highlighted repositories, and Remove Ads. Configure a
Stripe test secret plus test-mode price IDs, then run:

```bash
STRIPE_SMOKE_TEST=1 uv run pytest apps/core/tests/test_stripe_smoke.py -q
```

The smoke suite refuses to run with a non-test secret key. It verifies each
Checkout Session's product metadata, configured price, quantity, and expected
amount: $1,000 for sponsor ads, $500 for highlighted repositories, and $4 for
Remove Ads.

### API and MCP

Authenticated API keys can read account and catalog data from the API. Repository
search accepts filters such as `q`, `language`, `list`, `topic`,
`generated_tag`, `framework`, `stack`, `package_manager`, `min_stars`,
`has_file`, `updated_days`, `unmaintained_days`, `min_velocity_percent`,
`min_star_growth_percent`, `min_age_years`, `archived`, `ai_development`,
`sort`, and `sort_direction`. The legacy `min_liability_percent` filter and
`liability` sort key are accepted as aliases for recent observed star growth.
Without `sort` and `sort_direction`, keyword searches start with the best match
(`sort=relevance`) and other requests with the most starred repositories.

Repository detail responses include dependency-file stack detection, list
membership, growth history, README content, and similar repositories.

Browse Awesome also exposes a Streamable HTTP MCP endpoint at `/mcp` so AI
agents can use the same repository and awesome-list search surface as the API.
The MCP server is read-only and accepts OAuth or a Browse Awesome API key
(`X-API-Key` or `Authorization: Bearer <key>`, not both). Prefer OAuth for
interactive clients: account keys also grant REST access. The site is its own
authorization server (`apps/mcp_server/oauth.py`): clients discover it through
`/.well-known/oauth-protected-resource/mcp`, register at `/oauth/register`,
send the user to `/oauth/authorize` to sign in and approve, and exchange the
code at `/oauth/token` (PKCE S256 required). Requests without a valid
credential get `401` with a `WWW-Authenticate` challenge. Settings shows the
endpoint, a copyable setup prompt and the MCP clients connected to the account,
each with a Disconnect button.

Blog posts are checked-in Markdown files under `apps/blog/posts` and are
published as part of deployment. See `apps/blog/README.md` for the frontmatter
schema and validation workflow.

### Catalog operations

Repository stack detection runs during normal repository refreshes by scanning
GitHub tree metadata for dependency manifests, fetching bounded manifest
contents, and storing parsed package managers, dependency ecosystems, and
inferred stack signals. The same scans populate `RepositoryDependency` without
additional requests. To rank packages by repositories declaring them:

```sql
SELECT ecosystem, name, COUNT(*) AS repositories
FROM repos_repositorydependency
WHERE declared
GROUP BY ecosystem, name
ORDER BY repositories DESC, ecosystem, name LIMIT 50;
```

This counts each package once per repository, including development, optional
and build declarations. It measures manifest mentions, not runtime imports.
Lockfile-only observations have `declared=false`. Coverage grows as repositories
refresh; unscanned projects are not evidence of non-use. Scans use the existing
80-file and 384,000-byte per-file limits, not the 300-name display cap.
A failed tree fetch preserves the index; file errors retain previous entries
in the affected ecosystem until a clean scan. Over 10,000 unique packages,
the previous index is retained and a warning logged.

Operators can backfill existing rows with:

```bash
uv run python manage.py detect_repository_stacks --limit 100
uv run python manage.py detect_repository_stacks --all --dry-run
```

## Contributing

Contributions are welcome when they improve the public tool, the catalog quality, or the
maintainability of the codebase.

Good places to help:

- Improve search, filters, and repository ranking.
- Add better catalog maintenance workflows.
- Improve metadata extraction from awesome-list READMEs.
- Polish UI states, accessibility, and responsive behavior.
- Add focused tests around ingestion, search, and user-facing flows.
- Report broken metadata, stale lists, or useful awesome lists that should be tracked.

Before changing code, read `AGENTS.md`, `DESIGN.md`, and the files around the area you are
touching. Keep changes small, tested, and aligned with the existing Django app structure.

## License

Browse Awesome is licensed under the [MIT License](LICENSE). Third-party assets and
projects listed in the catalog retain their own licenses.
