---
title: "Are awesome lists up to date? We checked 51,377 linked repositories"
seo_title: Awesome Lists Audit 2026 - Dead, Archived, Quiet Repos
description: >-
  Browse Awesome checked every GitHub repository linked from the READMEs of 218 awesome lists on
  December 21, 2026. Of 51,377 repositories, 1.4% no longer load, 4.6% are archived and 37.9% have
  had no commit on their default branch for more than a year. The share varies from under 1% to
  over 80% depending on the list.
meta_description: We checked 51,377 GitHub repositories linked from 218 awesome lists. 6% are gone or archived and 38% have had no commit in a year. See the figures for 117 lists.
published_at: 2026-12-22T01:45:00+03:00
updated_at: 2026-12-22T01:45:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Repository evaluation
tags:
  - Awesome lists
  - Open source
  - Repository activity
keywords:
  - awesome lists
  - are awesome lists up to date
  - archived github repositories
  - abandoned github projects
  - awesome list dead links
faq:
  - question: How many repositories on awesome lists are archived?
    answer: >-
      4.6%. On December 21, 2026, Browse Awesome checked 51,377 GitHub repositories linked from 218
      awesome lists and found 2,352 archived. Another 702 (1.4%) no longer loaded.
  - question: Is a GitHub project abandoned if it has no recent commits?
    answer: >-
      Not necessarily. Small, finished libraries can go years without needing a change. Check whether
      recent issues get answers and whether the project works with your current runtime before you
      rule it out. An archived repository is a clearer sign, because the owner has made it read-only.
  - question: Which awesome lists are the most up to date?
    answer: >-
      Among lists with at least 100 GitHub links, Awesome Opensource Ai, Awesome Bend, Awesome
      Selfhosted, Awesome Harness Engineering and Awesome Codex Plugins had the smallest share of
      gone, archived or quiet repositories on December 21, 2026. Awesome Selfhosted has 1,136 links
      and only 1.8% fell into one of those groups.
---

Awesome lists are often the first place developers look for a library or tool, but a README doesn't tell you which of its links still lead to a living project. So on December 21, 2026, we checked every GitHub repository linked from the READMEs of the 218 active lists Browse Awesome tracks.

**Browse Awesome's audit of 51,377 repositories linked from 218 awesome lists found that 1.4% no longer load, 4.6% are archived, and 37.9% have had no commit in more than a year (December 2026).**

| Status on December 21, 2026 | Repositories | Share |
| --- | ---: | ---: |
| Last commit within 90 days | 22,014 | 42.9% |
| Last commit 91 to 365 days ago | 6,861 | 13.4% |
| Quiet: not archived, last commit over a year ago | 19,445 | 37.9% |
| Archived by its owner | 2,352 | 4.6% |
| Gone: GitHub returns "not found" | 702 | 1.4% |

Three more repositories were empty. Within the quiet group, 7,592 repositories (14.8% of everything we checked) have had no commit for more than five years.

Gone and archived links are the clear problems: about 6% of the total. Quiet is a prompt to look closer, not a verdict. Some of those projects are simply finished.

## Dead and archived links are common, but few in number

Of the 175 lists that link to at least 20 repositories, 159 had at least one link that was gone or archived. For most lists that is a small cleanup: the median share was around 5% among lists with 100 links or more.

