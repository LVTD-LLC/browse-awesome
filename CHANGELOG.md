# Changelog

## 2027-01-02
- Pause catalog scans across workers when GitHub reports 50 or fewer core requests left, and resume after reset. Personal imports remain separate.
- Publish `/blog/python-pdf-library-comparison/`, a tested comparison of pypdf, pdfplumber, pypdfium2, PyMuPDF, LiteParse, MarkItDown and Docling. All seven read the same three-column page, two tables, scan, filled form and page with hidden text on January 2. It covers what each one lost, install size, speed, licenses, PyMuPDF 2's larger install, and a current Docling bug that drops pages needing OCR, sometimes without raising an error. The Awesome Python list page and the Python CLI comparison link to it.
- Publish `/blog/most-used-packages-github-projects/`, a study of the packages listed in the dependency files of the 1,000 most-starred GitHub projects in each of Python, JavaScript and TypeScript, Rust and Go on January 1. It ranks packages per language, compares common alternatives such as requests and httpx, and lists 12 widely used packages whose repositories are archived. The counts for 7,284 packages can be downloaded as CSV from `/static/data/`. The homepage, `/llms.txt` and the study of new repositories link to it; homepage clicks are recorded as `package_usage_2027`.
- Deploy Prod no longer stops halfway when CapRover takes more than two minutes to answer. On January 2 the server was slow to download the new image, so the site was updated but the workers were not. The job now checks the rollout itself, then goes on to the workers.

## 2027-01-01
- `/lists/` search now also names the lists that hold the most projects with the searched GitHub topic, for example "183 of 1,722 projects" tagged `linux` in Open Source Mac OS Apps. No tracked list is about Linux apps, so "awesome linux app" used to end at one loosely related list. Each entry opens that list filtered to the topic. Clicks are recorded as `directory_topic_list` and `directory_topic_repositories`, without the search words.
- `/lists/` search ignores words such as "awesome", "best" and "list for", and words such as "apps", "tools" and "projects" only affect the order. "best rust projects" found nothing before; it now starts with Awesome Rust.
- `/lists/` search matches whole words first, plus endings such as "testing" for "test". "go" no longer returns lists that contain "category" or "algorithms". Matches inside longer words are added at the end when fewer than three lists have the whole word; for words of up to three letters, only when none has.
- A null character in a list search no longer causes a server error.
- List searches show the best match first instead of the most stars, with "Most starred" as a separate tab. The API and MCP server do the same when no sort is sent; `sort=stars` still works.
- Lists whose README is in the `.github` or `docs` folder can be scanned. Awesome Privacy has been an empty page since June because of this; it fills after its next scan.

## 2026-12-31
- Publish `/blog/top-new-github-repositories-2026/`, a study of the 1,020 public GitHub repositories created in 2026 that had at least 5,000 stars on December 30. It lists the top 20, the 25 biggest that are not AI tools, and how many have no license file, no release or no recent commits. The homepage, `/llms.txt` and the new AI tools guide link to it; homepage clicks are recorded as `new_repos_2026`.
- Fit the two ranking tables in that study on desktop, so the created and license columns are no longer cut off.
- Projects that call themselves a "curated list" or "curated collection" but link to fewer than 50 GitHub repositories, such as `dofu-lab/simui`, are no longer mistaken for awesome lists and hidden from list pages and search. Each one appears after its next refresh.

## 2026-12-30
- Repository refreshes now index packages by ecosystem and repository, distinguishing manifest declarations from lockfile-only references for adoption counts. No bulk backfill.
- Repositories with a UTF-16 `requirements.txt`, README or other dependency file, which Windows tools often write, can now be added and show their dependencies. Before, the null characters in the misread text made the database reject the whole repository, and its list showed "unsupported Unicode escape sequence".
- A new list's first scan, or a rescan, no longer fails for good when the shared GitHub quota runs out. It waits for the quota to reset. If it stops partway, it continues with the repositories the list is still missing.
- Keyword searches now show the best match first instead of the most stars. A repository ranks higher when your words are its owner or name, one of its topics, or appear together in its description; stars still count. Before, "vector database" started with Supabase and Redis, and "home assistant" with RuView. Now Milvus, Qdrant and Home Assistant's own repositories are near the top. This applies to `/repos/`, list pages and starred repositories, and to the API and MCP server when no sort is sent.
- With a search, the first tab and the default sort are called "Best match", and "Stars" stays available. The search form no longer adds `sort=stars` on its own. Links and API calls that contain `sort=stars` work as before.

## 2026-12-29
- Searching with several words now finds repositories that contain every word (up to 12), in any order and in any searched field. Before, the words had to appear next to each other exactly as typed, so "self hosted photo" found nothing although Immich, PhotoPrism and LibrePhotos are in the catalog; it now finds 22 repositories. Double quotes still ask for an exact phrase. Next to other words, a word of up to three letters has to match a whole word or its plural, so the "go" in "go web framework" does not match "mongodb". This applies to `/repos/`, list pages, the lists directory, starred and liked repositories, the API and the MCP server.
- Pasting a GitHub address such as `https://github.com/immich-app/immich` into search finds that repository. If it is not in the catalog, the page says so and links to the file safety check and GitHub. The address of a tracked awesome list links to that list's page.
- On `/repos/` and list pages, an empty search now suggests a corrected spelling when that would find something ("comression" → "compression"), and `/repos/` offers a "Search by meaning" button with the same words.
- Removed the "Try … with the … filter" button for a language typed next to a keyword on list pages, because that search now works directly.

## 2026-12-28
- Keep the site up when it is crawled hard. On December 27 thousands of addresses requested filter, compare and similar-repository pages at once, and for about 35 minutes almost nothing answered. Each web process now renders at most five filter, compare, similar-repository or repository pages at a time; others wait up to three seconds, then get a 503 with `Retry-After`. The homepage, guides, the lists directory, and `/repos/` and list pages without filters are not limited.
- "Find similar", "Compare with another" and "Compare side by side" are now buttons instead of links, so crawlers that follow links no longer find millions of repository pairs. They open the same pages, and clicks that were counted before still are.
- Topic and language pages on `/repos/` and inside a list now say what they show, for example "GitHub projects tagged video-editing", with the number of repositories and the first three. Before, every one of them was titled "Search GitHub projects" or just the list name.
- "More filters" no longer opens by itself when a topic, license or other filter from it is active. On a phone the open panel put the first result of a topic page about 3,150 px down. Chips above the results still show each filter and remove it. The panel's help bubbles also no longer make desktop pages scroll sideways.
- Filter suggestions no longer repeat each option as hidden page text. They were most of the roughly 15,000 characters that came before the first result on `/repos/` for anything reading the page as text. The suggestions look the same.
- Deploy Prod now also checks that no old workers keep running, as happened on December 26. If the web or workers rollout has not finished after six minutes, it deploys that part again, up to three attempts, and then fails. Docker paused two of the three rollouts on December 28.

