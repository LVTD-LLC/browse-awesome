---
slug: awesome-alternatives-in-rust
source: TaKO8Ki/awesome-alternatives-in-rust
updated: 2026-12-16
reviewed_by: Browse Awesome editors
title: About Awesome Alternatives in Rust
---

[TaKO8Ki/awesome-alternatives-in-rust](https://github.com/TaKO8Ki/awesome-alternatives-in-rust) is "a curated list of replacements for existing software written in Rust". GitHub user TaKO8Ki started it in 2021 under the name "Awesome Rewrite It In Rust" and renamed it later. That account still accounts for most of its commits. Each entry is a Rust project paired with the familiar tool it can stand in for.

The list has three parts. **Applications** covers containers, databases, games, observability, performance, system tools, terminals, text editors, text processing, utilities and web. **Development tools** covers command runners, compilers, linters and runtimes. **Libraries** covers email, machine learning, message queues and search.

Picks from this list for common jobs:

- **Search code faster than grep:** [ripgrep](https://github.com/BurntSushi/ripgrep), under Text processing. It respects .gitignore by default.
- **Find files with a simpler syntax than find:** [fd](https://github.com/sharkdp/fd), under System tools.
- **Read files with syntax highlighting instead of cat:** [bat](https://github.com/sharkdp/bat), under System tools.
- **Jump between directories by frecency instead of cd:** [zoxide](https://github.com/ajeetdsouza/zoxide), under System tools.
- **Replace a Makefile used only as a task runner:** [just](https://github.com/casey/just), under Command runners.

**Caveat:** the list changes slowly. Its last commit was in July 2026, and dozens of pull requests were open when we reviewed it, so newer Rust tools may be missing. Only one entry, ytop, is flagged "no longer maintained" in the README, so don't read the absence of a flag as proof of upkeep; you can [filter for projects with no push in a year](/lists/awesome-alternatives-in-rust/?unmaintained_days=365). For a wider survey of the Rust ecosystem, see [Awesome Rust](/lists/awesome-rust/).
