---
title: "Best open-source Postman alternatives (2026): what survives the import"
seo_title: Best Open-Source Postman Alternatives (2026), Tested
description: >-
  Bruno, Insomnia, Hoppscotch, Yaak, Hurl and Posting compared by moving the same Postman
  collection to each: which scripts and tests survive the import, where tokens and passwords
  end up, whether a failing test fails your CI job, and what each license and account rule says.
meta_description: We moved one Postman collection to Bruno, Insomnia, Hoppscotch, Yaak, Hurl and Posting. See which scripts survive, where secrets land and what fails CI.
edition: December 2026
published_at: 2026-12-26T15:30:00+03:00
updated_at: 2026-12-26T15:30:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Best of
  - API tools
tags:
  - API client
  - Postman
  - API testing
  - Developer tools
keywords:
  - open source postman alternative
  - postman alternatives
  - best open source api client
  - bruno vs postman
  - bruno vs insomnia
  - hoppscotch vs bruno
  - self hosted postman alternative
  - postman alternative offline
featured_repositories:
  - usebruno/bruno
  - Kong/insomnia
  - hoppscotch/hoppscotch
  - mountain-loop/yaak
  - Orange-OpenSource/hurl
  - darrenburns/posting
faq:
  - question: What is the best open-source alternative to Postman?
    answer: >-
      Bruno, if you want collections stored as plain files in your Git repository. It is MIT
      licensed, needs no cloud account, and its importer translated every script in our test
      collection. Choose Hoppscotch if you need a browser app you can host yourself, Insomnia if
      you rely on many Postman scripts and accept an account, and Hurl if you only need API tests
      in CI.
  - question: Do Postman scripts and tests work after importing?
    answer: >-
      It depends on the tool. In our December 2026 test, Bruno and Insomnia translated them to
      their own script API. Hoppscotch imports them only if you tick an experimental "Import
      scripts" box that is off by default. Yaak and Posting don't import scripts at all. Hurl has
      no Postman importer.
  - question: Can these tools import a Postman v12 collection?
    answer: >-
      Yes, if you export it from the Postman app, which writes the older v2.1 JSON format. The v3
      YAML files that Postman v12 keeps in Git-connected folders are different. In our December 2026
      test, the Bruno, Yaak and Posting command-line importers all rejected them.
  - question: Which Postman alternative can I self-host?
    answer: >-
      Of the six tools we tested, Hoppscotch is the one with a web app you can host yourself. Its
      Community Edition runs from Docker images and needs a PostgreSQL database. Restfox, which we
      haven't tested, also has a Docker image. Bruno, Yaak, Hurl and Posting have no server to host, because they keep your requests in
      local files or a local database and you share them through Git.
  - question: Can I use these tools without creating an account?
    answer: >-
      Bruno, Yaak, Hurl and Posting don't need one. Hoppscotch's web app let us import collections
      without signing in. Insomnia offers a local Scratch Pad without an account, but its README
      says most of its features require one.
  - question: Is Postman still free for teams?
    answer: >-
      Not on the plans introduced in March 2026. Postman's documentation says the Free plan is
      limited to one user and can't create a team. Its pricing page lists the Team plan at $19 per
      user per month, billed annually, as of December 26, 2026.
  - question: Is Requestly open source?
    answer: >-
      Not its API client. Requestly's README says the API client application is closed-source and
      proprietary. Its separate HTTP Interceptor browser extension is still open source, in the
      requestly/interceptor repository.
---

