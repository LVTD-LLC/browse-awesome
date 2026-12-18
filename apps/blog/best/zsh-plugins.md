---
title: "Best Zsh plugins (2026): what each one does, load order and upkeep"
seo_title: Best Zsh Plugins (2026) — Updated Monthly
description: >-
  The Zsh plugins worth installing for suggestions, syntax highlighting, completion,
  history search, directory jumping and prompts, with the load order each one needs,
  how to install it with or without Oh My Zsh, and when its code last changed on
  GitHub.
meta_description: The best Zsh plugins by job, with install lines for Oh My Zsh and plain zsh, the load order that keeps them working, and when each was last updated. Refreshed monthly.
edition: December 2026
published_at: 2026-12-15T01:45:00+03:00
updated_at: 2026-12-19T01:45:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Best of
  - Command line
tags:
  - Zsh
  - Oh My Zsh
  - Shell
  - Terminal
keywords:
  - best zsh plugins
  - zsh plugins
  - best oh my zsh plugins
  - zsh autosuggestions
  - zsh syntax highlighting
  - fzf-tab
  - zsh plugin manager
featured_repositories:
  - zsh-users/zsh-autosuggestions
  - zsh-users/zsh-syntax-highlighting
  - zdharma-continuum/fast-syntax-highlighting
  - zsh-users/zsh-completions
  - Aloxaf/fzf-tab
  - marlonrichert/zsh-autocomplete
  - zsh-users/zsh-history-substring-search
  - junegunn/fzf
  - atuinsh/atuin
  - ajeetdsouza/zoxide
  - MichaelAquilina/zsh-you-should-use
  - jeffreytse/zsh-vi-mode
  - romkatv/powerlevel10k
  - starship/starship
faq:
  - question: What are the best Zsh plugins to install first?
    answer: >-
      zsh-autosuggestions and zsh-syntax-highlighting give the biggest change for the least setup:
      grey suggestions from your history as you type, and red or green highlighting before you press
      Enter. Add fzf for fuzzy Ctrl-R history search, and fzf-tab if you want to filter tab
      completions. Install zoxide if you change directories a lot.
  - question: Does Oh My Zsh include zsh-autosuggestions and zsh-syntax-highlighting?
    answer: >-
      Yes, since September 10, 2026. Oh My Zsh now ships both in its plugins folder, so after
      updating (omz update) you only add them to the plugins array, with zsh-syntax-highlighting
      last. If you cloned them into $ZSH_CUSTOM/plugins earlier, Oh My Zsh still loads your copy
      first, and it won't get the bundled updates; delete the custom copy to switch.
  - question: In what order should I load Zsh plugins?
    answer: >-
      Load completion additions such as zsh-completions before compinit, then compinit, then fzf-tab,
      then plugins that wrap widgets such as zsh-autosuggestions, then zsh-syntax-highlighting, then
      zsh-history-substring-search. Initialize zoxide after compinit. Each of these rules comes from
      the plugin's own README.
  - question: Why is my Zsh slow to start?
    answer: >-
      The usual causes are compinit running more than once, a framework loading many plugins you
      don't use, and tools that run a subprocess at startup. Measure before changing anything: time
      zsh -i -c exit gives a rough number, and romkatv/zsh-bench measures the startup and input lag
      you actually notice. Plugin managers such as antidote, zinit and zimfw can load plugins from a
      static file or defer them until after the first prompt.
  - question: Is Powerlevel10k still maintained?
    answer: >-
      Only lightly. Its README says the project has very limited support, no new features are in the
      works and most bugs will go unfixed. It still gets occasional fixes: version 1.21.0 came out on
      November 19, 2026. It works well today, but if you're choosing a prompt now, Starship is under
      active development and works in other shells too.
  - question: Do I need a plugin manager for Zsh?
    answer: >-
      No. Every plugin here can be installed by cloning it and adding one source line to .zshrc. A
      manager earns its place once you have more than a handful of plugins and want updates in one
      command, a fixed load order or faster startup. Oh My Zsh is the easiest start; antidote and
      zimfw are lighter if startup time matters.