## 2026-12-27
- Bound web database connections per process during traffic bursts. Back off unavailable GitHub repositories for seven days without marking them synced, and keep dead links from marking a whole list broken.
- Stop two lists from raising list-mention counts across the site: `Correia-jpv/fucking-awesome-mac`, a copy of Awesome Mac, and the former `miantiao-me/awesome-homelab`, now a dashboard registry. Search, sorting, hidden gems, repository pages, comparisons, badges, social images, the API and MCP now use the rule `/hidden-gems/` already had. The lists shown for a repository match its count. Both lists keep their own pages and stay available in the list filter.
- Homepage: "Recently indexed" now shows the newest described repository from up to six different awesome lists. It used to show the last six imported, so one large import could fill it (on December 26 all six came from Awesome Game Security).
- `/repos/`: new title "Search GitHub Projects by Language, License and Activity", heading "Search GitHub projects", and a description that names the filters and gives the current repository and list counts.
- The repository safety guide now covers npm 12's `.npm-extension` files. In our test npm 12.2 ran one on `npm install`, `npm ls`, `npm outdated` and an unrelated `npx` command, without asking; `--ignore-scripts` stopped it. The guide's two commands also find npm's `dependencies` script, `pdm_build.py` and Cargo's `build =` setting.
- `/tools/github-repo-safety-check/` explains when npm 12 runs an `.npm-extension` file, and reports `extension-file` in `.npmrc`. It no longer reports `.npm-extension.js`, a name npm does not load.
- `/llms.txt` now points assistants to the public pages for finding similar repositories, comparing two, checking which files can run code, and the guides.
- Repository update RSS feeds linked to the old `awesome.lvtd.dev` domain over plain HTTP. Their links now use the site address. Feed readers may show recent entries once more, because the links identify them. Search crawlers are asked to skip the feed files, many of which are empty; the update pages stay crawlable.
- Deploy Prod now fails if the new revision has not answered 30 requests in a row within 15 minutes. On December 25 Docker paused a rollout, old and new servers both answered, and the job still reported success. Deploys also run one at a time. The check covers the web app, not the workers.

## 2026-12-26
- Fit the comparison tables in the open-source Postman alternatives guide on desktop, so the CI and account columns are no longer cut off.
- Publish a monthly-refreshed `/best/open-source-postman-alternatives/` guide comparing Bruno, Insomnia, Hoppscotch, Yaak, Hurl and Posting. It moves one Postman collection to each tool and runs the result against a local server: which scripts and tests survive, where passwords and tokens end up, and whether a failing test fails the run. It also tests Postman v12's v3 YAML files, which the command-line importers rejected, and covers licenses, account rules, recent commits, Newman's limits and the tools left out. The modern CLI tools guide links to it.
- Fix ordinary projects such as `jeffreytse/zsh-vi-mode` and `xxh/xxh` being hidden from list pages and search because they use the `awesome` GitHub topic. That topic alone now marks a repository as an awesome list only when its README links to at least 50 GitHub repositories, up from 3. Other list signals are unchanged. Affected repositories reappear after their next refresh.
- Publish `/tools/github-repo-safety-check/`, a free tool that lists the files in a public GitHub repository that can run code when you install, open or build it, and shows the commands inside them. It uses the rules from the repository safety guide, writes out hidden characters and long runs of spaces, says which files it could not read, and gives no score or verdict. The visitor's browser asks GitHub directly, so checks use none of the site's GitHub quota and the server never receives a typed repository name. Analytics record only the outcome (`repo_check_finished`). The tools page, homepage, `/hidden-gems/`, the safety guide and repository pages link to it; clicks are recorded as `repo_check_tool`, except from the guide.

## 2026-12-25
- Publish `/blog/how-to-check-if-a-github-repo-is-safe/`, a tested guide to checking a GitHub repository before running it. Sample repositories with harmless markers were cloned, opened and installed with Git, npm, pnpm, Yarn, Bun, pip, uv, Cargo, Go, Make, direnv, VS Code and Claude Code to record which steps ran its code. It adds two commands that list files that can run on their own, install commands that skip scripts, and a survey of how common those files are in 1,000 popular repositories. The homepage, repository pages, `/hidden-gems/` and the shortlisting guide link to it; those clicks (except from the guide) are recorded as `safety_guide`.
- Inline code in blog posts and `/best/` guides no longer shows literal backticks around it.

## 2026-12-24
- Accept Browse Awesome API keys on the read-only MCP server alongside OAuth.
- Add a public `/llms.txt` guide to MCP and API searches and link it from both site footers.
- Use only the application credential for catalog sync. Replace the 250/day discovery cap with per-list continuations, shared GitHub rate-limit pauses and exponential retry delays for failed repositories.

- Stop the 502 errors during deploys. The container had no health check, so Docker stopped the old server a few seconds after starting the new one, which needs about 90 seconds to come up. The image now reports healthy only after the web server has answered once (workers: after the database is reachable), so the old server keeps serving until then. After that first success the check always passes, so a slow server is not restarted by it.
- Fix `/hidden-gems/` still counting the former awesome-homelab list. GitHub renamed it to `agili-app/Awesome.Metrix.Bar`, and the exclusion only compared the current name. It now also compares the URL the list was added with.
- Publish `/hidden-gems/`, an indexable page of lesser-known GitHub repositories grouped into topics such as self-hosted apps, terminal tools, games and maps. A repository qualifies with 50 to 3,000 stars, a push in the last 180 days and a place on at least two awesome lists. Each topic shows up to eight, ordered by number of lists and then stars, with the lists that include it, first-commit year and last push. Two tracked lists do not count: `Correia-jpv/fucking-awesome-mac` republishes Awesome Mac, and `miantiao-me/awesome-homelab` now holds dashboards for a hardware display instead of a homelab list. Page data is cached for six hours. The homepage's Hidden gems shelf, the footer, the tools page and `/repos/` link to it, and it is in the sitemap. Clicks on its repository, list and filter links are recorded as fixed `hidden_gems_*` discovery actions.
- Record clicks on the links added in the December 23 redesign: view tabs, language and topic shortcuts, homepage shelves, Surprise me and tool cards. Their action names were missing from the analytics allowlist, so those clicks were not sent. Only the fixed names are recorded.
- The MCP server at `/mcp` now requires OAuth and a Browse Awesome account. Requests without a valid access token get `401` with a `WWW-Authenticate` header pointing at `/.well-known/oauth-protected-resource/mcp`. MCP clients that support OAuth handle the rest: they register at `/oauth/register`, open `/oauth/authorize` in the browser where you sign in (with GitHub) and choose Allow or Deny, then exchange the code at `/oauth/token`. PKCE with S256 is required, access tokens last one hour and refresh tokens 30 days, rotating on use. **Breaking:** clients configured before this change with no authentication stop working until they reconnect and sign in.
- Settings → AI agents shows the MCP endpoint, the setup prompt (now with OAuth instructions) and every MCP client connected to your account, each with a Disconnect button that revokes its tokens.
- The "Search awesome lists with MCP" guide and the README describe the sign-in step.

