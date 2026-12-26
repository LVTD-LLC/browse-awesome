---
title: "Best modern CLI tools (2026): replacements for grep, find, cat, ls and more"
seo_title: Best Modern CLI Tools (2026) — grep, find, cat, ls Replacements
description: >-
  The modern command line tools worth installing in place of grep, find, cat, ls, cd, du,
  df, top, ps, sed, diff, man, time and curl: what each one changes, which ones are safe to
  alias over the original, how to install them and when their code last changed on GitHub.
meta_description: Modern replacements for grep, find, cat, ls, du, top, sed and more, with the defaults that differ, which are safe to alias and when each was last updated. Refreshed monthly.
edition: December 2026
published_at: 2026-12-19T01:45:00+03:00
updated_at: 2026-12-26T15:30:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Best of
  - Command line
tags:
  - CLI
  - Terminal
  - Rust
  - Unix
keywords:
  - best cli tools
  - modern cli tools
  - modern unix tools
  - modern command line tools
  - best rust cli tools
  - rust cli tools
  - grep alternative
  - ls alternative
featured_repositories:
  - BurntSushi/ripgrep
  - sharkdp/fd
  - sharkdp/bat
  - eza-community/eza
  - ajeetdsouza/zoxide
  - bootandy/dust
  - muesli/duf
  - aristocratos/btop
  - ClementTsang/bottom
  - dalance/procs
  - chmln/sd
  - dandavison/delta
  - tealdeer-rs/tealdeer
  - sharkdp/hyperfine
  - ducaale/xh
faq:
  - question: What are the best modern CLI tools to install first?
    answer: >-
      ripgrep (rg) for searching file contents, fd for finding files, bat for reading files with
      syntax highlighting, and zoxide for jumping between directories. They cover the commands
      most people type all day, work on Linux, macOS and Windows, and each had commits in the 30
      days before December 18, 2026.
  - question: Is it safe to alias grep to rg or find to fd?
    answer: >-
      Not as a blanket alias. ripgrep searches recursively and skips files listed in .gitignore,
      hidden files and binary files by default, and its own README says it doesn't follow POSIX.
      fd takes a regular expression instead of find's expression syntax and also skips hidden and
      ignored files. Type rg and fd by name and leave grep and find alone for scripts. bat is the
      exception: its README suggests alias cat='bat --paging=never', and it prints plain text when
      piped.
  - question: Why is the command called batcat or fdfind on Ubuntu?
    answer: >-
      Name clashes with older Debian packages. Ubuntu's fd-find package installs the binary as
      fdfind, and on some older Debian and Ubuntu releases bat installs as batcat. Both READMEs
      suggest a symlink in ~/.local/bin, for example ln -s $(which fdfind) ~/.local/bin/fd.
  - question: Is exa still maintained?
    answer: >-
      No. The first line of exa's README says it is unmaintained and points to eza, a community
      fork. exa's last commit was on September 24, 2024. eza is the one to install, though its own
      last commit at the time of writing was July 9, 2026.
  - question: Are these tools only for Rust users?
    answer: >-
      No. Most are written in Rust, but they ship as normal binaries through Homebrew, apt, winget
      and other package managers, so you don't need a Rust toolchain. duf is written in Go and btop
      in C++. cargo install is only one of the install options.
  - question: Should I replace top with btop or bottom?
    answer: >-
      Either is fine for watching a machine interactively; neither is meant for scripts. btop has
      full mouse support and reads the same theme files as bpytop and bashtop. bottom, run as btm,
      can be customized through command-line options or a config file and can send kill signals
      from its process list. Both had commits in the last 30 days.
---

