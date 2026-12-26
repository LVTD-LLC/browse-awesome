---
title: How to check if a GitHub repo is safe before you run it
seo_title: How to Check if a GitHub Repo Is Safe, With Test Results
description: >-
  We cloned, opened and installed a sample repository full of harmless markers to see which steps
  run its code. Cloning ran nothing. Every JavaScript package manager ran the repository's own
  install scripts. Here is what to look for, with two commands that find it.
meta_description: Cloning a repo ran nothing in our test. Installing it did. See which commands run a GitHub repo's code, and two commands that find it first.
published_at: 2026-12-25T02:00:00+03:00
updated_at: 2026-12-27T03:00:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Repository evaluation
  - Security
tags:
  - GitHub
  - Security
  - npm
  - VS Code
keywords:
  - how to check if a github repo is safe
  - is this github repo safe
  - are github repos safe to download
  - github repo safety check
  - is git clone safe
faq:
  - question: Is it safe to git clone a repository?
    answer: >-
      A plain clone is the safest step. In our test, cloning, switching branches and committing ran
      none of the repository's code. Keep Git up to date, because a 2025 bug (CVE-2025-48384) could
      let a repository run code while its submodules were cloned. The larger risk starts when you
      install, build, open or run what you cloned.
  - question: Can npm install run malicious code?
    answer: >-
      Yes. npm 12 blocks install scripts from dependencies by default, but it still runs the
      preinstall, install, postinstall and prepare scripts of the repository you are in. Read its
      package.json and .npmrc first, then use npm install --ignore-scripts, ideally in a container.
  - question: Do GitHub stars mean a repository is safe?
    answer: >-
      No. Stars show attention, not a code review. Activity can be faked too: Kaspersky has
      described malicious repositories that inflated their commit counts with a file updated every
      few minutes.
  - question: Is it safe to open an unknown repository in VS Code?
    answer: >-
      Yes, if you leave the folder in Restricted Mode. In our test nothing ran there. After we trusted
      the folder and allowed automatic tasks, the repository's task ran. The next repository's
      task then ran as soon as we trusted it, with no second question.
  - question: Can a scanner tell me that a repository is safe?
    answer: >-
      No. A scanner can find known malware and suspicious patterns, but a clean result only means it
      found nothing. Read the files that run automatically, and run unfamiliar code in a container or
      virtual machine that has none of your credentials.
---

**Clone the repository, but don't install, build or trust it yet. First list the files that can run code on their own and read them. Then do the first install with scripts turned off, in a container if you can.** A plain clone ran nothing in our test. Installing was different: every JavaScript package manager we tried ran the repository's own scripts without asking.

We built a small sample repository on December 25, 2026, in which every script and automatic task only wrote its name to a log file. Then we cloned it, opened it and installed it with common tools, and read the log.

No check can prove that a repository is safe. These steps show you what would run, and when, so that you can decide before it does.

## What ran in our test

The first column says whether any code from the repository ran.