---

**Short answer:** install [zsh-autosuggestions](#zsh-autosuggestions-suggestions-from-your-history) and [zsh-syntax-highlighting](#zsh-syntax-highlighting-see-mistakes-before-you-press-enter), then [fzf](#fzf-fuzzy-ctrl-r-and-file-search) for history search. Add [fzf-tab](#fzf-tab-filter-tab-completions-with-fzf) if long completion menus annoy you and [zoxide](#zoxide-jump-to-directories-you-use-often) if you change directories a lot. Load zsh-syntax-highlighting last. If you use Oh My Zsh, you no longer need to clone the first two: since September 2026 they ship with it.

Most Zsh plugins fail for one of two reasons: they're loaded in the wrong order, or nobody has touched them in years. "Best Zsh plugins" lists rarely mention either. This guide sorts plugins by job and gives the load order each one needs, the install line with and without Oh My Zsh, and when its code last changed on GitHub.

We read each plugin's README and checked its repository through the GitHub API on December 14, 2026. Commit counts cover November 14 to December 13, 2026. All 14 picks are in [Awesome Zsh Plugins](/lists/awesome-zsh-plugins/), which links to 2,803 repositories. Browse Awesome indexes 1,215 of them, and 76 of those are archived. For modern replacements of grep, find, cat and ls, see our [modern CLI tools guide](/best/modern-cli-tools/); for more terminal apps, see [Awesome CLI Apps](/lists/awesome-cli-apps/).

## What changed in this edition

- **First edition (December 2026).** We refresh this page monthly at this URL. From the next update, this section lists new entries, plugins that dropped out and the biggest changes.
- **Oh My Zsh now bundles zsh-autosuggestions and zsh-syntax-highlighting.** A commit on September 10, 2026 added both to its `plugins/` folder, and the bundled syntax highlighter was last synced with its upstream repository on December 13. Many guides still tell you to `git clone` them into `$ZSH_CUSTOM/plugins` first. You don't need to anymore, and an old clone there takes precedence over the bundled copy.

**Quick picks by job**

- **Suggestions as you type:** [zsh-autosuggestions](#zsh-autosuggestions-suggestions-from-your-history)
- **Catch typos before running:** [zsh-syntax-highlighting](#zsh-syntax-highlighting-see-mistakes-before-you-press-enter) or [fast-syntax-highlighting](#fast-syntax-highlighting-a-themeable-alternative)
- **More and better tab completion:** [zsh-completions](#zsh-completions-completion-scripts-zsh-doesnt-ship) and [fzf-tab](#fzf-tab-filter-tab-completions-with-fzf)
- **Completion without pressing Tab:** [zsh-autocomplete](#zsh-autocomplete-a-live-completion-menu)
- **Searching your history:** [fzf](#fzf-fuzzy-ctrl-r-and-file-search), [Atuin](#atuin-history-in-a-database-synced-if-you-want) or [zsh-history-substring-search](#zsh-history-substring-search-up-arrow-through-matches)
- **Changing directories:** [zoxide](#zoxide-jump-to-directories-you-use-often)
- **Learning your own aliases:** [zsh-you-should-use](#zsh-you-should-use-reminders-for-aliases-you-forgot)
- **Vim keys on the command line:** [zsh-vi-mode](#zsh-vi-mode-a-fuller-vim-mode)
- **A prompt:** [Starship or Powerlevel10k](#prompts-starship-and-powerlevel10k)

## Comparison table

| Plugin | Job | Last commit (Dec 14) | Commits in 30 days | License | Oh My Zsh |
| --- | --- | --- | --- | --- | --- |
| zsh-autosuggestions | Suggestions | Jun 24, 2025 | 0 | MIT | Bundled |
| zsh-syntax-highlighting | Highlighting | Dec 12, 2026 | 5 | BSD-3-Clause | Bundled |
| fast-syntax-highlighting | Highlighting | Aug 31, 2026 | 0 | BSD-3-Clause | Clone to custom |
| zsh-completions | Completion scripts | Dec 14, 2026 | 13 | Zsh license | Add to `fpath` |
| fzf-tab | Completion menu | Jun 4, 2026 | 0 | MIT | Clone to custom |
| zsh-autocomplete | Live completion | Dec 4, 2026 | 13 | MIT | See notes |
| zsh-history-substring-search | History | Sep 18, 2026 | 0 | BSD-style (in file) | Bundled |
| fzf | Fuzzy finder | Dec 14, 2026 | 29 | MIT | Bundled (needs binary) |
| Atuin | History database | Dec 14, 2026 | 100+ | MIT | Use `atuin init zsh` |
| zoxide | Directory jumping | Dec 3, 2026 | 19 | MIT | Bundled (needs binary) |
| zsh-you-should-use | Alias reminders | May 26, 2026 | 0 | GPL-3.0 | Clone to custom |
| zsh-vi-mode | Vim mode | Dec 14, 2026 | 100+ | MIT | Clone to custom |

"Bundled" means the plugin is in Oh My Zsh's `plugins/` folder, so you only add its name to `plugins=(...)`. "Needs binary" means the bundled plugin only sets up a program you install separately. No commits in 30 days isn't a warning sign on its own: a small, finished plugin doesn't need them. Check the open issues for problems that affect you.

## The two everyone installs

### zsh-autosuggestions: suggestions from your history

**Best for:** retyping less · **Oh My Zsh:** `plugins=(... zsh-autosuggestions)` · **Plain zsh:** clone [zsh-users/zsh-autosuggestions](https://github.com/zsh-users/zsh-autosuggestions) and `source` `zsh-autosuggestions.zsh`

As you type, the plugin shows the rest of a matching command in grey after the cursor. Press → or End to accept it. By default the suggestion comes from your most recent matching history entry. Setting `ZSH_AUTOSUGGEST_STRATEGY=(history completion)` falls back to what tab completion would offer when history has no match, and `match_prev_cmd` prefers commands that followed the one you just ran. Suggestions are fetched asynchronously in zsh 5.0.8 and later, so typing doesn't stall.

**Worth knowing:** the repository's last commit was on June 24, 2025, and it has 170 open issues. It still works, but don't expect fixes soon. If suggestions are invisible in iTerm2, the README points to a color setting, not the plugin. If you also use fzf-tab, load fzf-tab first.

### zsh-syntax-highlighting: see mistakes before you press Enter

**Best for:** catching typos, unknown commands and unclosed quotes · **Oh My Zsh:** `plugins=(... zsh-syntax-highlighting)` as the last entry · **Plain zsh:** clone [zsh-users/zsh-syntax-highlighting](https://github.com/zsh-users/zsh-syntax-highlighting) and `source` it at the end of `.zshrc`

Commands turn green when they exist and red when they don't, and strings, options and paths get their own colours as you type. Unlike zsh-autosuggestions, it's still maintained: 5 commits in the last 30 days, the latest on December 12.

**Worth knowing:** load order matters more here than for any other plugin. The README says to source it after everything that creates or wraps editor widgets, including `compinit`, because its hooks run in the order they were registered. In practice, keep it at the end of your plugin list, with only zsh-history-substring-search after it.

### fast-syntax-highlighting: a themeable alternative

**Best for:** people who want to tweak colours, or use zinit · **Install:** clone [zdharma-continuum/fast-syntax-highlighting](https://github.com/zdharma-continuum/fast-syntax-highlighting) into `$ZSH_CUSTOM/plugins` or load it with a plugin manager

It does the same job with a different engine. Run `fast-theme -l` to list themes and `fast-theme <name>` to switch, and "chroma" functions add highlighting for specific commands. It's maintained by the zdharma-continuum community organization, which also maintains zinit, and the last commit was on August 31, 2026.

**Worth knowing:** pick one highlighter, not both. If you use fzf-tab, load fast-syntax-highlighting after it.

## Better tab completion

### zsh-completions: completion scripts zsh doesn't ship

**Best for:** getting completions for tools whose completions aren't bundled with zsh · **Install:** add [zsh-users/zsh-completions](https://github.com/zsh-users/zsh-completions)'s `src` folder to `fpath` before `compinit`, or use your OS package (Homebrew, apt via OBS, pacman and others)

It's a collection of completion definitions waiting to be merged into zsh itself. It had 13 commits in the last 30 days, and release 0.36.0 came out on March 9, 2026.

**Worth knowing:** with Oh My Zsh, the README says *not* to list it in `plugins=(...)`. Clone it into the custom plugins folder and add `fpath+=${ZSH_CUSTOM:-${ZSH:-~/.oh-my-zsh}/custom}/plugins/zsh-completions/src` before the line that sources `oh-my-zsh.sh`, which avoids regenerating the completion cache on every start. After adding it, delete `~/.zcompdump` once so the new completions are picked up.

### fzf-tab: filter tab completions with fzf

**Best for:** long completion lists (git branches, files, processes) you'd rather search than scroll · **Install:** clone [Aloxaf/fzf-tab](https://github.com/Aloxaf/fzf-tab) into `$ZSH_CUSTOM/plugins` and add `fzf-tab`, or `source` it after `compinit`

Press Tab and the usual completion menu opens in fzf instead, so you can type to filter it. It uses zsh's own completion results, so everything that completes today still completes. With a `zstyle` you can add previews, for example the contents of a directory while completing `cd`, and on tmux 3.2 or later it can open in a popup.

**Worth knowing:** it needs the `fzf` binary installed. The README is strict about order: after `compinit`, but before plugins that wrap widgets such as zsh-autosuggestions and fast-syntax-highlighting. If it misbehaves, make sure it's the last plugin to bind Tab. Version 1.3.0 came out on March 16, 2026, and the last commit was on June 4.

### zsh-autocomplete: a live completion menu

**Best for:** people who want completions to appear as they type, IDE-style · **Install:** clone [marlonrichert/zsh-autocomplete](https://github.com/marlonrichert/zsh-autocomplete), or use Homebrew, Nix, pacman or Portage for releases

Completions are listed under the command line while you type, without pressing anything. Tab inserts the top one, and ↓ moves into the list. It also adds multi-line history search and completion of recent directories. It's actively developed: 13 commits in the last 30 days, the latest on December 4.

**Worth knowing:** it takes over the whole completion system. The README says to remove every `compinit` call from `.zshrc` and source the plugin near the top, before any `compdef`. On Ubuntu, you also set `skip_global_compinit=1` in `.zshenv`. Oh My Zsh and other frameworks run `compinit` for you, and fzf-tab replaces the same completion menu, so try zsh-autocomplete on a plain setup first. The README says keys taken by other plugins can be fixed by changing the order you source plugins in or rebinding keys afterwards.

## History and navigation

### fzf: fuzzy Ctrl-R and file search

**Best for:** finding any command you've ever run · **Install:** install the `fzf` binary, then add `source <(fzf --zsh)` to `.zshrc`, or use Oh My Zsh's bundled `fzf` plugin

[junegunn/fzf](https://github.com/junegunn/fzf) is a general fuzzy finder, but its shell integration is the reason it's on every list: Ctrl-R searches your whole history with fuzzy matching, Ctrl-T inserts file paths, and Alt-C changes into a directory you pick. It's very actively maintained: 29 commits in 30 days, and version 0.76.0 came out on December 14, 2026.

**Worth knowing:** if `fzf --zsh` fails, your package manager's fzf is too old for that command, so update it or follow the README for your version. To keep only some bindings, the README shows how to turn off the others, for example `FZF_ALT_C_COMMAND= source <(fzf --zsh)`.

### Atuin: history in a database, synced if you want

**Best for:** keeping full history across machines, with the directory, exit code and duration of every command · **Install:** install [atuinsh/atuin](https://github.com/atuinsh/atuin), then add `eval "$(atuin init zsh)"`

Atuin replaces zsh's history file with a SQLite database and gives you a full-screen search on Ctrl-R. Sync is optional: it can work entirely offline, sync through Atuin's server or through a server you host, and the README says everything it syncs is end-to-end encrypted. Release 18.28.0 came out on December 12, 2026.

**Worth knowing:** Atuin and fzf both bind Ctrl-R, so decide which one owns history search. It's a separate program with its own daemon options, not a small plugin, so read what it stores before you sync work machines.

### zsh-history-substring-search: up arrow through matches

**Best for:** a lighter alternative to fuzzy search · **Oh My Zsh:** `plugins=(... history-substring-search)` · **Plain zsh:** clone [zsh-users/zsh-history-substring-search](https://github.com/zsh-users/zsh-history-substring-search) and `source` it

Type part of a command, then press ↑ and ↓ to cycle through history entries that contain it. The README calls it a clean-room implementation of the Fish shell's history search. You bind the keys yourself after loading it (the README lists the codes for common terminals).

**Worth knowing:** if you use zsh-syntax-highlighting, load this *after* it. The repository has no license file, but its script carries a BSD-style license in the header.

### zoxide: jump to directories you use often

**Best for:** replacing long `cd` paths with `z proj` · **Install:** install the `zoxide` binary, then add `eval "$(zoxide init zsh)"`, or use Oh My Zsh's bundled `zoxide` plugin

[ajeetdsouza/zoxide](https://github.com/ajeetdsouza/zoxide) learns which directories you visit and how recently, so `z` plus a fragment takes you to the best match and `zi` lets you choose interactively (with fzf). It works in every major shell, which helps if you also use bash or fish. Version 0.11.0 came out on December 3, 2026.

**Worth knowing:** add the `init` line after `compinit` so completions work. The README suggests deleting `~/.zcompdump*` and running `compinit` again if they don't. Oh My Zsh's older `z` plugin also defines a `z` command, so enable only one of them.

## Habits and keys

### zsh-you-should-use: reminders for aliases you forgot

**Best for:** actually using the aliases you (or Oh My Zsh) defined · **Install:** clone [MichaelAquilina/zsh-you-should-use](https://github.com/MichaelAquilina/zsh-you-should-use) into `$ZSH_CUSTOM/plugins` as `you-should-use`, or use a plugin manager

When you type a command that has an alias, such as `git status` when `gst` exists, it prints a reminder. It also detects global and git aliases. "Hardcore" mode refuses to run the long form until you use the alias. That's handy after enabling Oh My Zsh's `git` plugin, which defines dozens of aliases you'll never remember otherwise.

**Worth knowing:** it's GPL-3.0, unlike the rest of this list (that only matters if you redistribute it). The last commit was on May 26, 2026.

### zsh-vi-mode: a fuller Vim mode

**Best for:** Vim users who find zsh's built-in `bindkey -v` too limited · **Install:** clone [jeffreytse/zsh-vi-mode](https://github.com/jeffreytse/zsh-vi-mode) or use a plugin manager

It adds text objects, surround commands, a different cursor style per mode, system-clipboard copy and paste, and `vv` to edit the command in an external editor. It had at least 100 commits in the last 30 days, 93 of them by its author, and version 0.13.0 came out on December 11, 2026.

**Worth knowing:** it rebinds a lot of keys, so plugins that bind keys before it (fzf's Ctrl-R, for example) can lose them. The README provides its own functions for defining widgets and key bindings, and recommends using them when keys conflict. It also warns when another plugin redefines its keys (`ZVM_QUIET_CONFLICTS=true` turns the warning off). Oh My Zsh's bundled `vi-mode` plugin is a lighter option if you only need the basics.

## Prompts: Starship and Powerlevel10k

A prompt isn't a plugin, but it's usually the slowest part of a shell setup, and it's the other thing everyone asks about.

- **[Starship](https://github.com/starship/starship)** (ISC) is a single binary configured with `starship.toml`, and it works in zsh, bash, fish, PowerShell and others. It had 78 commits in 30 days, and version 1.28.0 came out on December 6, 2026. Enable it with `eval "$(starship init zsh)"`.
- **[Powerlevel10k](https://github.com/romkatv/powerlevel10k)** (MIT) is a zsh theme with a configuration wizard and "instant prompt", which draws the prompt before the rest of `.zshrc` finishes loading. Its README starts with a warning: the project has very limited support, no new features are in the works and most bugs will go unfixed. It still gets occasional fixes, and version 1.21.0 came out on November 19, 2026. If it already works for you, there's no urgent reason to switch. If you're choosing a prompt now, the warning is worth weighing.

## Plugin managers, and keeping startup fast

You don't need a manager: every plugin above works with `git clone` and one `source` line. Managers help with updates, load order and startup time.

- **[Oh My Zsh](https://github.com/ohmyzsh/ohmyzsh)** is a framework with about 380 bundled plugins (381 folders on December 14), including `git`, `sudo` (press Esc twice to prefix `sudo`), `extract`, `fzf`, `zoxide` and, since September, the two plugins above. It's the easiest start, but loading many plugins adds up.
- **[antidote](https://github.com/mattmc3/antidote)** reads plugins from a `.zsh_plugins.txt` file and can generate a static load script, so startup doesn't run the manager at all. It also loads Oh My Zsh plugins individually. Version 2.4.0 came out on December 1, 2026.
- **[zinit](https://github.com/zdharma-continuum/zinit)** has "turbo mode", which loads plugins after the first prompt appears. It's powerful but has the steepest learning curve here. Version 3.17.1 came out on October 10, 2026.
- **[zimfw](https://github.com/zimfw/zimfw)** and **[Prezto](https://github.com/sorin-ionescu/prezto)** are lighter frameworks. zimfw released version 1.21.1 on November 17, 2026.
- **[Zap](https://github.com/zap-zsh/zap)** is minimal, but its last release was 1.2.0 in May 2023 and its last commit was on March 1, 2026. **[Antigen](https://github.com/zsh-users/antigen)** is the older manager that antidote's design descends from (through Antibody), so antidote's basic usage will look familiar if you're moving from it.

To find out where the time goes, start with `time zsh -i -c exit`, then use [romkatv/zsh-bench](https://github.com/romkatv/zsh-bench), which measures the startup and input lag you actually notice. The most common fix is making sure `compinit` runs once.

## A starting `.zshrc` (Oh My Zsh)

```zsh
# Extra completions go on fpath before Oh My Zsh runs compinit
fpath+=${ZSH_CUSTOM:-${ZSH:-~/.oh-my-zsh}/custom}/plugins/zsh-completions/src

plugins=(
  git
  fzf
  zoxide
  fzf-tab                  # cloned into $ZSH_CUSTOM/plugins; before widget wrappers
  zsh-autosuggestions      # bundled since September 2026
  zsh-syntax-highlighting  # bundled; keep it last
)

source $ZSH/oh-my-zsh.sh
```

Run `omz update` first so the bundled plugins are there. Add `history-substring-search` after `zsh-syntax-highlighting` if you want it, and leave `fzf-tab` out if you don't have the `fzf` binary.

## How we chose these plugins

We started from the plugins and tools that [Awesome Zsh Plugins](/lists/awesome-zsh-plugins/) links to and that 2026 "best Zsh plugins" roundups recommend most often, then kept the ones that solve a common job. We read each README for install steps and load-order rules, and checked license, latest commit, latest release and 30-day commit counts through the GitHub API on December 14, 2026 (we counted up to 100, so 100+ means at least 100). Commit counts measure activity, not quality, and a quiet plugin can still be the right choice. We didn't benchmark startup times, because they depend on your machine and the rest of your configuration. Measure your own with the tools above.

Sorting Awesome Zsh Plugins by stars won't give you a plugin shortlist: the most-starred repositories it links to include yt-dlp, nvm and the Oh My Zsh framework itself, because the list also covers tools that integrate with zsh. On Browse Awesome you can [search that list](/lists/awesome-zsh-plugins/) by name or topic, hide archived repositories and sort by recent activity.
