---
title: "The most-used Python, JavaScript, Rust and Go packages in popular GitHub projects"
seo_title: Most Used Python, npm, Rust and Go Packages on GitHub
description: >-
  Browse Awesome read the dependency files of the 1,000 most-starred GitHub projects in Python,
  JavaScript and TypeScript, Rust and Go. See which packages the most projects list, how the
  common alternatives compare, and which popular ones have been archived.
meta_description: Which packages do popular GitHub projects really use? Ranked from the dependency files of 4,000 repositories in Python, JavaScript, Rust and Go. January 2027.
published_at: 2027-01-02T02:30:00+03:00
updated_at: 2027-01-02T02:30:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Repository discovery
tags:
  - Dependencies
  - Open source
  - Packages
keywords:
  - most used python packages
  - most used npm packages
  - most popular rust crates
  - most used go packages
  - most popular python libraries 2027
faq:
  - question: What is the most-used Python package in popular GitHub projects?
    answer: >-
      pytest. 61% of the 864 popular Python projects we could read list it. Among packages that
      projects mostly need to run, rather than to test or build, numpy leads with 50%, followed by
      requests with 44%.
  - question: What are the most-used npm packages?
    answer: >-
      Among 937 popular JavaScript and TypeScript projects, typescript comes first with 76%, then
      @types/node with 65% and eslint with 55%. Among packages used mostly at runtime, react leads
      with 49% and zod is third with 32%.
  - question: What are the most popular Rust crates?
    answer: >-
      serde and serde_json. 87% and 82% of 988 popular Rust projects list them. clap and tokio follow
      with 62% each. By downloads, the most popular crate is syn, which most projects only get
      through other crates.
  - question: Is a package with more downloads used by more projects?
    answer: >-
      Not always. Downloads also count packages pulled in by other packages, and every automated
      build. boto3 is the most-downloaded package on PyPI, but 15% of the popular Python projects we
      read list it.
---

Download counts tell you what gets installed, often by automated builds or because another package asked for it. We wanted to know what projects list themselves. So on January 1, 2027, we read the dependency files of the 1,000 most-starred GitHub projects in each of four groups: Python, JavaScript and TypeScript together, Rust, and Go.

**The package most popular projects list is pytest in Python (61%), typescript in JavaScript and TypeScript (76%), serde in Rust (87%) and testify in Go (57%).**