| Code ran? | What we did |
| --- | --- |
| No | `git clone`, switch branch, commit |
| **Yes** | Install with npm, pnpm, Yarn or Bun |
| **Yes** | `npm ls` or `npx` with npm 12, if there is an `.npm-extension` file |
| **Yes** | `pip install .`, or `uv sync` on a project built with `setup.py` |
| **Yes** | `pip install --dry-run .` |
| **Yes** | `cargo check` or `cargo build` |
| No | `go build` or `go vet` |
| **Yes** | `make -n` (print, don't run) |
| Not until allowed | Enter a folder with an `.envrc`, using [direnv](https://direnv.net/) |
| Not until trusted | Open in VS Code |
| Not until trusted | Start Claude Code |
| **Yes** | Run `claude -p` |

Two of the "yes" rows look like previews. `pip install --dry-run` still runs `setup.py` to learn the package's name and version. `make -n` still runs any `$(shell …)` line in the Makefile while reading it.

## 1. Check who you're cloning from

Do this on GitHub, before you clone.

- **Start from the project's own site or package page** and follow its link to GitHub. Copies of popular projects use similar names.
- **Compare the account with the claim.** A "well-known" tool under a one-month-old account with no other work deserves a pause.
- **Don't count stars or commits as proof.** Kaspersky found malicious repositories with polished READMEs whose [commit counts were inflated](https://securelist.com/gitvenom-campaign/115694/) by a timestamp file updated every few minutes.
- **Read the README's install steps.** Be wary of a command that downloads a script and runs it in one go, such as `curl … | bash`, and leave if it tells you to turn off your antivirus.
- **Search the Issues tab** for "malware", "virus" and "stolen". Finding nothing proves little, since the owner can delete issues.
- **Be careful with ready-made downloads.** You can read source code. You can't easily read an `.exe` on the Releases page or a password-protected ZIP linked from the README. [VirusTotal](https://www.virustotal.com/) can tell you if a file is already known to be bad.
- **Be suspicious of a stranger's "quick look".** Fake job interviews have used [repositories with a VS Code task](https://opensourcemalware.com/blog/latest-contagious-interview-malware-campaign-abuses-microsoft-vscode-tasks) that starts malware.

If you're still choosing between projects, our [shortlisting guide](/blog/how-to-shortlist-github-repositories/) covers maintenance, license and fit. Those are separate questions from safety.

## 2. Clone it and list what can run

Update Git, then use a plain `git clone`. Leave out `--recurse-submodules`: a [2025 Git bug](https://nvd.nist.gov/vuln/detail/CVE-2025-48384), since fixed, could let a repository run code that way.

Don't download an archive from somewhere else instead. A `.git` folder inside an archive can carry its own settings: when we put a harmless command in one, plain `git status` ran it. A clone of the same repository didn't.

**Haven't cloned it yet?** Our [repo check](/tools/github-repo-safety-check/) lists these files for a public GitHub repository and shows the commands inside them, in your browser.

From the top folder of the clone, this lists files that common tools run or take commands from:

```bash
git ls-files | grep -E '(^|/)(\.vscode/tasks\.json|\.claude/settings(\.local)?\.json|\.mcp\.json|\.codex/(config\.toml|hooks\.json)|\.devcontainer/.+|\.devcontainer\.json|\.envrc|\.npmrc|\.npm-extension\.[cm]js|\.yarnrc(\.yml)?|\.?pnpmfile\.[cm]?js|pnpm-workspace\.yaml|binding\.gyp|setup\.py|pdm_build\.py|pyproject\.toml|conftest\.py|build\.rs|\.cargo/config(\.toml)?|(GNU)?[Mm]akefile)$'
```

This finds many of the settings that make code run during an install, a build or when a folder opens:

```bash
git grep -nE '"((pre|post)?(install|prepare)|prepublish|pnpm:devPreinstall|allowScripts|onlyBuiltDependencies|trustedDependencies|built|hooks|runOn)" *:|"dependencies" *: *"|dangerously|allowBuilds|onlyBuiltDependencies|enableScripts|yarnPath|yarn-path|^plugins:|pnpmfile|extension-file|^ *git *=|^[[:space:]]*(package\.)?build *= *[^[:space:]tf]|(^|[[:space:].])rustc *=|rustc[a-z-]*wrapper' -- '*package.json' '*tasks.json' '*.claude/settings*.json' '*.npmrc' '*.yarnrc' '*.yarnrc.yml' '*pnpm-workspace.yaml' '*.cargo/config*' '*Cargo.toml'
```

Both only read files. On Windows, run them in Git Bash.

They give you a short list to read, not a verdict. They don't cover every tool, and someone determined can write a setting so that the second command misses it. Open the main `package.json` yourself even if nothing shows up. In Flask's repository, for example, the first command lists 10 of 236 files and the second finds nothing.

## 3. Know what's normal

Finding one of these files isn't a warning by itself. We also checked the main folder of 1,000 popular GitHub repositories to see how common they are:

| Out of 1,000 | What the repository contains |
| ---: | --- |
| 180 | `package.json` install script |
| 142 | Approved dependency scripts |
| 49 | Claude Code hooks |
| 48 | `setup.py` |
| 31 | `.envrc` |
| 25 | `.mcp.json` local program |
| 1 | VS Code task that runs on open |

Install scripts here include `prepare`, which also runs on install. Approved dependency scripts are explained in step 4. Hooks are commands Claude Code runs automatically, and `.mcp.json` lists helper programs for AI tools.

Only 393 of the 1,000 have a `package.json` there, so close to half of those run a script of their own when you install.

An install script is ordinary. Read it anyway: it's usually one line that builds the project or sets up Git hooks. **A VS Code task with `"runOn": "folderOpen"` is rare.** The one we found belongs to [Kilo Code](https://github.com/Kilo-Org/kilocode) and rebuilds the extension as you edit. In a repository from a stranger, find out what it does before you go further.

Stop and look closer if a command:

- downloads something and runs it
- contains a long encoded or scrambled string
- reads `.ssh`, `.aws`, browser profiles, wallets or `.env` files
- calls a script that has nothing to do with the project
- installs a package whose name is one letter away from a famous one

Scroll sideways too. Kaspersky's report describes malicious code hidden far along a very long line.

## 4. Do the first install with scripts off

Use a container, a virtual machine or a cloud development environment for this step if you can. Don't give it your home folder, SSH keys or cloud credentials. Turning scripts off helps, but it doesn't close every route.

Current package managers block install scripts from your *dependencies*, the packages a project pulls in. That protection doesn't cover the repository you're standing in. This is what happened to each one's install scripts:

| Version | Repository's | Dependency's |
| --- | --- | --- |
| npm 10.9 and 11.21 | Ran | **Ran** |
| npm 12.2 | Ran | Blocked |
| pnpm 10, 11 and 12 | Ran | Blocked |
| Yarn 1.22 | Ran | **Ran** |
| Yarn 4.19 | Ran | Blocked |
| Bun 1.5 | Ran | Blocked |

**The repository can lift the block.** npm, pnpm, Yarn and Bun all keep their list of approved packages, or an "allow all" setting, in files that are committed with the project. When we committed an approval, the dependency's scripts ran on a plain install, with no question. Bun also [allows a built-in list](https://bun.com/docs/pm/lifecycle) of popular npm packages.

These commands stopped both kinds of install script in our test, even with an approval committed:

| Tool | First install |
| --- | --- |
| npm | `npm install --ignore-scripts` |
| pnpm | `pnpm install --ignore-scripts --ignore-pnpmfile` |
| Yarn 1 | `yarn install --ignore-scripts` |
| Yarn 4 | `yarn install --mode=skip-build` |
| Bun | `bun install --ignore-scripts` |

**Read the package manager's own settings files first.** Some of them run code that isn't an install script, so those flags don't stop it. Each of these ran in our test:

- **Yarn 4:** files named by `yarnPath` or `plugins` in `.yarnrc.yml`. With `yarnPath`, even `yarn --version` runs the file. In our survey 17 repositories had one. It's normally a copy of Yarn itself.
- **Yarn 1:** a file named by `yarn-path` in `.yarnrc`.
- **pnpm:** `.pnpmfile.cjs`, unless you add `--ignore-pnpmfile` as above.
- **npm:** a program named by `git=` in `.npmrc`, when a dependency comes from a Git address. npm 12 refused to fetch it until the same file also allowed Git dependencies.

**With npm 12, `npm ls` and `npx` can run the repository's code too.** A project can include a file called `.npm-extension.cjs` or `.npm-extension.mjs` to adjust its dependencies, or name one with `extension-file` in `.npmrc`. In a fresh clone, npm 12.2 ran ours on `npm install`, `npm ls` and `npm outdated`, and when we used `npx` there to run an unrelated package. It didn't ask. `--ignore-scripts` stopped it, as [npm's docs](https://docs.npmjs.com/cli/v12/configuring-npm/npm-extension/) say it should. With `npx`, put the flag before the package name. npm 10.9 and 11.21 ignored the file.

The flags only cover the install. `npm test` or `npm start` still runs the project's code, because that's what you asked for. Some packages also won't work until their build script has run.

### Python, Rust and Go

- **Python:** read `setup.py` and `pyproject.toml` first, and `pdm_build.py` if there is one. Installing our PDM sample with uv ran it. `pip install --only-binary :all: .` didn't help: it still ran the local `setup.py`. To install a project's dependencies without building anything, use `uv sync --no-install-project --no-build`. It stops with an error if a dependency has no ready-built version, or if uv would have to build the project itself to learn what it needs. `pytest` runs `conftest.py`.
- **Rust:** `build.rs`, or the file named by `build =` in `Cargo.toml`, runs on `cargo check` as well as `cargo build`, and so do the build scripts of dependencies. If `.cargo/config.toml` names a `rustc-wrapper`, a program to run in place of the compiler, even `cargo metadata` runs it. Editors use that command to load a Rust project.
- **Go:** building [doesn't run the code by design](https://go.dev/blog/supply-chain). `go test`, `go run` and `go generate` do.
- **C# and C++:** we didn't test these, but Kaspersky's report describes malicious commands in Visual Studio project files that run during a build.

## 5. Open it without trusting it

**VS Code** (1.151, tested in the browser version) opened our sample in Restricted Mode. Nothing ran. After we chose **Trust**, it asked whether to allow automatic tasks. Only after **Allow** did the task run.

That second question says "in all trusted workspaces". When we opened another repository afterwards and trusted it, its task ran straight away. If you've ever clicked Allow, set [`task.allowAutomaticTasks`](https://code.visualstudio.com/docs/debugtest/tasks) back to `off` in your user settings.

**Claude Code** (2.1.337) asked first, named the file with the automatic commands (hooks), and had "No, exit" selected. Nothing ran until we trusted the folder. It then asked separately about the MCP server, a helper program listed in `.mcp.json`.

**`claude -p` asks nothing.** In a folder it had never seen, it ran the repository's hook and started its MCP server, before we had even logged in. Anthropic [documents this](https://code.claude.com/docs/en/permissions#what-runs-before-you-trust-a-folder). For a repository you didn't write, `claude -p --setting-sources user` skipped both in our test. That doesn't stop Claude from reading and acting on instructions in the files.

**Codex:** we didn't test it. [Its docs](https://learn.chatgpt.com/docs/config-file/config-basic) say project settings and hooks load only in folders you trust.

An AI agent also reads the README and code comments, which can contain instructions aimed at it. Restricted Mode turns agents off in VS Code.

## 6. Run it where it can't reach much

The first real run belongs in the same container or virtual machine. Use test accounts, and don't connect it to anything you'd mind losing. A container that can see your home folder protects very little.

Scanners can add a check here. [OSV-Scanner](https://github.com/google/osv-scanner), for example, compares a project's dependencies with a public database of known problems. We didn't test any scanner, and a clean result only means it found nothing.

If you already ran something you now doubt, disconnect the machine. Then, from a different device, change the passwords and revoke the tokens that machine could reach. Deleting the folder doesn't undo what a script has already done.

## How we tested, and what we didn't

- **Test:** Linux, Git 2.47.3, Node 24, Python 3.13, pip 26.2 and 26.3, uv 0.14, Go 1.27, direnv 2.38. Each command got a fresh clone and an empty home folder. The npm-style dependency was a local package. We repeated the npm 12 and pnpm 12 checks with esbuild from the npm registry, and it was blocked too. On December 27 we added the `.npm-extension` tests (npm 10.9.11, 11.21.3 and 12.2.3), npm's `dependencies` script, `pdm_build.py` and Cargo's `build =` setting.
- **Survey:** the 1,000 most-starred repositories linked from the awesome lists we track that weren't archived, all with more than 28,000 stars. We read fixed file names in the main folder only, so scripts deeper in a repository aren't counted. Of the 142 with approval settings, 21 only use an older pnpm setting. Popular projects aren't typical of all of GitHub.
- **Not tested:** submodules, Windows, macOS, desktop VS Code, dev containers, JetBrains IDEs, Cursor, Gradle, Maven, Composer or Bundler. Several of those can run project code too.

Tools change these defaults often. npm 12 only [started blocking dependency scripts](https://github.com/npm/cli/releases/tag/v12.0.0) in July 2026, so check your version with `npm --version`.

Looking for something to evaluate? Browse [lesser-known repositories by topic](/hidden-gems/) or [search the full catalog](/repos/). Being listed there isn't a security review, so the steps above still apply.