## 2026-12-23
- Add the MIT license for Browse Awesome, matching the existing package metadata.
- Rotate the starting list for daily discovery to prevent alphabetically early lists from repeatedly consuming the shared GitHub budget.

- Rework the homepage as a front door to the catalog instead of a second ranking page. It keeps the search box, adds one-click links to every `/repos/` view (Popular, Trending, Hidden gems, New, Most active, Curators' picks, Surprise me) and shows three short shelves: Trending this week, Hidden gems (a different handful on each visit) and Recently indexed. The category picker and ranking tabs are gone; old `/?category=…` and `/?ranking=…` links permanently redirect to the matching list or `/repos/` view. The list, similar-repository tool, guide and newsletter sections stay.
- Navigation: the "Discover" link is removed (the logo goes home), "Tools" is added, and signed-in visitors get an account menu behind their GitHub avatar with Liked, Starred, Settings, Admin (staff only), a Light/Dark/System theme choice and Sign out.
- List pages show repositories first. The growth chart moved into the header with a Stars / Repos / Commits switch; "Repos" plots how many GitHub repositories the README linked to at each scan and appears once a list has two scanned captures. The editorial introduction, list-specific starting points and guide links now come after the repository list.
- Settings is reorganized into Account, GitHub stars, Repository updates, Appearance, AI agents and Delete account, with a section menu. Appearance adds a Light/Dark/System theme choice; System follows the device.
- `/tools/` and both tools (similar repositories, compare repositories) use the catalog design: one input bar in the header, results as cards with avatars, and comparison columns with a star count beside each name. `/tools/` also links to Surprise me and the MCP guide.
- The admin panel is redesigned: six key numbers up top, then analysis activity, distribution by stars, recent repositories, scanner operations and accounts.
- Fix: "Surprise me" and the hidden-gem suggestions on `/liked/` could pick repositories that appear on only one list. They now require two, matching the Hidden gem label.

- Star sparklines on repository rows now cover 90 days instead of 30. Many repositories are captured less than once a week, so a 30-day window often held a single point and showed no line.
- Redesign the repository, list and update pages around discovery. `/repos/`, repository pages, `/lists/`, list pages, `/updates/`, repository update pages and `/liked/` share a new design system: self-hosted Geist and Geist Mono fonts, sage-tinted neutrals site-wide, and one set of buttons, pills, inputs, tabs and cards (`frontend/src/styles/catalog.css`, documented in `DESIGN.md`).
- `/repos/` and list pages have lens tabs: Popular, Trending (stars gained in 7 days), Hidden gems (50 to 3,000 stars, pushed in the last 6 months, ranked by how many lists include them), New (created in the last year), Most active (commits in 7 days) and Curators' picks (most list mentions). A lens is a `view=` URL parameter that fills in filters and a sort you have not set, so it combines with search and every existing filter. Unfiltered Trending and Most active rankings are cached for 10 minutes.
- Repository rows now show the owner's avatar, a two-line description, language, last push, list count, a 30-day star sparkline and one headline number that follows the active lens or sort. Lists, topics, tags and the remaining counts are behind "Lists, topics and stats". Repositories that qualify are labelled "Hidden gem".
- `/repos/` shows the most common languages and topics as one-click filters, sort and freshness apply as soon as you pick them, and "Surprise me" (`/repos/random/`) opens a random hidden gem. New filters: maximum stars (`max_stars`) and created within N days (`created_days`).
- Repository pages lead with six numbers (stars, commits, forks, open issues, awesome lists, stars since tracking), then history charts with an area fill and simpler range controls, a text preview of the README (sanitized, images removed, relative links pointed at GitHub), the lists the repository appears on, topic and tag links, and other indexed repositories from the same owner.
- `/lists/` is a card grid. Each card shows the list's three most-starred repositories and the language mix of its indexed repositories, with sort tabs instead of a form. List pages show the language mix as a bar you can click to filter.
- `/updates/` opens with the eight most recent published updates, each with an excerpt. A repository's updates page can be filtered to weekly or monthly, and each update links to the previous and next one.
- `/liked/` has sort tabs and, until you like something, suggests hidden gems.

- The homepage now links straight to ten awesome-list pages and to the similar-repository tool, neither of which it linked to before. "Find similar GitHub repositories" takes a GitHub URL and opens the results on `/tools/similar-github-repositories/`. "Browse by awesome list" shows the lists that have a reviewed introduction, most starred first, with each list's description and indexed repository count. The section is cached for five minutes. A list drops out if it is deactivated or no longer tracks the repository its introduction was reviewed against. The homepage search title is now "Browse Awesome: Search Projects From GitHub Awesome Lists", with a matching description. Clicks are recorded as fixed `landing_list`, `landing_lists_index` and `landing_similar_tool` discovery actions.
- The similar-repository tool accepts GitHub URLs copied from the address bar with a query string or fragment, such as `?tab=readme-ov-file` or `#readme`. Before, they returned an error.

## 2026-12-22

- Make the results table in `/blog/python-cli-library-comparison/` narrow enough to show all five libraries on desktop, with the details in a list below it.
- Publish `/blog/python-cli-library-comparison/`, a tested comparison of argparse, Click, Typer, Cyclopts and Python Fire. The same command was built in each library and run with the same good and bad input on December 22. It covers what each accepted or rejected, packages installed, startup time, current releases, and two recent changes: Typer no longer installs Click, and Click supports help text for arguments. The Python CLI section on the Awesome Python list page and the modern CLI tools guide link to it.
- Publish `/blog/awesome-lists-audit/`, an original audit of the 51,377 GitHub repositories linked from the READMEs of 218 awesome lists, checked live through GitHub's GraphQL API on December 21. It reports how many are gone (1.4%), archived (4.6%) or without a commit in over a year (37.9%), breaks the results down by stars and language, compares four lists' maintenance rules, and gives figures for 117 lists with links to their catalog pages. The `/lists/` directory intro and the repository shortlisting guide link to it.

## 2026-12-21

- Publish a monthly-refreshed `/best/self-hosted-google-photos-alternatives/` guide comparing Immich, Ente, PhotoPrism, LibrePhotos, Nextcloud Memories, Photoview and PiGallery2 on how phone photos get to the server, whether each app can use photo folders you already have, where face recognition runs, how a Google Takeout gets in, the minimum hardware its docs ask for, license, last commit, commits in the past 30 days and latest release, from the projects' READMEs, docs and the GitHub API on December 20. It covers Immich v4.0.0 (December 18) upgrade notes and points out that LibrePhotos' mobile app is not released yet and that immich-go's README lists Immich v2 and v3 support only.

## 2026-12-20

- robots.txt now asks crawlers to skip filtered, sorted and paginated catalog views and tool results: `/repos/?…`, `/lists/<slug>/?…`, `/tools/compare-github-repositories/?…` and `/tools/similar-github-repositories/?…`. These URLs have sent `noindex, follow` since December 16 and canonicalize to the unfiltered page, but their topic, sort and repository-pair combinations were still about 73% of all requests to the site in a 20-hour sample of December 19 access logs, mostly from GPTBot, PerplexityBot, OAI-SearchBot, ClaudeBot and Bingbot. The unfiltered pages, the `/lists/` directory and its pagination (the only links to every list), guides, `/best/` pages and repository update pages stay crawlable. Pages work the same for visitors.

## 2026-12-19

- Publish a monthly-refreshed `/best/modern-cli-tools/` guide to modern replacements for standard Unix commands: ripgrep (grep), fd (find), bat (cat), eza (ls), zoxide (cd), dust and duf (du and df), btop and bottom (top), procs (ps), sd (sed), delta (Git diffs), tealdeer (man examples), hyperfine (time) and xh (curl). For each it lists the defaults that differ from the original (for example, ripgrep and fd skip hidden and `.gitignore`d files, sd edits files in place, and eza's `-h`, `-S` and `-t` flags mean something different from `ls`), whether it is safe to alias over the original, install commands, license, last commit and commits in the past 30 days, from the projects' READMEs and the GitHub API on December 18. The Zsh plugins guide links to it.

## 2026-12-18

- Publish a monthly-refreshed `/best/claude-code-memory/` guide. It explains Claude Code's built-in memory (`CLAUDE.md` files and auto memory: where each is stored, what loads at session start, and how to turn auto memory off), then compares memory add-ons: claude-mem, MCP Memory Service, AgentMemory, Basic Memory, MemPalace and the reference memory server. For each it lists where memories are stored, which hooks run without you asking, what leaves your machine by default, what it costs and its license, from the projects' docs read on December 17. The open-source AI agents guide now points its Claude Code memory question to this page and no longer targets that keyword. Its claude-mem entry is corrected: the cloud-sync trial now needs no card, and the observer runs on your Claude subscription by default. The Claude Code plugins guide links to the new page from its claude-md-management section.

## 2026-12-17

- A repository's updates page (`/repos/<owner>/<name>/updates/`) now sends `noindex, follow` (meta tag and `X-Robots-Tag`) until the repository has at least one published update. Every catalog repository has this URL, so without a published update it was one of thousands of near-identical "No dispatches from this repo yet" pages that search engines could crawl and index. The page still works for visitors: subscribing and the RSS feeds are unchanged. It becomes indexable again as soon as an update is published. Update pages that already have published updates are unchanged.

## 2026-12-16

- `/sitemap.xml` is now one flat list of URLs instead of an index of section sitemaps. It holds only the pages we want people to land on from search: static pages, the `/guides/` hub, how-to posts and `/best/` pages. Awesome-list pages, the `/updates/` index and repository update pages are no longer in it. They stay public and linked from the site. The old `sitemap-<section>.xml` URLs permanently redirect to `/sitemap.xml`.
- robots.txt now blocks crawling of repository detail pages (`/repos/<owner>/<name>/`) and `/accounts/`. The repository search page (`/repos/`) and dated repository update pages (`/repos/<owner>/<name>/updates/…`) stay crawlable. Detail pages have carried `noindex` since October 30 and were still taking almost all of Googlebot's fetches.
- Filtered or paginated catalog URLs (`/repos/?…`, `/lists/?…`, `/lists/<slug>/?…`) now send `noindex, follow`, and their canonical still points to the unfiltered page. Unfiltered pages are unchanged.
- Ten high-traffic list pages now open with a short, editor-reviewed "About this list" section above the repository table: Awesome ChatGPT Repositories, Awesome Python, Awesome Agents, Awesome LLM (formerly Awesome ChatGPT), Awesome Claws, Awesome Alternatives in Rust, Awesome Observability, Awesome Selfhosted, Awesome Django and Awesome MCP Servers. Each one says who maintains the list and how it is organized, recommends 3–5 repositories from the list for common jobs (linking to GitHub), and notes one limitation, such as archived entries, projects the table can't show, or overlap with other lists. Intros are Markdown files in `apps/repos/list_intros/<slug>.md` with `slug`, `source`, `updated` and `reviewed_by` frontmatter. They render only on the unfiltered first page, and only while the list still tracks the GitHub repository named in `source`. Other lists are unchanged, and `manage.py check` rejects intro files with invalid frontmatter.

## 2026-12-15

- Merge the blog and `/best/` indexes into one `/guides/` hub. The top section, "Best open-source projects, updated monthly", lists every `/best/` guide. Below it, "Find and vet repositories yourself" lists the how-to articles. Topic chips (AI agents, Open-source AI, Command line, Evaluating repos, Finding repos) filter both sections in the browser, and every card still renders without JavaScript. `/blog/` and `/best/` now permanently redirect to `/guides/`, and the sitemap lists only `/guides/`. Every article keeps its URL. The navigation, footer ("Blog" → "Guides") and homepage links point to the hub. Article pages show a "Guides › Best of › topic" or "Guides › How-to" breadcrumb, and their `BreadcrumbList` schema now goes Home → Guides → article.
- Publish a monthly-refreshed `/best/zsh-plugins/` guide: Zsh plugins grouped by job (suggestions, syntax highlighting, completion, history search, directory jumping, alias reminders, Vim mode and prompts), each with its install line for Oh My Zsh and plain zsh, the load order its README requires, and its license, latest commit and 30-day activity from GitHub. It notes that Oh My Zsh has bundled zsh-autosuggestions and zsh-syntax-highlighting since September 2026, covers plugin managers and startup time, and links from the Awesome Zsh Plugins and Awesome CLI Apps list pages and from featured repository pages automatically.

## 2026-12-14

- Publish a monthly-refreshed `/best/claude-code-plugins/` guide: Claude Code plugins grouped by job (commits and pull requests, code review, feature work, security checks, custom guardrails, long-running loops, language servers, CLAUDE.md upkeep and MCP integrations), each with what it installs, what runs without being asked, what it needs first and the install command, read from Anthropic's official marketplace and each plugin's source. The Claude Code skills guide links to it, and featured repository pages link to it automatically.

## 2026-12-13

- The awesome lists directory (`/lists/`) now explains what an awesome list is and how many lists Browse Awesome tracks, and its search title and description are built from live catalog totals (for example "Awesome Lists: Search 210 Curated GitHub Lists"). The unfiltered first page also publishes `CollectionPage` + `ItemList` structured data for the lists it shows; filtered, sorted and later pages keep the site-wide schema.

## 2026-12-12

- Publish a monthly-refreshed `/best/claude-code-skills/` guide: 12 open-source Claude Code skill packs grouped by job (coding workflow, documents, security, front-end, Google Cloud, Obsidian, and installers), each with license, latest release, 30-day commit count, install command and what the install changes on your machine, plus popular repositories that aren't skill packs. The open-source AI agents guide now points its Claude Code skills answer to the new guide, and featured repository pages link to it automatically.

## 2026-12-11

- Add a free "Find similar GitHub repositories" tool at `/tools/similar-github-repositories/`: paste a GitHub URL or owner/repo to see the 12 indexed repositories whose descriptions and READMEs are closest to it, each with a one-click side-by-side comparison. Lookups are read-only and noindexed; the base page is indexable, in the sitemap and linked from the tools hub, repository search and every repository page's "Similar repositories" section. Rendered states and clicks are recorded as `similar_repositories_viewed` and fixed `similar_tool_*` / `repository_similar_tool` discovery actions, never the looked-up repository.

## 2026-12-10

- Publish a monthly-refreshed `/best/open-source-mcp-servers/` guide: 16 open-source MCP servers from Awesome MCP Servers grouped by job, each with license, latest release, 30-day commit count, install command and caveats, plus the popular servers that are now archived, deprecated, stalled or relicensed. The Awesome MCP Servers list page and the featured repository pages link to it automatically.
- Wrap long inline code such as install commands in blog posts and `/best/` guides so they no longer widen the page on phones.

## 2026-12-09

- Make the `/best/` guides reachable site-wide: a "Guides" item in the desktop and mobile navigation opens the guide index, and the homepage lists every guide with its data edition under "Best-of guides". The homepage guide links also add an "All articles" link to the blog. Clicks are recorded as fixed `nav_best_guides`, `landing_best_guide` and `landing_best_index` discovery actions.

## 2026-12-08

- Link the `/best/` guides from the catalog pages they draw on: list pages show "Guides built from this list" and repository pages show "Featured in Browse Awesome guides", derived from each guide's list links and featured repositories so monthly refreshes update them automatically. Clicks are recorded as fixed `list_best_guide` and `repository_best_guide` discovery actions.

## 2026-12-06

- Move the AI agent and open-source AI tool reports to evergreen `/best/` guides that are refreshed monthly at the same URL, with an updated date, data edition, a "What changed in this edition" section, a `/best/` index and sitemap section. Every earlier `/blog/` URL for these reports redirects permanently to its guide.
- Publish the first monthly category report: a four-part November 2026 series on AI agent repositories covering star growth, commit activity, hidden gems, and newcomers.
- Rewrite the November 2026 AI agent series around how people search (open-source AI agents, Claude Code skills and memory, Claude Code alternatives), with a researched write-up, install command, license and caveats for every featured repository.
- Keep wide blog tables inside a horizontal scroll area on small screens instead of widening the page.
- Blog posts can declare FAQs and featured repositories in frontmatter to render a visible FAQ plus FAQPage and ItemList structured data; headings now get anchor IDs for in-page links.

## 2026-12-05

- Offer a same-list retry when an empty keyword search ends in a language indexed in that collection.

## 2026-11-29

- Rebuild discovery around full-width weekly rankings, curated list categories, and recently indexed repositories. Pause ad placements and new advertising purchases.

- Introduce the Browse Awesome binoculars identity across the site, browser icons, and social previews, and link the official X profile.

- Add a tested argument-parsing example to Awesome Python for readers choosing between wrapping a function and declaring a CLI.

## 2026-11-26

- Identify uhub’s renamed Awesome LLM collection while keeping its original list URL and ChatGPT search name.

## 2026-11-24

- Reuse the homepage commit ranking for five minutes instead of sorting the catalog on every visit.

## 2026-11-23

- Correct the Django discovery guide’s path from a catalog stack label to the upstream dependency declaration.

## 2026-11-20

- Offer a catalog-wide search when a curated list has no matching repositories,
  keeping the search term, repository filters, and sort order.

## 2026-11-19

- Keep signed-in catalog search text out of analytics and analytics logs. Retain
  whether a term was entered, result counts, and recognized search options.

## 2026-11-18

- Extend the original Django history evaluation guide with a reproducible disposable PostgreSQL trial of ordinary bulk and raw-SQL writes, trigger/event checks and rollback. Keep the earlier SQLite observations separate; add section navigation without expanding Markdown permissions.

## 2026-11-16

- Connect repository comparison to task-specific license evidence, Django
  dependency-role checks and the existing synthetic history write-path trial.
  Keep these optional guides separate from catalog findings, with fixed,
  input-free discovery labels.

## 2026-11-09

- Add a reproducible Django history-package evaluation walkthrough and isolated
  synthetic fixture for saves, bulk writes, tracked relations, deletion and
  rollback. Link from the Django dependency guide; distinguish checked behavior
  from security guarantees, performance and universal package rankings.

## 2026-11-08

- Help Awesome Django visitors distinguish reusable-package discovery from
  studying complete applications. Link scoped authentication search, upstream
  categories, and the existing dependency-evidence guide without classifying
  text matches as verified packages or changing catalog results.

## 2026-11-07

- Offer repository search when a term finds no awesome lists, carrying only that
  term and explaining why list history and sorting do not transfer. Keep discovery
  telemetry limited to a fixed action label, without the search text or URL.

## 2026-11-06

- Start a repository comparison from each public repository-search result with that candidate
  already entered. Private starred and liked collections keep their existing cards;
  the new click signal records only a fixed action label, not a repository or query.

## 2026-11-05

- Add internal recovery actions to unobserved repository-comparison columns: edit the corresponding identity without clearing the other choice, or return to repository search. Keep catalog absence explicit and track only fixed action labels, not entered identities.

## 2026-11-04

- Extend the repository shortlisting guide with a reproducible Docker/Sysadmin cross-list search, pinned source-identity checks, and a path from stored membership to upstream requirements verification.

## 2026-11-02

- Add an optional second awesome-list membership filter to repository search so developers can inspect projects shared by two lists, while retaining other requirements and distinguishing stored membership from independent endorsement.

## 2026-11-01

- Add a same-task Click/Typer comparison starting point to Awesome Python,
  distinguishing CLI libraries from ready-to-run apps. Show it only when both
  public list members are available and the visitor has not refined the list;
  use source documentation and fixed, input-free discovery labels.

## 2026-10-31

- Explain license-label exclusions at empty search results, with a one-click
  recovery that removes only the label while retaining the task, other filters,
  and catalog scope. Link the worked evidence guide from the filter and recovery
  state; keep private-star actions out of discovery click tracking.

## 2026-10-30

- Add a worked license-label discovery guide: recover an overlooked dual-licensed
  ripgrep candidate, inspect pinned upstream files, and keep evidence separate
  from permission or compatibility decisions. Link it from the homepage and
  repository-shortlisting guide; retain repository-detail noindex boundaries.


- Remove GitHub repository detail pages from XML sitemaps and mark their HTML and
  HTTP responses `noindex, follow`. Keep the pages accessible, preserve crawling
  so search engines can process removal, and refresh sitemap cache namespaces.
  Editorial guides, curated lists, tools and published update pages are unchanged.

## 2026-10-29

- Add list-scoped browser, Telegram and Ollama search starting points to the
  ChatGPT repository list, with upstream verification prompts and fixed,
  input-free discovery labels. Keep refined browsing and catalog data unchanged.

## 2026-10-28

- Carry a repository from its detail page into the comparison tool, ready for a
  second choice. Distinguish prepared, example, matched and unavailable result
  views with fixed analytics labels; never capture comparison inputs.

## 2026-10-27

- Add a server-rendered GitHub repository comparison tool with stored metadata dates,
  awesome-list source links, explicit missing observations and an evaluation method;
  keep query-string results out of the index and leave catalog records unchanged.

- Add an exact stored-license-label filter to website repository search, including
  awesome-list and imported-star scopes, with matching suggestions, removable chips and
  query-preserving empty-result recovery. Keep upstream license verification
  explicit; no license-compatibility or reuse-permission judgment is made.

## 2026-10-25

- Publish a Django repository-discovery guide with pinned manifest examples, a dependency-role worksheet and process diagram; link it from detected-stack starting points and the shortlisting guide, with matching structured steps.

## 2026-10-23

- Add actionable empty-result recovery for repository search and list browsing: keep the search while removing other filters, reset within the current catalog or starred scope, and measure public recovery actions without query text.

## 2026-10-22

- Link repository growth summaries and catalog Momentum filters to worked star-growth examples, with privacy-safe discovery click labels.

## 2026-10-21

- Publish a source-checked GitHub star-growth explainer with worked baseline and missing-history examples, contextual discovery links, and breadcrumb schema for general blog posts.

## 2026-10-20

- Add detected-stack starting points to unfiltered repository search, with catalog-backed availability, explicit detection limits and privacy-safe navigation labels.

## 2026-10-19

- Connect detected instruction and planning files on repository pages to the existing file-filtered catalog, with explicit detection limits and a fixed privacy-safe discovery event.

## 2026-10-18

- Add a CLI coding-agent entry to the awesome-list task chooser, using the current active list route and a privacy-safe discovery label; rebalance the cards for desktop browsing.

## 2026-10-17

- Add scoped coding-agent, multiplexer, and harness searches to the CLI coding-agent list, with upstream-evaluation guidance, MCP discovery help, and privacy-safe task-click labels.

## 2026-10-16

- Restore IndexNow after the repository rename; notify only sitemap changes across deployments, migrate cached checkpoints, and avoid full-catalog submissions when a cache is missing.

## 2026-10-15

- Replace the repository detail page's unsupported “Actively maintained” badge with stored archive status, show unchecked metadata explicitly, and link to the repository shortlisting checklist.
- Add a tested offline saved-page guide and reusable archive fixture, linked from self-hosted discovery; distinguish capture checks from application backup recovery.

## 2026-10-14

- Stop sending exceptions to PostHog error tracking from the browser, Django views, logs, and background jobs; Sentry remains the error tracker.
- Publish a tested MCP awesome-list search guide with pagination, README limits, upstream verification, and homepage discovery links.

## 2026-10-13

- Measure list-discovery shortcuts with fixed task labels, without search text or link labels; allowlist catalog telemetry parameters to keep arbitrary URL input out of those events.

## 2026-10-12

- Add a bookmark-project discovery shortcut and repository evaluation guide to the self-hosted list; keep filtered and paginated views focused.

## 2026-10-11

- Refresh side-rail ads with ShipRust, TastefulKit, nitpick, PGSandbox, CiteGuild, and Staleaway; remove Ask HN Digest, Tech Job Alerts, and TalentLeads while retaining the paid sponsor placement.

- Add task-based starting points to the awesome-list directory, with current catalog links, signal explanations, and a repository-shortlisting guide link; keep filtered and paginated results focused.

## 2026-10-10

- Add a relevant Djass background-task comparison to the repository-shortlisting guide’s Django example.

- Publish a practical GitHub repository-shortlisting guide with checked filter explanations, an evidence worksheet, and catalog discovery links.
- Add organization-author metadata and structured steps for the guide while retaining the existing Markdown safety boundary.

## 2026-10-08

- Keep missing-page responses independent of database-backed layout context so unknown URLs return 404 and slashless catalog URLs redirect correctly; omit trackers and schema on error pages.

- Set up IndexNow ownership verification, hourly paginated-sitemap change notifications, and post-deploy resubmissions with batching, retries, and success-only checkpoints.

## 2026-10-07

- Use the loaded PostHog SDK client, not its bootstrap queue, for browser navigation events.
- Fix browser analytics scrubbing for nullable SDK properties and preserve the public project routing token.
- Add a public weekly discovery newsletter signup with double opt-in, CSRF validation,
  a honeypot, shared-cache rate limiting, and recoverable provider errors. Existing
  per-repository update subscriptions are unchanged.

## 2026-09-29

### Removed

- Remove this repository's ReviewGate PR-review GitHub Actions workflow; retain application CI and deployment workflows.


Changes are grouped by date, newest first. Historical dates reflect the commits
that recorded each entry.

## 2026-10-07

- Connected Browse Awesome to its own PostHog project with web/product analytics,
  HTMX-aware pageviews, catalog and outbound-link events, and consistent profile IDs.
- Added browser/server error tracking, structured OTLP logs, HTTP/MCP traces, and
  AI model/embedding usage telemetry without exporting AI message content.
- Fixed backend event capture for the current PostHog SDK and documented telemetry
  configuration, privacy controls, verification, and rollback.

## 2026-09-23

- Restored individual repository detail pages to the XML sitemap by reverting PR #141.
- Grouped changelog entries by date, newest first, using Git history for existing entries.

## 2026-08-17

- Awesome: added repository-specific Open Graph images with real 30-day star charts,
  star and commit growth, update freshness, awesome-list counts, and honest
  insufficient-history states.
- Awesome: added an inferred repository-history chart option that connects a zero-value point at the GitHub creation date, or first commit when creation metadata is unavailable, to the first observed capture.
- Awesome: pinned the production deploy workflow's uv version so deployments no longer depend on a GitHub API lookup for the latest release.

## 2026-08-06

- Awesome: split the oversized sitemap into a cached index and lightweight paginated sections,
  while loading only the database fields required to render sitemap entries.

## 2026-08-04

- Awesome: redesigned repository detail headers around a theme-aware decision dashboard, consolidated activity, metadata, classification, technology stack, and awesome-list membership into the header, moved repository updates into a modal, added a compact AI development signal summary, and made growth charts focus on observed snapshots without dense per-capture markers.

## 2026-08-03

- Awesome Stripe webhooks and success-page refreshes now require the exact configured Price ID
  for the matching product before creating purchases or changing account access.

## 2026-07-28

- Awesome: added a beta-quality notice above generated weekly and monthly repository update posts.

## 2026-07-27

- Awesome: initialized a measured SEO sprint roadmap with brand context, keyword research, technical findings, internal-link inventory, and off-page targets.
- Awesome: added a repository discovery landing page with recent, 7-day star-growth, and 7-day commit-growth showcases.
- Awesome: added opt-in Stripe test-mode smoke checks for all three paid products.
- Awesome: moved full repository search from the root landing page to `/repos/`.
- Awesome: restored TrustMRR-style side sponsor rails on the landing page and moved the highlighted repository directly below the hero.
- Awesome: refreshed side-rail ads for Rowset, Djass, and LVTD, and opened the former Cleanapp and OSIG placements to new sponsors.
- Awesome: sponsor ads now collect a destination URL and expire after their purchased 30-day placement.
- Awesome: gave landing-page repository names more room with six cards in a three-column desktop grid.
- Awesome: made Stripe webhook fulfillment replay-safe so retries do not duplicate completion side effects.

## 2026-07-24

- Awesome admin panel now tracks 1/7/30-day repository analysis coverage, daily parser activity, star-band distribution, and recently added repositories.

## 2026-07-20

- Awesome: added restrained playful copy to rare empty and success states, a first-liked-repository flourish, and an open-source console easter egg.

## 2026-07-05

- Awesome: added OpenRouter app attribution headers for AI and embedding requests using `SITE_URL`.

## 2026-07-04

- Awesome: blog posts now publish from checked-in Markdown files in `apps/blog/posts`, with frontmatter-driven SEO metadata, JSON-LD, and sitemap entries.
- Awesome: added a dedicated blog app with public Markdown-backed blog pages and published-post sitemap entries.
- Awesome: removed the database-backed blog models, admin screens, and hidden staff-only blog CRUD/review/publish API endpoints.

## 2026-06-22

- Awesome: added repository update newsletters with tracked commits, generated issues, RSS feeds, and email delivery.
- Awesome: added a public repository updates hub, signed-in user email subscriptions, settings subscription management links, and sitemap entries for published update archives and posts.

## 2026-06-19

- Awesome: added time-horizon controls to repository detail history charts, including 7-day, 30-day, 90-day, 1-year, all-time, and custom date ranges.
- Awesome: repository filters now use typed datalist controls for long ecosystem/list choices and a compact inline help affordance for momentum filter explanations.
- Awesome: colorized repository and awesome-list catalog signals with a consistent palette for source metadata, detected stacks, generated insights, momentum, and issue states.

## 2026-06-18

- Awesome: changed the default OpenRouter newsletter model to DeepSeek V4 Flash for cheaper high-volume commit summaries.
- Awesome: moved public generated repository report archives and RSS feeds from `/newsletters/` to `/updates/`, with permanent redirects from old report URLs.
- Awesome: split CI into parallel Python quality, frontend, and pytest jobs with pytest-only settings, strict markers, and slow-test duration reporting.
- Awesome: redesigned repository detail pages into a single-column content flow with full-width history charts and readable similar-repository cards.

## 2026-06-17

- Awesome: repository and awesome-list star/commit history charts now start from zero at the first commit date when that metadata is available.

## 2026-06-14

- Awesome: added a Streamable HTTP MCP endpoint at `/mcp` for AI agents to search repositories and awesome lists.
- Awesome: made the MCP server public, mounted it through the top-level ASGI app, added request/tool monitoring, and added a Settings setup prompt.
- Awesome: moved MCP setup from a standalone public page into a compact Settings card with a copyable AI-agent setup prompt.
- Awesome: switched web serving from WSGI to ASGI so the FastMCP app runs with its native lifespan instead of a Django forwarding adapter.

## 2026-06-13

- Awesome: explicitly keep shared side sponsor rails enabled on repository detail pages.

## 2026-06-12

- Awesome: added a multi-select repository file filter for AI/project instruction files such as `AGENTS.md`, `CLAUDE.md`, and `.github/copilot-instructions.md`.
- Awesome: compacted repository-detail dependency files into wrapping chips with an overflow count.
- Awesome: repository-detail AI development file paths now link to their GitHub blob URLs.

## 2026-06-09

- Awesome: split repository search-card tags into labeled stack, GitHub topic, and generated-tag rows, and added license/open-issue context.

## 2026-06-08

- Awesome: repository velocity and star-growth filters now require observed recent capture history instead of falling back to all-time tracked growth.

## 2026-06-06

- Awesome: show a GitHub-star badge next to the liked heart when a repository is in the signed-in user's imported starred repos.
- Awesome: keep authenticated pages rendering if a user record is temporarily missing its profile.
- Awesome: removed shareable repository badge embed cards from repository detail pages.

## 2026-06-05

- Awesome: added shareable SVG repository badges for star history, commit history, and 7/30-day star-growth and commit-velocity deltas.

## 2026-06-04

- Awesome: added experimental keyboard shortcuts with inline key hints for site navigation, slash search focus, list browsing, pagination, and theme toggling.
- Awesome admin panel now shows each recent user's imported starred-repository count and starred-import status.
- Awesome: expanded analytics coverage for search, repository likes, starred imports, and checkout events while avoiding email-based PostHog identification.

## 2026-06-03

- Awesome: added a $4 one-time Remove Ads Stripe checkout from Settings, backed by a profile flag that hides side ads and highlighted repository placements after payment.
- Awesome: use valid stored GitHub OAuth tokens as a background repository sync pool after the primary `GITHUB_TOKEN`.

## 2026-06-02

- Awesome: record awesome-list GitHub metadata snapshots and show list-level likes/stars and commit charts on awesome-list detail pages.
- Awesome: added repository search filters for detected frameworks, unmaintained repositories, tracked commit velocity, tracked star growth, and sort direction.
- Awesome: added a recently-starred sort for personal GitHub starred repository search.
- Awesome: optimized root and starred repository search pages by skipping unused history-growth annotations and caching public filter metadata.
- Awesome: refined Sentry performance instrumentation with configurable HTTP/background trace sampling, Django middleware/cache spans, and separate breadcrumb/event/log levels.
- Awesome: repository search results no longer show tracked commit-growth deltas.
- Awesome: unified repository search filters across global search, awesome-list repository search, and personal starred-repository search.
- Awesome: compacted repository-detail AI development signals into summary badges and bounded config-path lists.
- Awesome: moved desktop side sponsor rails closer to the viewport edges while keeping page content centered.
- Awesome: fixed the sponsor ad checkout form so it includes a CSRF token when rendered from side-ad rails.
- Awesome: keep personal Starred and Liked nav links hidden from anonymous visitors.
- Awesome: keep explicitly liked repositories visible in the personal liked page even when hidden from public catalog search.

## 2026-06-01

- Awesome: added one-time Stripe checkout onboarding for $1,000 sponsor ads, including a TrustMRR-style modal, post-payment notification email, and paid ad-details submission flow.
- Awesome: added a daily generated-tag backfill task so existing repository rows get tagged outside GitHub metadata refreshes.
- Awesome: added opt-in GitHub starred repository imports with a personal starred-repo search surface and daily user-token refreshes.
- Awesome: added a liked repositories page for authenticated users.
- Awesome: detect repository dependency manifests during sync, infer package managers and stacks such as Django, Next.js, Rails, and Axum, and expose stack/package-manager filters in the UI, API, and MCP search tools.
- Awesome: store repository website links from GitHub metadata or description URLs and show them on repository pages.
- Awesome: added Settings to the account navbar, simplified Settings around GitHub imports and future repository update preferences, and moved awesome-list requests into the Lists page flow.
- Awesome: GitHub signups now land on Settings so starred-repository imports stay off by default until the user clicks the import CTA.
- Awesome: updated default contact email and production domain references to rasul@lvtd.dev and awesome.lvtd.dev.
- Awesome: replaced separate public/app navigation with a shared search-first navbar that exposes repos, lists, starred repos, liked repos, and list requests.
- Awesome: repository generated-tag prompts now include known language, GitHub topics, and AI-development signals.
- Awesome: trapped keyboard focus inside the list-request and delete-account modals.
- Awesome: return users to Settings after connecting GitHub and style the allauth connected-accounts fallback page.

## 2026-05-31

- Awesome: added optional Chatwoot live-chat widget support configured with `CHATWOOT_BASE_URL` and `CHATWOOT_WEBSITE_TOKEN`.
- Awesome: added local logo assets and wired the navbar, favicon, touch icon, README, and base social metadata to the new branding.
- Awesome: ingest GitHub awesome-list READMEs, index the linked repositories, and expose searchable repository/list detail pages with stars, freshness, archive-state, and cross-list counts.
- Awesome: added an admin-panel flow to create new awesome-list sources and queue their initial scan.
- Awesome admin panel now shows GitHub API rate-limit status for the configured scanner token.
- Awesome admin panel now lets superusers retry scans for existing awesome-list repos.
- Awesome: added a daily scheduled task that queues a capped number of newly discovered repositories from awesome-list READMEs.
- Awesome: added pgvector-backed repository embeddings from GitHub descriptions and READMEs via OpenRouter/PydanticAI.
- Awesome search filters now expose semantic relevance mode for repository queries.
- Awesome: record repository metadata snapshots on every GitHub refresh and show tracked star growth in repository search/detail pages.
- Awesome: record default-branch commit counts during repository refreshes and show commit growth in repository history.
- Awesome: added a daily budgeted repository refresh that walks the oldest-synced repositories first and uses the same full-source sync path as manual repository rescans.
- Awesome: store each ingested repository README alongside the GitHub API metadata.
- Awesome: detect AI development config files during repository sync and add an AI dev signals filter to repository search.
- Awesome: generate repository discovery tags from descriptions and READMEs, and add filters for generated tags and GitHub topics.
- Awesome: added an awesome-list directory and detail pages with stored list activity metrics including stars, commits, README repository counts, forks, issues, and scan freshness.
- Awesome: added D3 charts to repository detail pages for historical stars and commit counts.
- Awesome: added search, filters, and sorting to awesome-list detail repository tables.
- Awesome: added superuser-only catalog maintenance controls on awesome-list and repository detail pages, plus a missing-repository discovery action for awesome lists.
- Awesome search now has desktop side sponsor placements for future ads.
- Awesome: show semantically similar repositories on repository detail pages when pgvector embeddings are available.
- Awesome: added API endpoints for authenticated repository search, repository detail, awesome-list search/detail, and list-scoped repository search.
- Awesome: added a public awesome-list request form with an admin-reviewable request queue.
- Awesome: repository topic badges now link to the matching topic-filtered search results.
- Awesome: expanded desktop side sponsor rails to ten placements, including one open "Get sponsored" slot.
- Awesome: store first-commit dates for awesome lists and repositories, show them in search/detail pages, and add age filters.
- Awesome: added a management command to backfill first-commit dates for existing awesome-list and repository rows.
- Awesome: detect awesome-list repositories during repository sync and hide them from normal repository browse/search surfaces.
- Awesome: renamed product-facing copy and brand assets to the shorter product name.
- Awesome: awesome-list detail pages now show list-level GitHub stars and commits instead of aggregate repository growth charts.
- Awesome: replaced placeholder side-rail sponsor slots with equal-height ads for LVTD projects and attribution-tagged outbound links.
- Awesome: standardized page width around global side ad rails with five sponsor slots on each side.
- Awesome: repository search is now the root landing page, with `/repos/` permanently redirecting to `/` and a prominent link to the `/lists/` awesome-list directory.
- Awesome: admin navbar now links directly to Repos and Lists instead of Dashboard and Settings.
- Awesome: moved repository search filters into a compact vertical modal opened from a single filter button.
- Awesome admin-panel add flow now only asks for the GitHub URL; list names and slugs are derived automatically from the source repo.
- Awesome: repository detail history now relies on D3 charts instead of duplicating growth cards and a snapshot table.
- Awesome: GitHub star counts now render with thousands separators, and repository search results no longer show tracked star-growth deltas.
- Awesome: moved the MCP endpoint into its own Django app and rebuilt it on FastMCP while keeping API and MCP search payloads on shared service functions.
- Awesome: fixed invalid nested links on awesome-list repository cards that created empty clickable containers.
- Awesome: loosened desktop side sponsor rail spacing so ad cards no longer crowd or overlap their copy.
- Awesome: repair repository migration graph ordering so production can migrate past the AI-development and activity merge branches.
- Awesome admin panel now bounds the Recent awesome lists card height so long list histories do not stretch the dashboard row.
- Awesome: include `django.contrib.postgres` so pgvector HNSW indexes pass Django production checks.
- Awesome: removed manifest-dependent logo static references so production template rendering works after `collectstatic`.
- Awesome: run generated-tag sync when a repository has no stored generated tags, including metadata-only refreshes.
- Awesome: removed side sponsor rail reservations from awesome-list detail pages to keep the repository list layout balanced.
- Awesome landing pages no longer render a public navbar.
- Awesome: removed the feedback collection widget, API endpoint, admin feedback stats, and stored feedback model.

## 2026-05-22

- Awesome-list scans now log start/finish/failure details and surface empty scans or sync failures in the admin panel.

## 2026-05-21

- Frontend assets now use Tailwind CLI plus Django staticfiles instead of a JavaScript bundler.
- AI-assisted development guidance now uses tool-neutral `AGENTS.md` files
  instead of agent-vendor-specific instruction files.
- Deployments now use one shared Docker image, one CapRover deploy workflow, and explicit `APP_PROCESS_TYPE` guards to choose server vs. worker at runtime.
- Align template runtimes on Python 3.14.5, Django 6.0.5, Node.js 24.15.0 LTS, PostgreSQL 18, and Redis 8.6.3.
- Sentry setup now includes release metadata, configurable tracing/profiling/log settings, logging breadcrumbs/events, and the `before_send` hook by default.
- Fly.io deployment support with `fly.toml`, web and worker process groups, migration release commands, and `DATABASE_URL` support.
- HTMX, django-htmx middleware, Alpine.js, and frontend rules for Django-native interactivity.
- `ALLOW_SIGNUPS` environment flag (default `True`) to pause new email/social registrations while keeping existing user logins available.
- Removed Stimulus, Webpack, `python-webpack-boilerplate`, manifest loading, and generated Webpack configuration.
- Local Docker Compose now waits for the frontend watcher to finish its first asset build, and `npm run watch` now keeps browser modules in sync while editing JavaScript.