The main [Awesome list](https://github.com/sindresorhus/awesome/blob/main/pull_request_template.md) asks for more than that. Its submission checklist says a list should not contain items that are "unmaintained, has archived repo, deprecated, or missing docs". That check happens when a list is submitted. Repositories get archived afterwards.

Renames are the hidden case. About 3,600 of the links we checked now lead to a different owner or name. They still work today, but [GitHub's docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/renaming-a-repository) warn that the redirect stops if the old name is reused.

## Lists get what their rules check for

The share of gone, archived or quiet links ranges from 0.6% to 84.5% among lists with at least 100 links. Topic age probably explains part of it: projects on lists about AI coding agents have had little time to go quiet. Maintenance rules seem to matter too. Compare four large lists:

| List | Links | Gone or archived | Quiet over a year | What its rules say |
| --- | ---: | ---: | ---: | --- |
| [Awesome Selfhosted](/lists/awesome-selfhosted/) | 1,136 | 0.2% | 1.7% | Software with [no development for 6–12 months may be removed](https://github.com/awesome-selfhosted/awesome-selfhosted-data/blob/master/CONTRIBUTING.md); automated jobs report dead links and unmaintained projects |
| [Awesome Python](/lists/awesome-python/) | 548 | 0.2% | 4.2% | Requires [commits within the last 12 months](https://github.com/vinta/awesome-python/blob/master/CONTRIBUTING.md) |
| [Awesome Go](/lists/awesome-go/) | 3,006 | 2.1% | 42.6% | Asks for recent commits, [or for finished projects that still answer issues](https://github.com/avelino/awesome-go/blob/main/CONTRIBUTING.md) |
| [Awesome iOS](/lists/awesome-ios/) | 1,648 | 2.7% | 78.5% | Removes archived and missing repositories; [inactivity alone is a "soft signal"](https://github.com/vsouza/awesome-ios/blob/master/.github/CONTRIBUTING.md) |

None of these policies is wrong. Awesome Go and Awesome iOS allow quiet libraries on purpose, and both have a lower archived share than the 4.6% average. But you should read the two kinds of list differently. A project on Awesome Python has probably changed this year. A project on Awesome iOS probably hasn't, so check that it supports your Xcode and iOS versions.

A recently updated list isn't proof that its older entries were reviewed. Among lists with at least 20 links that had a push in the past 30 days, the median share of gone, archived or quiet links was still 35%, against 41% for lists last pushed 31 to 365 days earlier.

## More stars, fewer quiet projects

| Stars | Repositories | Archived | Quiet over a year | Commit in past 90 days |
| --- | ---: | ---: | ---: | ---: |
| Under 100 | 20,578 | 4.0% | 44.1% | 37.3% |
| 100–999 | 15,287 | 5.4% | 44.2% | 36.6% |
| 1,000–9,999 | 11,577 | 5.1% | 27.9% | 54.3% |
| 10,000 or more | 3,233 | 3.6% | 12.2% | 75.9% |

Stars barely separate projects below 1,000. Above 10,000, three in four had a commit in the past 90 days, yet about one in eight had been quiet for over a year and 3.6% were archived. A big star count is a record of past attention, which is why we suggest [reading star growth with its baseline](/blog/github-star-growth/).

## Shell, Dart and Swift links are the quietest

These are the main languages GitHub reports for at least 700 of the repositories we checked:

| Language | Repositories | Archived | Quiet over a year | Commit in past 90 days |
| --- | ---: | ---: | ---: | ---: |
| Shell | 2,611 | 5.6% | 59.2% | 20.5% |
| Dart | 880 | 4.8% | 53.8% | 29.4% |
| Swift | 3,371 | 2.8% | 50.5% | 37.9% |
| C++ | 3,208 | 5.8% | 49.1% | 35.6% |
| C | 1,915 | 4.5% | 45.2% | 38.4% |
| JavaScript | 3,996 | 6.7% | 43.3% | 37.0% |
| Lua | 1,721 | 2.1% | 40.8% | 29.3% |
| Ruby | 1,213 | 5.8% | 38.0% | 42.0% |
| Go | 4,638 | 3.5% | 35.1% | 48.4% |
| Java | 974 | 8.5% | 31.1% | 51.7% |
| Python | 8,289 | 5.0% | 30.2% | 49.5% |
| Rust | 3,658 | 2.7% | 20.8% | 64.1% |
| PHP | 741 | 2.8% | 20.8% | 67.1% |
| TypeScript | 4,297 | 3.6% | 17.0% | 64.8% |

This describes the repositories these lists link to, not each language as a whole. More than three quarters of the Shell repositories come from Awesome Zsh Plugins, and many Zsh plugins are small enough to need few changes. If you're choosing one, our [Zsh plugins guide](/best/zsh-plugins/) shows the last commit for each pick.

## How to check a project you found on a list

1. Open the list on Browse Awesome, set **Archive status** to "Active only", and set **Freshness** to "Updated in 1 year". Browse Awesome refreshes stored data on a schedule, so confirm the final candidates on GitHub.
2. For one repository, the GitHub CLI answers the first question quickly:

    ```bash
    gh repo view tj/commander.js --json nameWithOwner,isArchived,pushedAt
    ```

    `nameWithOwner` shows whether the project moved. `pushedAt` covers any branch, so it can look newer than the last commit on the main one.
3. If the project is quiet, read its three newest issues. Unanswered reports that it breaks on a current runtime matter more than the date of the last commit.
4. Work through the [repository shortlisting checklist](/blog/how-to-shortlist-github-repositories/) before you add it as a dependency.

If you maintain a list, start with the gone and archived links. They are few, and they are easy to decide on. GitHub's GraphQL API can check dozens of repositories in one request:

```graphql
{
  a: repository(owner: "tj", name: "commander.js") {
    nameWithOwner
    isArchived
    defaultBranchRef { target { ... on Commit { committedDate } } }
  }
}
```

Repeat the block with a new alias for each link. A `NOT_FOUND` error means the repository was deleted, made private or never existed under that name.

## Results for 117 awesome lists

These are the lists with at least 100 GitHub repository links in their README, sorted by the combined share of gone, archived and quiet repositories. A high number can mean a mature topic with finished projects, so read it next to the archived column. Totals can differ by 0.1 because of rounding.

| List | Links | Gone | Archived | Quiet over a year | Combined |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Awesome Ocr](/lists/awesome-ocr/) | 258 | 3.1% | 5.8% | 75.6% | 84.5% |
| [Awesome Ios](/lists/awesome-ios/) | 1,648 | 0.4% | 2.4% | 78.5% | 81.2% |
| [Awesome Obsidian](/lists/awesome-obsidian/) | 124 | 3.2% | 8.1% | 62.9% | 74.2% |
| [Awesome Flipperzero](/lists/awesome-flipperzero/) | 100 | 3.0% | 1.0% | 70.0% | 74.0% |
| [Awesome Gbdev](/lists/awesome-gbdev/) | 200 | 0.0% | 6.5% | 67.5% | 74.0% |
| [Awesome Swift](/lists/awesome-swift/) | 1,088 | 0.1% | 6.2% | 67.3% | 73.6% |
| [Awesome Wpo](/lists/awesome-wpo/) | 133 | 0.0% | 11.3% | 60.9% | 72.2% |
| [Awesome Remote Sensing Change Detection](/lists/awesome-remote-sensing-change-detection/) | 142 | 1.4% | 0.0% | 70.4% | 71.8% |
| [Awesome Zsh Plugins](/lists/awesome-zsh-plugins/) | 2,790 | 0.0% | 5.6% | 65.6% | 71.2% |
| [Awesome Mpv](/lists/awesome-mpv/) | 393 | 0.0% | 5.3% | 64.6% | 70.0% |
| [Awesome Typography](/lists/awesome-typography/) | 295 | 0.3% | 10.2% | 54.6% | 65.1% |
| [Android Security Awesome](/lists/android-security-awesome/) | 142 | 2.1% | 14.8% | 47.9% | 64.8% |
| [Awesome Clojure](/lists/awesome-clojure/) | 275 | 1.1% | 7.3% | 56.4% | 64.7% |
| [Awesome Machine Learning](/lists/awesome-machine-learning/) | 901 | 1.4% | 9.5% | 53.6% | 64.6% |
| [Awesome Open Source Games](/lists/awesome-open-source-games/) | 427 | 0.2% | 7.5% | 56.4% | 64.2% |
| [Awesome Nlp](/lists/awesome-nlp/) | 297 | 0.0% | 5.4% | 58.2% | 63.6% |
| [Awesome Earthobservation Code](/lists/awesome-earthobservation-code/) | 386 | 1.6% | 8.0% | 53.9% | 63.5% |
| [Awesome Fonts](/lists/awesome-fonts/) | 115 | 1.7% | 12.2% | 49.6% | 63.5% |
| [Awesome Ai Agents](/lists/awesome-ai-agents/) | 116 | 0.9% | 9.5% | 51.7% | 62.1% |
| [Awesome Transit](/lists/awesome-transit/) | 274 | 1.5% | 12.4% | 47.1% | 60.9% |
| [Awesome Open Source Flutter Apps](/lists/awesome-open-source-flutter-apps/) | 833 | 0.7% | 5.2% | 54.4% | 60.3% |
| [Awesome Ocaml](/lists/awesome-ocaml/) | 227 | 0.9% | 5.3% | 52.9% | 59.0% |
| [Awesome Godot](/lists/awesome-godot/) | 309 | 1.0% | 6.1% | 50.8% | 57.9% |
| [Awesome Video](/lists/awesome-video/) | 1,072 | 0.7% | 8.5% | 48.6% | 57.7% |
| [Awesome Embedded Rust](/lists/awesome-embedded-rust/) | 224 | 1.8% | 6.2% | 49.6% | 57.6% |
| [Awesome Web Security](/lists/awesome-web-security/) | 131 | 0.8% | 6.1% | 49.6% | 56.5% |
| [Awesome Game Security](/lists/awesome-game-security/) | 4,447 | 5.9% | 4.2% | 46.2% | 56.2% |
| [Awesome Javascript](/lists/awesome-javascript/) | 732 | 0.1% | 11.3% | 44.4% | 55.9% |
| [Awesome Mqtt](/lists/awesome-mqtt/) | 267 | 0.7% | 7.9% | 47.2% | 55.8% |
| [Awesome Web Archiving](/lists/awesome-web-archiving/) | 108 | 0.0% | 7.4% | 48.1% | 55.6% |
| [Awesome React Components](/lists/awesome-react-components/) | 533 | 0.9% | 5.6% | 47.8% | 54.4% |
| [Awesome Typst](/lists/awesome-typst/) | 179 | 0.6% | 3.9% | 49.7% | 54.2% |
| [Awesome Security](/lists/awesome-security/) | 187 | 3.2% | 11.2% | 39.6% | 54.0% |
| [Awesome Bigdata](/lists/awesome-bigdata/) | 236 | 3.8% | 15.7% | 33.9% | 53.4% |
| [Awesome Emulators](/lists/awesome-emulators/) | 445 | 3.6% | 7.2% | 42.5% | 53.3% |
| [Open Source Ios Apps](/lists/open-source-ios-apps/) | 921 | 0.3% | 0.1% | 51.8% | 52.2% |
| [Awesome Wasm Langs](/lists/awesome-wasm-langs/) | 157 | 0.0% | 8.3% | 43.3% | 51.6% |
| [Awesome Gis](/lists/awesome-gis/) | 364 | 2.2% | 8.0% | 39.8% | 50.0% |
| [The Book Of Secret Knowledge](/lists/the-book-of-secret-knowledge/) | 348 | 2.6% | 8.6% | 38.8% | 50.0% |
| [Awesome Bioinformatics](/lists/awesome-bioinformatics/) | 131 | 0.0% | 4.6% | 44.3% | 48.9% |
| [Awesome Graphql](/lists/awesome-graphql/) | 312 | 0.0% | 9.9% | 38.5% | 48.4% |
| [Awesome Webrtc](/lists/awesome-webrtc/) | 207 | 1.0% | 2.4% | 44.9% | 48.3% |
| [Awesome Chatgpt Repositories](/lists/awesome-chatgpt-repositories/) | 2,786 | 3.7% | 7.5% | 36.9% | 48.0% |
| [Awesome Python Data Science](/lists/awesome-python-data-science/) | 357 | 0.8% | 7.0% | 39.5% | 47.3% |
| [Awesome Rest](/lists/awesome-rest/) | 108 | 0.0% | 11.1% | 36.1% | 47.2% |
| [Awesome Zig](/lists/awesome-zig/) | 612 | 2.3% | 6.2% | 37.6% | 46.1% |
| [Public Apis](/lists/public-apis/) | 159 | 2.5% | 6.9% | 36.5% | 45.9% |
| [Awesome Go](/lists/awesome-go/) | 3,006 | 0.0% | 2.1% | 42.6% | 44.7% |
| [Awesome Raspberry Pi](/lists/awesome-raspberry-pi/) | 141 | 1.4% | 5.0% | 38.3% | 44.7% |
| [Awesome Svelte](/lists/awesome-svelte/) | 147 | 1.4% | 4.1% | 38.1% | 43.5% |
| [Awesome Geospatial](/lists/awesome-geospatial/) | 957 | 0.1% | 4.5% | 38.5% | 43.1% |
| [Awesome Lit](/lists/awesome-lit/) | 100 | 4.0% | 11.0% | 27.0% | 42.0% |
| [Awesome Robotics Libraries](/lists/awesome-robotics-libraries/) | 206 | 0.5% | 3.4% | 37.9% | 41.7% |
| [Awesome Ruby](/lists/awesome-ruby/) | 871 | 0.1% | 3.0% | 38.3% | 41.4% |
| [Awesome Georust](/lists/awesome-georust/) | 150 | 0.7% | 6.7% | 33.3% | 40.7% |
| [Awesome Vue](/lists/awesome-vue/) | 592 | 1.0% | 2.2% | 37.5% | 40.7% |
| [Awesome Nodejs](/lists/awesome-nodejs/) | 527 | 0.2% | 4.2% | 35.5% | 39.8% |
| [Awesome Compilers](/lists/awesome-compilers/) | 156 | 1.9% | 6.4% | 30.8% | 39.1% |
| [Awesome Web Components](/lists/awesome-web-components/) | 155 | 0.6% | 5.2% | 32.3% | 38.1% |
| [Awesome Vim9](/lists/awesome-vim9/) | 121 | 0.0% | 1.7% | 36.4% | 38.0% |
| [Awesome Mongodb](/lists/awesome-mongodb/) | 139 | 0.0% | 12.2% | 25.2% | 37.4% |
| [Awesome Rails](/lists/awesome-rails/) | 262 | 0.8% | 11.8% | 24.4% | 37.0% |
| [Awesome Gleam](/lists/awesome-gleam/) | 212 | 0.9% | 3.3% | 32.5% | 36.8% |
| [Awesome Llm](/lists/awesome-llm/) | 150 | 1.3% | 6.0% | 28.7% | 36.0% |
| [Awesome Neovim](/lists/awesome-neovim/) | 1,499 | 0.0% | 1.8% | 34.2% | 36.0% |
| [Awesome Open Geoscience](/lists/awesome-open-geoscience/) | 110 | 0.0% | 3.6% | 31.8% | 35.5% |
| [Awesome Readme](/lists/awesome-readme/) | 130 | 0.0% | 2.3% | 33.1% | 35.4% |
| [Awesome Data Engineering](/lists/awesome-data-engineering/) | 168 | 4.2% | 13.7% | 16.1% | 33.9% |
| [Open Source Games](/lists/open-source-games/) | 158 | 0.6% | 7.0% | 24.1% | 31.6% |
| [Awesome Deep Research](/lists/awesome-deep-research/) | 115 | 1.7% | 1.7% | 27.8% | 31.3% |
| [Awesome Db Tools](/lists/awesome-db-tools/) | 217 | 0.5% | 6.0% | 24.4% | 30.9% |
| [Awesome Osint](/lists/awesome-osint/) | 159 | 0.6% | 2.5% | 27.7% | 30.8% |
| [Awesome Postgres](/lists/awesome-postgres/) | 185 | 0.0% | 4.9% | 24.9% | 29.7% |
| [Awesome Quant](/lists/awesome-quant/) | 638 | 2.2% | 1.6% | 25.5% | 29.3% |
| [Awesome Ops](/lists/awesome-ops/) | 653 | 0.2% | 2.6% | 26.3% | 29.1% |
| [Awesome Deepseek Integration](/lists/awesome-deepseek-integration/) | 105 | 1.9% | 1.0% | 24.8% | 27.6% |
| [Awesome Python Applications](/lists/awesome-python-applications/) | 400 | 0.0% | 8.0% | 18.2% | 26.2% |
| [Awesome Healthcare](/lists/awesome-healthcare/) | 170 | 0.0% | 5.3% | 20.0% | 25.3% |
| [Awesome Mysql](/lists/awesome-mysql/) | 111 | 0.0% | 6.3% | 18.9% | 25.2% |
| [Awesome Nix](/lists/awesome-nix/) | 158 | 0.0% | 4.4% | 20.3% | 24.7% |
| [Awesome Useful Projects](/lists/awesome-useful-projects/) | 519 | 1.5% | 4.8% | 17.0% | 23.3% |
| [Awesome Observability](/lists/awesome-observability/) | 224 | 0.0% | 6.7% | 15.6% | 22.3% |
| [Awesome Rust](/lists/awesome-rust/) | 1,940 | 0.2% | 0.8% | 21.3% | 22.3% |
| [Awesome Php](/lists/awesome-php/) | 391 | 0.0% | 0.0% | 21.7% | 21.7% |
| [Awesome Tuis](/lists/awesome-tuis/) | 701 | 0.6% | 0.4% | 20.0% | 21.0% |
| [Awesome Docker](/lists/awesome-docker/) | 271 | 0.7% | 0.7% | 19.2% | 20.7% |
| [Awesome LLM (formerly Awesome ChatGPT)](/lists/awesome-chatgpt/) | 1,117 | 0.4% | 5.0% | 14.5% | 20.0% |
| [Awesome Devops](/lists/awesome-devops/) | 106 | 0.0% | 6.6% | 13.2% | 19.8% |
| [Awesome Public Datasets](/lists/awesome-public-datasets/) | 267 | 1.1% | 4.1% | 14.2% | 19.5% |
| [Awesome Oss Alternatives](/lists/awesome-oss-alternatives/) | 215 | 3.3% | 6.0% | 9.3% | 18.6% |
| [Awesome Rails Gems](/lists/awesome-rails-gems/) | 129 | 0.0% | 0.0% | 18.6% | 18.6% |
| [Awesome Music Gear Firmware](/lists/awesome-music-gear-firmware/) | 369 | 0.3% | 1.4% | 15.4% | 17.1% |
| [Awesome Alternatives In Rust](/lists/awesome-alternatives-in-rust/) | 110 | 0.0% | 2.7% | 11.8% | 14.5% |
| [Awesome Duckdb](/lists/awesome-duckdb/) | 257 | 0.0% | 1.9% | 12.5% | 14.4% |
| [Awesome Django](/lists/awesome-django/) | 225 | 0.0% | 0.4% | 12.4% | 12.9% |
| [Awesome Agents](/lists/awesome-agents/) | 265 | 1.1% | 0.4% | 10.6% | 12.1% |
| [Awesome Bevy](/lists/awesome-bevy/) | 125 | 1.6% | 4.0% | 6.4% | 12.0% |
| [Awesome Mac](/lists/awesome-mac/) | 1,348 | 0.7% | 1.4% | 8.9% | 11.0% |
| [Open Source Mac Os Apps](/lists/open-source-mac-os-apps/) | 1,361 | 0.0% | 0.0% | 10.9% | 10.9% |
| [Awesome Home Assistant](/lists/awesome-home-assistant/) | 233 | 0.0% | 0.0% | 10.3% | 10.3% |
| [Open Source Alternatives](/lists/open-source-alternatives/) | 146 | 0.0% | 1.4% | 8.2% | 9.6% |
| [Awesome Mcp Servers](/lists/awesome-mcp-servers/) | 1,400 | 0.9% | 0.6% | 7.8% | 9.4% |
| [Awesome Testing](/lists/awesome-testing/) | 170 | 0.0% | 0.6% | 7.1% | 7.6% |
| [Awesome Agent Harness](/lists/awesome-agent-harness/) | 341 | 0.0% | 4.4% | 2.6% | 7.0% |
| [Awesome Rtc](/lists/awesome-rtc/) | 102 | 0.0% | 0.0% | 6.9% | 6.9% |
| [Awesome React](/lists/awesome-react/) | 138 | 0.0% | 0.7% | 5.8% | 6.5% |
| [Awesome Prompts](/lists/awesome-prompts/) | 236 | 0.0% | 0.4% | 5.5% | 5.9% |
| [Awesome Sysadmin](/lists/awesome-sysadmin/) | 237 | 0.0% | 0.8% | 5.1% | 5.9% |
| [Awesome Aitools](/lists/awesome-aitools/) | 172 | 1.2% | 0.6% | 4.1% | 5.8% |
| [Awesome Cli Coding Agents](/lists/awesome-cli-coding-agents/) | 505 | 1.0% | 1.8% | 3.0% | 5.7% |
| [Awesome Claws](/lists/awesome-claws/) | 198 | 3.0% | 2.0% | 0.0% | 5.1% |
| [Awesome Python](/lists/awesome-python/) | 548 | 0.0% | 0.2% | 4.2% | 4.4% |
| [Awesome Codex Plugins](/lists/awesome-codex-plugins/) | 656 | 2.0% | 0.9% | 0.0% | 2.9% |
| [Awesome Harness Engineering](/lists/awesome-harness-engineering/) | 347 | 0.6% | 1.4% | 0.3% | 2.3% |
| [Awesome Selfhosted](/lists/awesome-selfhosted/) | 1,136 | 0.0% | 0.2% | 1.7% | 1.8% |
| [Awesome Bend](/lists/awesome-bend/) | 233 | 0.9% | 0.4% | 0.0% | 1.3% |
| [Awesome Opensource Ai](/lists/awesome-opensource-ai/) | 1,193 | 0.0% | 0.2% | 0.4% | 0.6% |

## How we did the audit

- **Lists:** the 218 awesome lists that were active on Browse Awesome and not archived on December 21, 2026. They are the lists in our catalog, not a random sample of GitHub.
- **Links:** every `github.com/owner/repository` link in each list's main README. We didn't follow links to other files, so lists that keep entries elsewhere are undercounted. Links to the list itself were ignored.
- **Checks:** we looked up all 52,245 distinct links through GitHub's GraphQL API between 22:20 and 22:39 UTC. After following renames, they resolved to 50,675 repositories plus 702 that were not found. The overall, star and language figures count each repository once. The list figures count each list's own links.
- **Quiet:** not archived, and the latest commit on the default branch is more than 365 days old. Work on other branches isn't counted.
- **Spot checks:** we opened 25 random "not found" links on GitHub and all returned 404. We looked up the archive status of 25 other repositories a second way and all matched.
- **One outlier:** [Awesome Game Security](/lists/awesome-game-security/) holds 4,447 links and more than a third of the missing repositories. Without it, 0.9% of links are gone instead of 1.3%.
- **Left out of the list table:** Fucking Awesome Mac, because it mirrors Awesome Mac.

We didn't test whether any project works. Activity isn't quality, and we didn't score security or documentation.

To cite this: Browse Awesome, *Are awesome lists up to date? We checked 51,377 linked repositories*, December 22, 2026, `https://browseawesome.com/blog/awesome-lists-audit/`.