**Short answer:** start with [Bruno](#bruno-collections-as-files-in-your-git-repository). It stores API collections as files in Git, needs no account, and its importer translated every script in our test. The other five suit narrower jobs, listed under quick picks below. If all you need is to run exported collections in CI, you may not have to move at all: Postman's own runner, [Newman](#before-you-move-check-newman-and-postmans-git-support), is open source.

Most lists of Postman alternatives compare features. The harder question is what happens to the collection you already have. So we moved the same one to each tool and ran the result against a local server that rejected any request that arrived wrong. Three things stood out: three tools can leave your tests behind and one of them doesn't say so, one wrote a login token into a file that Git tracks, and the command-line importers we tried can't read the YAML files that Postman v12 keeps in Git.

We ran the command-line tests and read each repository through the GitHub API on December 26, 2026. We checked Hoppscotch's web import on December 22.

## What changed in this edition

- **First edition (December 2026).** We refresh this page monthly at this URL. From the next update, this section lists new entries, tools that dropped out and changed test results.
- **Requestly's API client is not open source.** It still appears in many "open-source Postman alternative" lists. See [tools we left out](#tools-we-left-out-and-why).

**Quick picks by job**

- **Share collections through Git:** [Bruno](#bruno-collections-as-files-in-your-git-repository)
- **Keep a lot of Postman scripts working:** [Insomnia](#insomnia-the-smoothest-import-with-an-account)
- **Self-host for a team, or work in a browser:** [Hoppscotch](#hoppscotch-a-web-app-you-can-host-yourself)
- **Explore APIs on the desktop, no scripting (paid at work):** [Yaak](#yaak-a-fast-desktop-client-without-scripts)
- **Test an API in CI:** [Hurl](#hurl-api-tests-as-plain-text-for-ci)
- **Stay in the terminal:** [Posting](#posting-a-client-for-the-terminal)

## What survives the import

Our collection has four requests, one pre-request script and four test scripts. The first request logs in and saves a token. The others need that token, and one also needs an HMAC signature that the pre-request script computes with `crypto-js`. It uses a folder, bearer auth inherited from the collection, a query parameter, a `{{$guid}}` variable and an environment with a password marked secret.

| Tool tested | Scripts kept | First run | After changes | Exit code on failure |
| --- | --- | --- | --- | --- |
| Newman 6.2.3 | All 5 | 4 of 4 | None needed | 1 |
| Bruno CLI 4.4.0 | All 5 | 0 of 4 | 4 of 4 | 1 |
| Insomnia 13.5.0 | All 5 | 4 of 4 | None needed | 1 |
| Hoppscotch 0.31.4 | All 5, if ticked | 3 of 4 | 4 of 4 | 1 |
| Yaak CLI 2026.9.1 | None | 1 of 4 | 4 of 4 | No tests |
| Hurl 8.1.0 | No importer | Not run | 4 of 4 | 4 |
| Posting 3 beta 1 | None | Not run | Not run | Not tested |

"First run" is the number of requests the server accepted straight after the import. An exit code other than 0 is what makes a CI job fail. What we changed:

- **Bruno:** passed the password on the command line and set the run order. No request files were edited.
- **Hoppscotch** (the version is its CLI's): ticked "Import scripts" in the import dialog, then changed one line in one script.
- **Yaak:** replaced two scripts with template functions. The tests have no replacement.
- **Hurl:** rewrote the requests and tests by hand.

This is one small collection that we wrote in Postman's v2.1 format, not a benchmark. OAuth flows, file uploads, `pm.sendRequest` and collection-level scripts are not covered. Use it to decide what to check first in your own import.

## Postman v12's YAML files don't import yet

Postman now has two collection formats. An export from the app is a single v2.1 JSON file. Collections in a folder connected through Postman's Native Git are v3: a folder with one YAML file per request. We converted our collection to v3 with Postman's own CLI (1.104.0) and gave the result to each command-line importer.

| Tool | v3 YAML folder or file |
| --- | --- |
| Postman CLI 1.104.0 | Runs it, 4 of 4 passed |
| Newman 6.2.3 | Rejected |
| Bruno CLI 4.4.0 | Rejected |
| Yaak CLI 2026.9.1 | Rejected, "No importers found" |
| Posting 3.0.0-beta.1 | Rejected |

We didn't run v3 files through Insomnia or Hoppscotch. Insomnia 13.5.0's importer code lists only the v2.0 and v2.1 formats, and Hoppscotch's import dialog says its script import supports v2.0 and v2.1.

Bruno should be first to change. Code that reads v3 was merged into [its repository](https://github.com/usebruno/bruno/pull/9903) on November 26, two days after version 4.4.0 came out, so it isn't in a release yet.

**What to do today:** don't point an importer at the `postman/` folder in your repository. Use **Export collection** in the Postman app, which [writes v2.1](https://learning.postman.com/docs/getting-started/importing-and-exporting/exporting-data).

## Comparison table

| Tool | License | Requests live in | Account needed? |
| --- | --- | --- | --- |
| Bruno | MIT | YAML files | No |
| Insomnia | Apache-2.0 | Local, Git or cloud | For most features |
| Hoppscotch | MIT | Browser or your server | No for local use |
| Yaak | MIT, paid builds for work | Local database | No |
| Hurl | Apache-2.0 | `.hurl` text files | No |
| Posting | Apache-2.0 | YAML files | No |

| Tool | Runs as | Protocols its docs list |
| --- | --- | --- |
| Bruno | Desktop app, CLI | HTTP, GraphQL, gRPC, WebSocket |
| Insomnia | Desktop app, CLI | HTTP, GraphQL, gRPC, WebSocket, Server-Sent Events |
| Hoppscotch | Web and desktop app, CLI | HTTP, GraphQL, WebSocket, Server-Sent Events, Socket.IO, MQTT |
| Yaak | Desktop app, CLI | HTTP, GraphQL, gRPC, WebSocket, Server-Sent Events |
| Hurl | CLI | HTTP, including GraphQL and SOAP requests |
| Posting | Terminal app | HTTP, GraphQL, gRPC (version 3) |

| Tool | Last commit | Commits in 30 days |
| --- | --- | --- |
| Bruno | Dec 24, 2026 | 175 |
| Insomnia | Dec 25, 2026 | 73 |
| Hoppscotch | Nov 27, 2026 | 2 |
| Yaak | Dec 20, 2026 | 30 |
| Hurl | Dec 26, 2026 | 54 |
| Posting | Dec 9, 2026 | 11 |

Commit counts cover November 26 to December 26, 2026 on each default branch. Hoppscotch does new work on a separate `next` branch, last changed on December 14, so its count looks lower than its activity. None of the six repositories is archived.

## Bruno: collections as files in your Git repository

**Install:** `brew install bruno`, `winget install Bruno.Bruno` or `snap install bruno`; for the CLI, `npm install -g @usebruno/cli` · **Repo:** [usebruno/bruno](https://github.com/usebruno/bruno)

Bruno saves each request as a small YAML file, so a changed header shows up as a one-line diff in a pull request. Its README calls it "offline-only" and says there are no plans to add cloud sync. Since version 4.4.0 (November 24, 2026) the CLI imports Postman exports directly:

```bash
bru import postman -s api.postman_collection.json -o ./collections \
  -e local.postman_environment.json
cd "collections/Fixture API"
bru run Login.yml Account --env local --env-var password="$API_PASSWORD"
```

The importer turned `pm.*` calls into Bruno's `bru`, `req` and `res` equivalents, and our `crypto-js` script ran in the default safe sandbox even though the importer said it would need developer mode.

**Worth knowing:** we hit three surprises.

- **Run order.** Postman's runner went top to bottom, so login came first. Even with the password set, a plain `bru run` ran the folder before the request beside it, and three of four requests failed with a 401. Name the files and folders in order, as above.
- **Passwords are left out, on purpose.** A variable marked secret in Postman arrives as a name without a value. That is right for Git, but you have to pass it with `--env-var`.
- **Tokens are not.** Our login test saved its token with `pm.environment.set`. After one run, `git diff` showed the token in plain text in `environments/local.yml`. Marking `token` as `secret: true` in that file fixed it: the next run passed and wrote no value.

Check for that last one before your first commit. If a real token is already in Git, adding a `.gitignore` rule won't remove it; Built with Django's [version control guide](https://builtwithdjango.com/blog/django-version-control) covers how to untrack the file and why you should revoke the credential first.

Bruno also sells paid plans. Importing a whole Postman data dump at once is an Ultimate feature, but you can loop over exported collections with the free CLI.

## Insomnia: the smoothest import, with an account

**Install:** download from [insomnia.rest](https://insomnia.rest); the Inso CLI is on the [releases page](https://github.com/Kong/insomnia/releases) · **Repo:** [Kong/insomnia](https://github.com/Kong/insomnia)

Insomnia was the only tool where all four requests and all four tests passed without an edit. Its script API mirrors Postman's, so the importer mostly renames `pm` to `insomnia`, and Inso ran the requests in the original order. It covers REST, GraphQL, WebSockets, Server-Sent Events and gRPC.

**Worth knowing:** the trade-off is the account. The README says you can use the local Scratch Pad without one, "but to access most capabilities of the product we require an account". An account doesn't force you into the cloud: Local Vault keeps projects on your machine. The pricing page lists Git Sync on the free plan as "Free for 3".

The importer copied our secret password into the environment as an ordinary value, so look through imported environments before you turn on Git or Cloud Sync.

We ran the importer from the 13.5.0 source code and wrapped its output in an export file for Inso, because our test machine has no display. We did not click through the desktop app.

## Hoppscotch: a web app you can host yourself

**Use it:** open [hoppscotch.io](https://hoppscotch.io), install the desktop app, or run the `hoppscotch/hoppscotch` Docker image; for the CLI, `npm i -g @hoppscotch/cli` · **Repo:** [hoppscotch/hoppscotch](https://github.com/hoppscotch/hoppscotch)

Hoppscotch is the one to pick when "alternative" means a shared web app on your own server. The Community Edition needs Docker and a PostgreSQL database, and adds teams, shared collections and an admin dashboard. We could import collections on hoppscotch.io without signing in.

**Worth knowing:** the Postman import dialog has an "Import scripts (Experimental)" checkbox, and it starts unticked. Leave it that way and you get your requests with zero scripts and zero tests. The summary does say "0 Pre-request scripts Imported", so read it.

With the box ticked, all five scripts came across word for word and run through a `pm` compatibility layer. One failed: the sandbox has no `require`. Changing that line to an import fixed it.

```javascript
// Postman
const cjs = require('crypto-js');
// Hoppscotch CLI 0.31.4
import cjs from "https://esm.sh/crypto-js@4.2.0";
```

That version downloads the library from a public CDN when the script runs, which may not suit a locked-down CI job. The project still labels its CLI as alpha. In the browser, requests to APIs that don't allow cross-origin calls need Hoppscotch's extension or proxy.

## Yaak: a fast desktop client without scripts

**Install:** download from [yaak.app](https://yaak.app/download); for the CLI, `npm install -g @yaakapp/cli` · **Repo:** [mountain-loop/yaak](https://github.com/mountain-loop/yaak)

Yaak is a desktop client for REST, GraphQL, gRPC, WebSocket and Server-Sent Events, built with Tauri and Rust. It needs no account and works from a local database, which it can also sync to a folder of YAML files for Git. It has no request scripts at all. Instead, a value can call a function: we replaced the login script with `response.body.path`, which reads the token from the login response, and the signature script with `hmac.sha256`. All four requests then passed.

For the usual "log in, then reuse the token" script, that is less to maintain than JavaScript. For assertions there is no replacement.

**Worth knowing:**

- **Your tests disappear quietly.** The CLI reported "Imported 1 workspace, 1 environment, 1 folder, 4 HTTP requests" and nothing about five dropped scripts. Yaak's [migration guide](https://yaak.app/docs/migration/postman) does say they aren't imported.
- **Don't use its CLI as a test gate.** `yaak send` exited with code 0 after the server answered 500.
- **The license has two parts.** The source is MIT and you may build and use it for anything. The ready-made downloads are free for personal use only and need a paid license for work after a 30-day trial: $79 a year for one person, or $149 per user a year for a business, on December 26, 2026.
- **Private environments stay out of synced folders by default.** If you share one, turn on encryption first.

## Hurl: API tests as plain text for CI

**Install:** `brew install hurl`, `cargo install --locked hurl`, or a package from the [releases page](https://github.com/Orange-OpenSource/hurl/releases) · **Repo:** [Orange-OpenSource/hurl](https://github.com/Orange-OpenSource/hurl)

Hurl has no window to click in. It is a single command that runs requests from a text file and checks the answers, which makes it a replacement for Postman's tests rather than for its app. Our login and first check look like this:

```hurl
POST {{baseUrl}}/login
{"user": "ada", "password": "{{password}}"}
HTTP 200
[Captures]
token: jsonpath "$.token" redact

GET {{baseUrl}}/me
Authorization: Bearer {{token}}
HTTP 200
[Asserts]
jsonpath "$.user" == "ada"
```

Run it with `hurl --test --variable baseUrl=http://localhost:8000 --secret password="$API_PASSWORD" api.hurl`. Values passed with `--secret`, and captures marked `redact`, are hidden in its logs. When a check fails, Hurl points at the line in the file and exits with code 4.

Check the body as well as the status. In Built with Rust's [Hurl walkthrough](https://builtwithrust.com/guides/hurl-http-tests), a file that only expected `HTTP 200` still passed after the server started returning a wrong value.

**Worth knowing:** there is no Postman importer and no scripting. `hurlfmt --in curl` converts curl commands, so copying requests out of Postman as curl is the quickest start. We had to compute the HMAC signature in the shell with `openssl` and pass it in. If many of your requests need custom code, choose another tool.

## Posting: a client for the terminal

**Install:** `uv tool install --python 3.13 posting` for version 2, or `brew install darrenburns/homebrew/posting@beta` for the version 3 beta · **Repo:** [darrenburns/posting](https://github.com/darrenburns/posting)

Posting gives you a Postman-like screen inside a terminal, so it also works over SSH, and saves requests as YAML files. Its importer was the most honest one we tried. It printed a warning for each request whose scripts it skipped, and another for the `{{$guid}}` variable it doesn't support.

**Worth knowing:** version 3 is a rewrite in Go and still in beta, last tagged on October 15, 2026. It opens version 2 collections but [doesn't run their Python scripts](https://posting.sh/guide/scripting/), so stay on version 2 if you need those. Its command-line runner, `posting run`, refuses requests that have scripts instead of skipping them. We tested only the beta's importer.

## Before you move: check Newman and Postman's Git support

Postman's desktop app is proprietary, but [Newman](https://github.com/postmanlabs/newman), its older command-line runner, is Apache-2.0. If your team is happy with exported collections and only wants tests in CI without a Postman login, it may be enough:

```bash
npx newman run api.postman_collection.json -e local.postman_environment.json
```

It ran our v2.1 file exactly as written. Don't build anything new on it, though. Postman's [migration guide](https://learning.postman.com/docs/reference/newman-cli/migrate-to-postman-cli) says Newman supports only v2.1 and recommends the Postman CLI instead. Newman's default branch last changed on October 9, 2026.

The Postman CLI ran both formats for us without a login. It is free to install, but its npm package names no open-source license.

Two common reasons to leave are worth a second look:

- **Git.** Postman's [Native Git](https://learning.postman.com/docs/use/native-git/overview) now keeps collections as files next to your code, and the [pricing page](https://www.postman.com/pricing/) lists it on the Free plan. If plain files were your only reason to switch, try it first. The app stays proprietary and those files are in the v3 format above.
- **Price.** Since the plan change in March 2026, Postman's [documentation](https://learning.postman.com/docs/billing/about-plans) says the Free plan is limited to one user and can't create a team, though collection runs are now unlimited on every plan. If you work alone, that change may not affect you.

## How to move a collection without losing tests

1. **Export the collection from the Postman app**, which writes v2.1 JSON, and each environment separately. Treat those files as secrets: they can contain passwords.
2. **Get a baseline.** Run the export with Newman and note the number of requests and assertions.
3. **Import into the new tool and compare the counts.** Fewer assertions means dropped scripts, whatever the import message says.
4. **Break one test on purpose** and check that the command exits with a non-zero code. Otherwise your CI job will pass whatever the API does.
5. **Commit the import, run it once, then read `git diff`.** Anything that changed was written by the tool. Look for tokens.

If you are still choosing between two of these, our [repository shortlisting guide](/blog/how-to-shortlist-github-repositories/) has a checklist for comparing their maintenance and licenses.

## Tools we left out, and why

- **[Requestly](https://github.com/requestly/requestly):** its README says "The Requestly API Client application is closed-source". The GitHub repository is now a place for bug reports. The separate HTTP Interceptor is still open source.
- **[Thunder Client](https://github.com/thunderclient/thunder-client-support):** a VS Code and JetBrains extension under a proprietary license agreement. Its public repository is for support.
- **[Insomnium](https://github.com/ArchGPT/insomnium):** a fork of Insomnia often recommended for avoiding the account. The repository at that address was created on November 3, 2026 and holds a single commit with one zip file, so you can't review its history. We would not install it.
- **[Firecamp](https://github.com/firecamp-dev/firecamp):** AGPL-3.0, but its latest release is a beta from March 2024 and its last commit was in March 2026.

Two more open-source clients look promising, but we haven't tested them: [Voiden](https://github.com/VoidenHQ/voiden) (Apache-2.0), which keeps requests and docs together in plain-text files, and [Restfox](https://github.com/flawiddsouza/Restfox) (MIT), an offline-first web and desktop client.

## How we chose and tested

We started from API clients in lists that Browse Awesome indexes, mainly [Awesome REST](/lists/awesome-rest/), [Awesome Selfhosted](/lists/awesome-selfhosted/) and [Awesome OSS Alternatives](/lists/awesome-oss-alternatives/), added Yaak, Hurl and Posting, and removed anything whose source or license didn't hold up. Then we ran the collection on Linux with the versions in the table. The server checked the login body, bearer token, signature, query string and UUID, so a pass means the request arrived correctly.

We checked Hoppscotch's import in its live web app, and Bruno's, Yaak's and Posting's through their command-line importers. Three inputs were prepared on December 22 and run again on December 26: the collection Hoppscotch's web app had stored, which we rebuilt as a file for its CLI; Insomnia's importer output; and the Yaak workspace with our two template functions added. The v3 files came from `postman collection migrate`, not from a folder that the Postman app had synced. We didn't measure speed or memory, and we didn't try the paid plans.

To keep looking, [browse API clients in Awesome REST](/lists/awesome-rest/) or open [Bruno](/repos/usebruno/bruno/), [Insomnia](/repos/Kong/insomnia/), [Hoppscotch](/repos/hoppscotch/hoppscotch/), [Yaak](/repos/mountain-loop/yaak/) or [Hurl](/repos/Orange-OpenSource/hurl/) on Browse Awesome to see which curated lists include them.