**Short answer:** install [ripgrep](#ripgrep-search-file-contents-instead-of-grep), [fd](#fd-find-files-instead-of-find), [bat](#bat-read-files-instead-of-cat) and [zoxide](#zoxide-jump-to-directories-instead-of-cd) first. Add [delta](#delta-readable-git-diffs) if you read diffs in the terminal and [dust](#dust-and-duf-disk-usage-instead-of-du-and-df) when a disk fills up. Type the new tools by their own names instead of aliasing them over the originals: only `bat` and `zoxide` document a safe way to take over `cat` and `cd`.

"Modern Unix tools" lists usually stop at a name and a screenshot. The part that bites is what changes when you switch: `rg` quietly skips files your `.gitignore` lists, `fd` reads its pattern as a regular expression, `sd` edits files in place, and `eza -h` doesn't mean what `ls -h` means. This guide puts each tool next to the command it replaces, with the defaults that differ, whether it is safe to alias, how to install it and when its code last changed.

We read each tool's README and checked its repository through the GitHub API on December 18, 2026. Commit counts cover November 18 to December 18, 2026. Every pick is in at least one list Browse Awesome indexes; most are in [Awesome Alternatives in Rust](/lists/awesome-alternatives-in-rust/) (112 indexed repositories) and [Awesome CLI Apps](/lists/awesome-cli-apps/), whose GitHub repository is now archived. For shell plugins, see our [Zsh plugins guide](/best/zsh-plugins/).

## What changed in this edition

- **First edition (December 2026).** We refresh this page monthly at this URL. From the next update, this section lists new entries, tools that dropped out and the biggest changes.
- **New major releases this autumn:** ripgrep 16.0.0 on November 22, 2026, hyperfine 2.0.0 on October 7, 2026, and delta 0.25.0 on December 18, 2026. Check each project's release notes before upgrading scripts that depend on exact output.

**Quick picks by job**

- **Search inside files:** [ripgrep](#ripgrep-search-file-contents-instead-of-grep) (`rg`)
- **Find files by name:** [fd](#fd-find-files-instead-of-find)
- **Read a file:** [bat](#bat-read-files-instead-of-cat)
- **List a directory:** [eza](#eza-list-files-instead-of-ls)
- **Change directory:** [zoxide](#zoxide-jump-to-directories-instead-of-cd)
- **See what fills the disk:** [dust and duf](#dust-and-duf-disk-usage-instead-of-du-and-df)
- **Watch processes:** [btop or bottom](#btop-and-bottom-system-monitors-instead-of-top), and [procs](#procs-list-processes-instead-of-ps) for a one-off listing
- **Find and replace:** [sd](#sd-find-and-replace-instead-of-sed)
- **Read diffs:** [delta](#delta-readable-git-diffs)
- **Remember a command's flags:** [tealdeer](#tealdeer-short-examples-instead-of-man) (`tldr`)
- **Time a command properly:** [hyperfine](#hyperfine-benchmarks-instead-of-time)
- **Call an HTTP API:** [xh](#xh-http-requests-instead-of-curl)

## Comparison table

| Tool | Replaces | Last commit (Dec 18) | Commits in 30 days | License | Safe as an alias? |
| --- | --- | --- | --- | --- | --- |
| ripgrep (`rg`) | `grep` | Nov 24, 2026 | 77 | MIT or Unlicense | No |
| fd | `find` | Dec 13, 2026 | 42 | MIT and Apache-2.0 | No |
| bat | `cat` | Dec 18, 2026 | 100+ | MIT or Apache-2.0 | Yes, with `--paging=never` |
| eza | `ls` | Jul 9, 2026 | 0 | EUPL-1.2 | Interactive shells only |
| zoxide | `cd` | Dec 3, 2026 | 19 | MIT | Yes, via `--cmd cd` |
| dust | `du` | Nov 25, 2026 | 10 | Apache-2.0 | No |
| duf | `df` | Nov 15, 2026 | 0 | MIT | No |
| btop | `top` | Dec 16, 2026 | 10 | Apache-2.0 | Not needed |
| bottom (`btm`) | `top` | Dec 17, 2026 | 34 | MIT | Not needed |
| procs | `ps` | Nov 30, 2026 | 14 | MIT | No |
| sd | `sed` | Feb 25, 2026 | 0 | MIT | No |
| delta | `diff` in Git | Dec 18, 2026 | 100+ | MIT | Set as Git's pager |
| tealdeer (`tldr`) | `man` (examples) | Dec 5, 2026 | 7 | MIT or Apache-2.0 | Not needed |
| hyperfine | `time` | Oct 12, 2026 | 0 | MIT or Apache-2.0 | No |
| xh | `curl` | Dec 6, 2026 | 7 | MIT | No |

"Safe as an alias" asks one question: if you put `alias old=new` in your shell config, do commands you already type keep doing what you expect? "No" doesn't mean the tool is worse, only that its defaults or syntax differ enough that you should type its own name. Aliases in `.zshrc` or `.bashrc` don't affect scripts with a shebang, but they do affect commands you paste from documentation. No commits in 30 days isn't a warning sign on its own: a finished tool doesn't need them.

## Search and find

### ripgrep: search file contents instead of grep

**Install:** `brew install ripgrep`, `sudo apt-get install ripgrep`, `winget install BurntSushi.ripgrep.MSVC` or `cargo install ripgrep` · **Repo:** [BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep)

`rg pattern` searches the current directory recursively for a regular expression. The difference you notice first is automatic filtering: by default ripgrep skips files listed in `.gitignore`, `.ignore` and `.rgignore`, hidden files and directories, and binary files. That is why it is fast and quiet in a code repository, and why it can miss a match in `node_modules`, `.env` or a build folder. `rg -uuu` turns all of that filtering off. `rg -tpy foo` limits the search to Python files and `rg -Tjs foo` excludes JavaScript.

**Worth knowing:** ripgrep's README says plainly that it doesn't conform to POSIX and that grep is the better tool when you need something portable and present on every system. Keep `grep` in scripts and type `rg` interactively. Version 16.0.0 came out on November 22, 2026.

### fd: find files instead of find

**Install:** `brew install fd`, `apt install fd-find`, `winget install sharkdp.fd` or `cargo install fd-find` · **Repo:** [sharkdp/fd](https://github.com/sharkdp/fd)

`fd report` lists every file and directory under the current one whose name matches `report`. The pattern is a regular expression by default; add `-g` to use a glob such as `fd -g '*.pdf'`. Like ripgrep, fd skips hidden files and directories and anything matched by `.gitignore`. Use `-H` to include hidden files and `-I` to include ignored ones.

**Worth knowing:** fd doesn't understand `find`'s expression syntax (`-name`, `-mtime`, `-exec ... \;`), so an alias would break every `find` command you already know. On Ubuntu and Debian the binary is called `fdfind`, because another package already uses the name `fd`; the README suggests `ln -s $(which fdfind) ~/.local/bin/fd`.

## Reading and listing files

### bat: read files instead of cat

**Install:** `brew install bat`, `sudo apt install bat`, `winget install sharkdp.bat` or `cargo install --locked bat` · **Repo:** [sharkdp/bat](https://github.com/sharkdp/bat)

`bat file.py` prints the file with syntax highlighting, line numbers and Git change markers in the margin, and pipes long output into a pager such as `less`. When its output goes to another program or a file, bat stops decorating and prints the plain contents, so `bat a b > c` behaves like `cat`.

**Worth knowing:** this is the one replacement whose README endorses an alias: `alias cat='bat --paging=never'` keeps the never-page behavior of `cat`. On some older Debian and Ubuntu releases the binary is `batcat`; newer releases ship it as `bat`. It had 100+ commits in the last 30 days and released 0.27.0 on November 28, 2026.

### eza: list files instead of ls

**Install:** `brew install eza` or `cargo install eza` · **Repo:** [eza-community/eza](https://github.com/eza-community/eza)

eza lists files with colors, Git status, icons, hyperlinks and a tree view (`eza -T`). It is the maintained fork of exa: exa's README now opens with "exa is unmaintained, use the fork eza instead", and exa's last commit was on September 24, 2024.

**Worth knowing:** eza's short flags don't all mean what they mean in `ls`. In eza, `-h` adds a header row (not human-readable sizes), `-S` shows allocated block size (not sort by size) and `-t` chooses which timestamp to show (not sort by time); sorting is `-s size` or `-s modified`. Muscle memory like `ls -lhS` or `ls -lt` gives a different result, so if you alias `ls` to eza, do it only in interactive shells. eza's last commit was July 9, 2026, with no commits in the 30 days we checked, so watch the issue tracker before relying on it.

### zoxide: jump to directories instead of cd

**Install:** `brew install zoxide` or your package manager, then add `eval "$(zoxide init zsh)"` (or `bash`, `fish`) to your shell config · **Repo:** [ajeetdsouza/zoxide](https://github.com/ajeetdsouza/zoxide)

zoxide remembers the directories you visit. `z foo` jumps to the highest-ranked directory matching `foo`, `z foo bar` matches both words, and `zi foo` lets you pick interactively with fzf. Full paths still work, so `z ~/code/app` behaves like `cd`.

**Worth knowing:** `zoxide init --cmd cd zsh` makes zoxide take over `cd` itself, which is the documented way to replace it rather than a hand-written alias. Initialize it after `compinit` if you use Zsh completion; our [Zsh plugins guide](/best/zsh-plugins/#zoxide-jump-to-directories-you-use-often) covers the load order.

## Disk and processes

### dust and duf: disk usage instead of du and df

**Install:** `brew install dust` or `cargo install du-dust`; `brew install duf`, or `apt install duf` on Ubuntu 22.04+ and Debian 12+ · **Repos:** [bootandy/dust](https://github.com/bootandy/dust) and [muesli/duf](https://github.com/muesli/duf)

dust answers "what is filling this folder?". It draws the largest directories as a tree with bars showing each one's share, sized to fit your terminal, so you see the culprit without piping `du` through `sort`. `-d 2` limits the depth and `-n 5` shows five items. Note that the crate is `du-dust` but the command is `dust`.

duf answers "which disk is full?". It replaces `df` with a colored table grouped into local, network and special filesystems, and `--only local` or `--hide special` trims it. It can also print JSON with `--json`, which is easier to parse in a script than `df` output.

**Worth knowing:** keep `du` and `df` for scripts that parse their output. duf's last commit was November 15, 2026 and its last release (0.9.1) was in September 2025, so it changes slowly.

### btop and bottom: system monitors instead of top

**Install:** `brew install btop` or `sudo apt install btop`; `cargo install bottom --locked`, which installs the `btm` command · **Repos:** [aristocratos/btop](https://github.com/aristocratos/btop) and [ClementTsang/bottom](https://github.com/ClementTsang/bottom)

Both are full-screen monitors for CPU, memory, disks, network and processes. btop is written in C++, has full mouse support, lets you filter processes and switch sort order, and reads the same theme files as bpytop and bashtop. bottom is written in Rust, says it was inspired by gtop and gotop, supports Linux, macOS and Windows, and its process widget can sort, search and send kill signals.

**Worth knowing:** these are interactive programs, so there is nothing to alias. Pick one by trying both for a minute; there is no wrong answer. Both had commits this month: btop 10, bottom 34.

### procs: list processes instead of ps

**Install:** `brew install procs`, `winget install procs` or `cargo install procs` · **Repo:** [dalance/procs](https://github.com/dalance/procs)

`procs` prints a colored, human-readable process table, and `procs nginx` searches several columns at once instead of making you pipe `ps aux` into `grep`. It adds information `ps` doesn't show, such as the TCP and UDP ports a process listens on and the Docker container it belongs to, plus a tree view.

**Worth knowing:** its columns and flags are its own, so keep `ps` for scripts and anything you copy from documentation.

## Editing and diffs

### sd: find and replace instead of sed

**Install:** `cargo install sd` or your package manager · **Repo:** [chmln/sd](https://github.com/chmln/sd)

`sd before after` replaces every match without `s/.../.../g` and without escaping slashes. Patterns use the regular expression syntax you know from JavaScript and Python, and `-F` switches to plain strings so characters like `(`, `[` and `.` need no escaping at all.

**Worth knowing:** when you pass a file name, sd edits the file in place: `sd 'window.fetch' 'fetch' http.js` rewrites `http.js` immediately. Add `-p` to preview the change first, and commit before running it across a project. sd's last commit and release (1.1.0) were on February 25, 2026.

### delta: readable Git diffs

**Install:** the package is called `git-delta` in most package managers (`brew install git-delta`), but the command is `delta` · **Repo:** [dandavison/delta](https://github.com/dandavison/delta)

delta adds syntax highlighting, word-level change highlighting, line numbers and an optional side-by-side view to `git diff`, `git show`, `git log -p` and `git blame`. You don't alias it; you make it Git's pager in `~/.gitconfig`:

```gitconfig
[core]
    pager = delta
[interactive]
    diffFilter = delta --color-only
[delta]
    navigate = true  # n and N jump between files
```

**Worth knowing:** with `navigate = true`, `n` and `N` move between files in a large diff. Version 0.25.0 was released on December 18, 2026, and the repository had 100+ commits in the last 30 days.

## Learning and measuring commands

### tealdeer: short examples instead of man

**Install:** `brew install tealdeer` or `cargo install tealdeer`; the command is `tldr` · **Repo:** [tealdeer-rs/tealdeer](https://github.com/tealdeer-rs/tealdeer)

tealdeer is a fast client for the community [tldr pages](https://github.com/tldr-pages/tldr): `tldr tar` shows a handful of common examples instead of the full manual. It downloads the pages into a local cache, so it works offline after `tldr --update`.

**Worth knowing:** automatic cache updates are off by default; set `auto_update = true` in the `[updates]` section of its config, or run `tldr --update` now and then. It complements `man` rather than replacing it: when an example isn't enough, the manual is still there.

### hyperfine: benchmarks instead of time

**Install:** `brew install hyperfine` or `cargo install --locked hyperfine` · **Repo:** [sharkdp/hyperfine](https://github.com/sharkdp/hyperfine)

`hyperfine 'cmd one' 'cmd two'` runs each command many times and reports the mean, spread and how much faster one is than the other. `--warmup 3` runs a few untimed rounds first so file caches are warm, and it warns about statistical outliers that suggest something else interfered. Results export to Markdown, JSON or CSV.

**Worth knowing:** `time` measures one run, which is fine for "how long did that take?" and misleading for "which is faster?". Version 2.0.0 came out on October 7, 2026.

### xh: HTTP requests instead of curl

**Install:** `brew install xh` or `cargo install xh --locked`; the README also documents an install script · **Repo:** [ducaale/xh](https://github.com/ducaale/xh)

xh reimplements HTTPie's syntax in a single fast binary: `xh httpbin.org/post name=ada` sends JSON, and responses come back formatted and colored. `xhs` is the same command with HTTPS as the default scheme, and package-manager installs include it.

**Worth knowing:** the syntax is HTTPie's, not curl's, so keep `curl` for copied commands and scripts. To save requests, share them or run them as tests, see our [open-source Postman alternatives](/best/open-source-postman-alternatives/).

## How we chose these tools

We started from command-line tools that appear in lists Browse Awesome indexes, mainly [Awesome Alternatives in Rust](/lists/awesome-alternatives-in-rust/) and [Awesome CLI Apps](/lists/awesome-cli-apps/), and kept tools that do one everyday job better than a standard Unix command. For each we read the README and checked on GitHub on December 18, 2026: last commit, commits since November 18, latest release, license, and whether the repository is archived. The alias column comes from each project's documented defaults and flags, not from benchmarks; we didn't run speed tests, so we make no speed claims here.

We left out well-known tools that don't replace a standard command, such as [fzf](https://github.com/junegunn/fzf) (covered in the [Zsh plugins guide](/best/zsh-plugins/#fzf-fuzzy-ctrl-r-and-file-search)) and jq. We left out exa because it is unmaintained. Star counts aren't shown: they say more about a project's age and launch than about whether it suits your terminal today.

Writing your own command instead of installing one? We [tested five Python CLI libraries](/blog/python-cli-library-comparison/) with the same command and the same mistakes.

To explore further, [browse every repository in Awesome Alternatives in Rust](/repos/?list=awesome-alternatives-in-rust) or open a tool's page on Browse Awesome to see which other lists include it.