Jump to [Python](#python), [JavaScript and TypeScript](#javascript-and-typescript), [Rust](#rust), [Go](#go), [the alternatives side by side](#which-alternative-do-popular-projects-pick) or [the archived packages that are still in use](#popular-packages-that-are-archived). You can also [download the counts](/static/data/github-package-usage-2027-01.csv) for the 7,284 packages that at least five projects list (CSV).

A project counts once per package, however many of its files mention it. Each share is out of the projects where we found at least one outside package.

## Python

The 15 packages most often needed to run the project, from 864 projects:

| Rank | Package | What it does | Projects | Share | PyPI download rank |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | [numpy](https://pypi.org/project/numpy/) | arrays and math | 430 | 50% | 21 |
| 2 | [requests](https://pypi.org/project/requests/) | HTTP client | 383 | 44% | 10 |
| 3 | [pillow](https://pypi.org/project/pillow/) | image processing | 343 | 40% | 44 |
| 4 | [pyyaml](https://pypi.org/project/pyyaml/) | YAML files | 314 | 36% | 9 |
| 5 | [pydantic](https://pypi.org/project/pydantic/) | data validation | 283 | 33% | 13 |
| 6 | [torch](https://pypi.org/project/torch/) | machine learning (PyTorch) | 261 | 30% | 420 |
| 7 | [pandas](https://pypi.org/project/pandas/) | data tables | 245 | 28% | 47 |
| 8 | [tqdm](https://pypi.org/project/tqdm/) | progress bars | 223 | 26% | 72 |
| 9 | [openai](https://pypi.org/project/openai/) | OpenAI API client | 217 | 25% | 96 |
| 10 | [fastapi](https://pypi.org/project/fastapi/) | web APIs | 212 | 25% | 65 |
| 11 | [httpx](https://pypi.org/project/httpx/) | HTTP client with async support | 212 | 25% | 28 |
| 12 | [transformers](https://pypi.org/project/transformers/) | Hugging Face models | 208 | 24% | 293 |
| 13 | [uvicorn](https://pypi.org/project/uvicorn/) | web server for async apps | 201 | 23% | 37 |
| 14 | [packaging](https://pypi.org/project/packaging/) | version numbers and package metadata | 198 | 23% | 2 |
| 15 | [scipy](https://pypi.org/project/scipy/) | scientific computing | 197 | 23% | 82 |

Ranks 12 to 15 are only 11 projects apart, so don't read much into their order. The download rank comes from [Top PyPI Packages](https://hugovk.github.io/top-pypi-packages/) for the last 30 days.

**Tools for testing and building:** pytest (61%), setuptools (44%), ruff (37%), pytest-cov (29%), mypy (24%), pytest-asyncio (23%), pytest-xdist (22%), wheel (22%), hatchling (21%), pre-commit (20%).

**AI explains part of this list.** 60% of these projects list at least one of 30 AI packages we looked for, such as openai, torch or transformers. Among the 344 that list none, the order is pytest (51%), requests (39%), setuptools (36%) and ruff (32%), and pydantic drops from 33% to 12%.

To see projects built on one of these, filter the catalog by [FastAPI](/repos/?stack=fastapi), [Django](/repos/?stack=django) or [Flask](/repos/?stack=flask).

## JavaScript and TypeScript

The 15 packages most often needed to run the project, from 937 projects:

| Rank | Package | What it does | Projects | Share |
| ---: | --- | --- | ---: | ---: |
| 1 | [react](https://www.npmjs.com/package/react) | user interfaces | 459 | 49% |
| 2 | [react-dom](https://www.npmjs.com/package/react-dom) | React in the browser | 439 | 47% |
| 3 | [zod](https://www.npmjs.com/package/zod) | data validation | 301 | 32% |
| 4 | [semver](https://www.npmjs.com/package/semver) | version comparison | 244 | 26% |
| 5 | [express](https://www.npmjs.com/package/express) | web server | 191 | 20% |
| 6 | [clsx](https://www.npmjs.com/package/clsx) | builds `className` strings | 183 | 20% |
| 7 | [dotenv](https://www.npmjs.com/package/dotenv) | loads `.env` files | 179 | 19% |
| 8 | [chalk](https://www.npmjs.com/package/chalk) | terminal colors | 171 | 18% |
| 9 | [ws](https://www.npmjs.com/package/ws) | WebSockets | 169 | 18% |
| 10 | [yaml](https://www.npmjs.com/package/yaml) | YAML files | 167 | 18% |
| 11 | [lodash](https://www.npmjs.com/package/lodash) | utility functions | 150 | 16% |
| 12 | [lucide-react](https://www.npmjs.com/package/lucide-react) | icons | 148 | 16% |
| 13 | [uuid](https://www.npmjs.com/package/uuid) | unique IDs | 147 | 16% |
| 14 | [js-yaml](https://www.npmjs.com/package/js-yaml) | YAML files | 144 | 15% |
| 15 | [tailwind-merge](https://www.npmjs.com/package/tailwind-merge) | merges Tailwind classes | 142 | 15% |

**Tools for testing and building:** typescript (76%), @types/node (65%), eslint (55%), prettier (45%), @types/react (44%), vitest (41%), @types/react-dom (40%), vite (39%), husky (30%), jsdom (29%).

Three in four of these projects list `typescript`, and GitHub labels 591 of the 1,000 we started from as TypeScript. 23% list an AI package, most often the MCP SDK (`@modelcontextprotocol/sdk`, 14%) or Vercel's `ai` (10%).

Browse projects that use [React](/repos/?stack=react), [Vue](/repos/?stack=vue), [Next.js](/repos/?stack=nextjs) or [Express](/repos/?stack=express).

## Rust

The 15 crates most often needed to run the project, from 988 projects:

| Rank | Package | What it does | Projects | Share | crates.io download rank |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | [serde](https://crates.io/crates/serde) | turns data into Rust types and back | 855 | 87% | 25 |
| 2 | [serde_json](https://crates.io/crates/serde_json) | JSON | 807 | 82% | 23 |
| 3 | [clap](https://crates.io/crates/clap) | command-line arguments | 615 | 62% | 119 |
| 4 | [tokio](https://crates.io/crates/tokio) | async runtime | 608 | 62% | 66 |
| 5 | [regex](https://crates.io/crates/regex) | regular expressions | 542 | 55% | 55 |
| 6 | [anyhow](https://crates.io/crates/anyhow) | error handling in apps | 541 | 55% | 73 |
| 7 | [thiserror](https://crates.io/crates/thiserror) | custom error types | 522 | 53% | 8 |
| 8 | [libc](https://crates.io/crates/libc) | bindings to the C library | 517 | 52% | 11 |
| 9 | [rand](https://crates.io/crates/rand) | random numbers | 492 | 50% | 5 |
| 10 | [base64](https://crates.io/crates/base64) | Base64 encoding | 480 | 49% | 7 |
| 11 | [sha2](https://crates.io/crates/sha2) | SHA-2 hashes | 459 | 46% | 27 |
| 12 | [chrono](https://crates.io/crates/chrono) | dates and times | 441 | 45% | 171 |
| 13 | [tracing](https://crates.io/crates/tracing) | structured logging | 439 | 44% | 78 |
| 14 | [log](https://crates.io/crates/log) | logging interface | 432 | 44% | 30 |
| 15 | [reqwest](https://crates.io/crates/reqwest) | HTTP client | 416 | 42% | 127 |

The download rank is the crate's place on [crates.io](https://crates.io/crates?sort=recent-downloads) by recent downloads.

**Tools for testing and building:** tempfile (58%), criterion (25%), proptest (16%), pretty_assertions (14%), insta (14%), rcgen (14%), cc (13%), serial_test (11%), assert_cmd (9%), rstest (9%). tempfile is a close call: 410 projects also list it as a normal dependency. In the table above it would be fifth.

Rust projects agree with each other more than the other groups do. Nine crates, including tempfile, appear in more than half of them, and rand just misses. In Python only pytest does, and numpy just misses with 49.8%.

Browse projects that use [Axum](/repos/?stack=axum), [Tauri](/repos/?stack=tauri) or [Bevy](/repos/?stack=bevy).

## Go

The 15 modules listed by the most projects, from 914 projects. We left out indirect requirements, which Go adds to the same file for packages that other packages need.

| Rank | Package | What it does | Projects | Share |
| ---: | --- | --- | ---: | ---: |
| 1 | [github.com/stretchr/testify](https://pkg.go.dev/github.com/stretchr/testify) | test assertions and mocks | 524 | 57% |
| 2 | [github.com/google/uuid](https://pkg.go.dev/github.com/google/uuid) | unique IDs | 351 | 38% |
| 3 | [github.com/spf13/cobra](https://pkg.go.dev/github.com/spf13/cobra) | command-line apps | 316 | 35% |
| 4 | [google.golang.org/protobuf](https://pkg.go.dev/google.golang.org/protobuf) | Protocol Buffers | 296 | 32% |
| 5 | [gopkg.in/yaml](https://pkg.go.dev/gopkg.in/yaml.v3) | YAML files, unmaintained | 287 | 31% |
| 6 | [google.golang.org/grpc](https://pkg.go.dev/google.golang.org/grpc) | gRPC | 259 | 28% |
| 7 | [github.com/prometheus/client_golang](https://pkg.go.dev/github.com/prometheus/client_golang) | Prometheus metrics | 257 | 28% |
| 8 | [github.com/spf13/pflag](https://pkg.go.dev/github.com/spf13/pflag) | command-line flags | 216 | 24% |
| 9 | [github.com/google/go-cmp](https://pkg.go.dev/github.com/google/go-cmp) | compares values in tests | 212 | 23% |
| 10 | [go.opentelemetry.io/otel](https://pkg.go.dev/go.opentelemetry.io/otel) | tracing and metrics | 175 | 19% |
| 11 | [github.com/gorilla/websocket](https://pkg.go.dev/github.com/gorilla/websocket) | WebSockets | 170 | 19% |
| 12 | [github.com/pkg/errors](https://pkg.go.dev/github.com/pkg/errors) | error wrapping | 170 | 19% |
| 13 | [github.com/sirupsen/logrus](https://pkg.go.dev/github.com/sirupsen/logrus) | logging | 162 | 18% |
| 14 | [github.com/aws/aws-sdk-go-v2](https://pkg.go.dev/github.com/aws/aws-sdk-go-v2) | AWS API client | 158 | 17% |
| 15 | [k8s.io/apimachinery](https://pkg.go.dev/k8s.io/apimachinery) | Kubernetes API types | 156 | 17% |

Go's own extension modules would take four of the top five places, so we left them out: `golang.org/x/net` (44%), `sys` (42%), `sync` (40%), `crypto` (39%) and `text` (33%). The table also shows OpenTelemetry once instead of listing each of its modules. Go files don't say which packages are only for tests, so testify and go-cmp are mixed in.

Browse projects that use [Cobra](/repos/?stack=cobra), [Gin](/repos/?stack=gin) or [gRPC](/repos/?stack=grpc-go).

## Which alternative do popular projects pick?

The numbers are projects that list each package. One project can list several, for example while it moves from one to another.

| What for | Packages, by number of projects |
| --- | --- |
| Python HTTP clients | requests 383, httpx 212, aiohttp 145 |
| Python web frameworks | fastapi 212, flask 89, django 27 |
| Python linters and formatters | ruff 320, black 120, flake8 75, pylint 55 |
| Python type checkers | mypy 204, ty 56, pyright 38 |
| Python AI clients | openai 217, anthropic 104, google-genai 78, litellm 70 |
| JavaScript test runners | vitest 383, jest 175, mocha 127 |
| JavaScript linters | eslint 516, oxlint 151, Biome 71 |
| JavaScript bundlers | vite 364, esbuild 254, rollup 183, webpack 166 |
| UI frameworks | react 459, vue 112, svelte 41, Angular 32 |
| JavaScript web servers | express 191, hono 60, fastify 24, NestJS 20 |
| Rust web servers | axum 232, actix-web 26, warp 19, rocket 12 |
| Rust dates and times | chrono 441, time 204, jiff 128 |
| Rust TLS | rustls 274, openssl 72, native-tls 50 |
| Go loggers | logrus 162, zap 119, zerolog 65 |
| Go command-line apps | cobra 316, urfave/cli 89 |
| Go routers | mux 95, gin 87, chi 57 |
| Go SQLite drivers | modernc.org/sqlite 103, mattn/go-sqlite3 81 |

A few of these overlap a lot:

- **requests and httpx:** 119 Python projects list both, more than half of those with httpx.
- **anyhow and thiserror:** 364 Rust projects list both. They do different jobs: anyhow is for handling errors in an app, thiserror for defining your own error types.
- **vitest and jest:** only 45 projects list both, so most have picked one.

These counts show what popular projects have, not what is best or what is growing. An older tool can lead because few people bother to replace it.

## Many of the most-downloaded packages are rarely listed directly

Of the 20 most-downloaded packages on PyPI, 9 are listed by fewer than one in ten of the projects. They arrive with something else. idna, for example, is fourth by downloads, but 5% of projects list it. requests depends on it, so anyone who installs requests gets it too.

It works the other way as well. torch is 420th by downloads, but 30% of popular Python projects list it. clap is 119th on crates.io, and 62% of popular Rust projects list it.

So if you are choosing a library, don't lean on downloads alone. They can tell you that a package is deep inside other packages, not that people like working with it.

## Popular packages that are archived

We looked up the GitHub repositories of the most-used packages in each group: the top 200 for JavaScript and the top 150 for the others. Twelve have been archived, which means the owner made the repository read-only. None of the Python ones we could check were.

| Package | Language | Projects | Archived | What its README says |
| --- | --- | ---: | --- | --- |
| [gopkg.in/yaml](https://github.com/go-yaml/yaml) | Go | 287 | Apr 2025 | Unmaintained. The YAML organization keeps [a fork](https://github.com/yaml/go-yaml), `go.yaml.in/yaml` |
| [cross-env](https://github.com/kentcdodds/cross-env) | JavaScript | 193 | Nov 2025 | Finished, no new features needed |
| [lazy_static](https://github.com/rust-lang-nursery/lazy-static.rs) | Rust | 163 | Oct 2026 | Replaced by [`LazyLock`](https://doc.rust-lang.org/std/sync/struct.LazyLock.html) in Rust 1.80 and later |
| [serde_yaml](https://github.com/dtolnay/serde-yaml) | Rust | 132 | Mar 2024 | No longer maintained |
| [bincode](https://github.com/bincode-org/bincode) | Rust | 119 | Aug 2025 | Moved to SourceHut. The last [crates.io release](https://crates.io/crates/bincode) says it is unmaintained |
| [paste](https://github.com/dtolnay/paste) | Rust | 93 | Oct 2024 | No longer maintained |
| [css-loader](https://github.com/webpack/css-loader) | JavaScript | 85 | Aug 2026 | Deprecated. webpack now [handles CSS itself](https://webpack.js.org/guides/native-css/) |
| [style-loader](https://github.com/webpack/style-loader) | JavaScript | 63 | Aug 2026 | Deprecated, for the same reason |
| [json-iterator/go](https://github.com/json-iterator/go) | Go | 60 | Dec 2025 | Nothing about being archived |
| [prop-types](https://github.com/meta/prop-types) | JavaScript | 59 | Sep 2024 | Nothing about being archived |
| [go-homedir](https://github.com/mitchellh/go-homedir) | Go | 55 | Jul 2024 | Nothing about being archived |
| [mapstructure](https://github.com/mitchellh/mapstructure) | Go | 52 | Jul 2024 | Nothing about being archived. [go-viper/mapstructure](https://github.com/go-viper/mapstructure) is an active fork |

Archived doesn't always mean broken. cross-env's author calls it done. But an archived project usually won't get a fix if someone finds a security problem, so check before you add one to something new.

## How we counted

- **Which projects:** GitHub search results sorted by stars, January 1, 2027, around 22:50 UTC, without forks or archived repositories. The lowest star counts were 10,479 for Python, 14,107 for JavaScript and TypeScript, 3,018 for Rust and 4,779 for Go. GitHub decides the main language.
- **Which files:** `pyproject.toml`, `setup.py`, `setup.cfg`, `Pipfile` and requirements files for Python, and `package.json`, `Cargo.toml` and `go.mod` for the others, in any folder, up to 300 files per project.
- **What we skipped:** lock files, and folders for examples, tests, templates, docs, benchmarks and copied-in code. We also left out requirements files that look like a full copy of an environment, and a project's own packages.
- **Testing tools may be undercounted,** because we skipped test folders.
- **Running or building:** a package is in the tables if at least as many projects list it for running as for development. Optional extras count as running unless their name suggests testing, docs or similar.
- **What we could miss:** dependencies that a `setup.py` works out while it runs, as in Hugging Face's diffusers, packages used without being listed, and some files in very large repositories. 136 Python projects had nothing we could count. Many of those are courses, lists or collections of scripts.
- **AI packages:** the shares use our own short lists, so the real figures may be higher.
- **Archived:** read from GitHub on January 1. Some packages, including about a third of the Go ones, don't point to a GitHub repository, so we couldn't check them.

Popular projects aren't typical ones. They are bigger, and right now many are about AI. These numbers say nothing about private code.

To judge a specific project before you depend on it, use our [shortlisting checklist](/blog/how-to-shortlist-github-repositories/) and [see what it can run on install](/blog/how-to-check-if-a-github-repo-is-safe/). For more data like this, see [the most-starred new repositories of 2026](/blog/top-new-github-repositories-2026/) and our [audit of awesome lists](/blog/awesome-lists-audit/).

To cite this: Browse Awesome, *The most-used Python, JavaScript, Rust and Go packages in popular GitHub projects*, January 1, 2027, `https://browseawesome.com/blog/most-used-packages-github-projects/`.
