---
title: "Python CLI libraries compared: argparse vs Click vs Typer vs Cyclopts vs Fire"
seo_title: "Python CLI Libraries Tested: Click vs Typer vs argparse"
description: >-
  We built the same command in argparse, Click, Typer, Cyclopts and Python Fire, then gave each
  one the same good and bad input on December 22, 2026. Four of them rejected every wrong value.
  Fire turned version 1.10 into 1.1 and ran the command before reporting a mistyped flag.
meta_description: We built one command in argparse, Click, Typer, Cyclopts and Python Fire, then gave each the same typos. See what broke, install size and startup time.
published_at: 2026-12-22T13:10:00+03:00
updated_at: 2026-12-22T13:10:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Python
  - Repository evaluation
tags:
  - Python
  - CLI
  - Click
  - Typer
keywords:
  - python cli library
  - click vs typer
  - argparse vs click vs typer
  - best python cli library
  - python fire vs click
  - cyclopts
faq:
  - question: Is Typer still built on Click?
    answer: >-
      Not as an installed dependency. Since version 0.26.0 (May 26, 2026) Typer ships its own copy
      of Click's source code, adapted from Click 8.3.1. Installing Typer no longer installs Click,
      and Typer's docs say extracting a Click app or using Click plug-ins and types with Typer is
      no longer supported.
  - question: Is argparse good enough for a Python CLI?
    answer: >-
      Yes, for scripts and small tools. It is in the standard library, it started fastest in our
      test, and it rejected wrong types and choices. Set allow_abbrev=False if you don't want it to
      accept shortened option names such as --replica for --replicas.
  - question: Why does Python Fire change my argument from 1.10 to 1.1?
    answer: >-
      Fire decides an argument's type from the value you type, not from your function signature, so
      1.10 is read as a number. Decorate the function with fire.decorators.SetParseFns(str) to keep
      the first argument as text, or pass the quotes through the shell as '"1.10"'.
  - question: Which Python CLI library starts fastest?
    answer: >-
      In our December 22, 2026 test on Python 3.13.15, a small argparse command took about 27 ms,
      Click 50 ms, Fire 87 ms, Cyclopts 99 ms and Typer 176 ms, including about 13 ms for Python
      itself. Your numbers will differ, and your own imports can easily outweigh the library.
---

**For a script with no dependencies, use argparse. For a tool other people will install, use Click if you want a single small dependency, or Typer if you want to declare options with type hints. Cyclopts does the same job as Typer with a lighter install and support for union types, but it has a much smaller community. Keep Python Fire for commands only you will run.**

To get there we wrote one command five times and ran it with the same input on December 22, 2026. It's a made-up `release` command: a required version, an `--env` limited to three values, an integer `--replicas`, a repeatable `--label` and a `--dry-run` flag. It only prints what it received.

If you've read an older comparison, note that two things have changed this year. Typer no longer installs Click, and Click can now show help text for arguments.

## What each library did with the same input

| Input | argparse | Click | Typer | Cyclopts | Fire |
| --- | --- | --- | --- | --- | --- |
| `1.10` | Text | Text | Text | Text | **Number** |
| `--env qa` | Rejected | Rejected | Rejected | Rejected | **Accepted** |
| `--replicas three` | Rejected | Rejected | Rejected | Rejected | **Accepted** |
| Two `--label`s | Both | Both | Both | Both | **Last only** |
| `--replica 3` | **Accepted** | Rejected | Rejected | Rejected | **Ran first** |
| `--replcas 3` | Rejected | Rejected | Rejected | Rejected | **Ran first** |

- **Version:** Fire passed `1.10` to the function as the number `1.1`.
- **Wrong values:** `qa` isn't an allowed environment and `three` isn't an integer. Fire passed both through.
- **Misspelled options:** argparse read `--replica 3` as `--replicas 3`. "Ran first" means Fire ran the command with the default value, then reported the unknown option.
- **Suggestions:** Click, Typer and Cyclopts pointed to `--replicas` for both misspellings.

Versions: Python 3.13.15, Click 8.5.1, Typer 0.29.5, Cyclopts 5.8.1 and Fire 0.7.1. Every rejection exited with code 2.

Fire's column looks harsh, but most of it is documented design: Fire turns any Python object into a command and [guesses types from the values](https://github.com/google/python-fire/blob/master/docs/guide.md#argument-parsing), ignoring your signature. We gave it the same function as everyone else, with no Fire-specific fixes.

## What each one installs and costs at startup

| Library | Packages installed | Size on disk | Run the command | Show `--help` |
| --- | ---: | ---: | ---: | ---: |
| argparse | 0 | 0 MB | 27 ms | 31 ms |
| Click | 1 | 0.5 MB | 50 ms | 55 ms |
| Fire | 2 | 0.4 MB | 87 ms | 90 ms |
| Cyclopts | 8 | 8.7 MB | 99 ms | 218 ms |
| Typer | 12 | 14.3 MB | 176 ms | 165 ms |

These are medians of 40 runs each on a shared Linux server (Xeon E5-1650 v3). An empty Python script took 13 to 14 ms there. Other jobs were running, so trust the order more than the exact figures; the order was the same in all three passes we made. Size excludes compiled `.pyc` files.

A tenth of a second doesn't matter for a deploy command. It does for something that runs on every shell prompt or inside a loop over a thousand files.

## argparse: no dependencies, one surprise

```python
import argparse


def release(version, env, replicas, label, dry_run):
    """Release a version to an environment."""
    print(f"{version=} {env=} {replicas=} {label=} {dry_run=}")


parser = argparse.ArgumentParser(description=release.__doc__)
parser.add_argument("version", help="Version to release.")
parser.add_argument("--env", choices=["dev", "staging", "prod"], default="dev", help="Target environment.")
parser.add_argument("--replicas", type=int, default=2, help="Number of copies to run.")
parser.add_argument("--label", action="append", default=[], help="Label to attach. Repeatable.")
parser.add_argument("--dry-run", action="store_true", help="Print the plan only.")

if __name__ == "__main__":
    release(**vars(parser.parse_args()))
```

[argparse](https://docs.python.org/3/library/argparse.html) is part of Python, so a single file with this in it runs anywhere Python does. For a command this size it took the same 12 lines of code as Click, not counting blank ones.

**The surprise:** it accepts shortened option names. `--replica 3` worked as `--replicas 3`. That's friendly until you add a second option: when we added `--replicas-max`, the same command failed with "ambiguous option". If scripts will call your tool, create the parser with `allow_abbrev=False`.

**Pick it when** you can't or don't want to install anything. It has no built-in shell completion, and in our view it gets harder to read as you add nested subcommands.

## Click: explicit, and light to install

```python
import click


@click.command()
@click.argument("version", help="Version to release.")
@click.option("--env", type=click.Choice(["dev", "staging", "prod"]), default="dev", help="Target environment.")
@click.option("--replicas", type=int, default=2, help="Number of copies to run.")
@click.option("--label", multiple=True, help="Label to attach. Repeatable.")
@click.option("--dry-run", is_flag=True, help="Print the plan only.")
def release(version, env, replicas, label, dry_run):
    """Release a version to an environment."""
    print(f"{version=} {env=} {replicas=} {label=} {dry_run=}")


if __name__ == "__main__":
    release()
```

[Click](https://github.com/pallets/click) installs one package and caught every mistake we made, with a suggestion for both misspelled options. Its docs cover [loading plugin commands lazily](https://click.palletsprojects.com/en/stable/extending-click/), which helps when a big tool starts slowly.

**What changed:** `help=` on an argument, used above, is new in [Click 8.5.0](https://github.com/pallets/click/releases/tag/8.5.0) (August 2026). On older versions that line fails. The same release added PowerShell completion next to Bash, Zsh and Fish.

**The cost:** every option is named twice, once in the decorator and once in the function. Forget the second one and `--help` still works, but running the command raises a `TypeError`.

**Pick it when** you want explicit control and few dependencies. If you use Click's internals, read the [changelog](https://github.com/pallets/click/blob/main/CHANGES.md) first: the unreleased 9.0 removes the old parser and `BaseCommand`.

## Typer: type hints, no longer a layer over Click

```python
from typing import Annotated, Literal

import typer


def release(
    version: Annotated[str, typer.Argument(help="Version to release.")],
    env: Annotated[Literal["dev", "staging", "prod"], typer.Option(help="Target environment.")] = "dev",
    replicas: Annotated[int, typer.Option(help="Number of copies to run.")] = 2,
    label: Annotated[list[str] | None, typer.Option(help="Label to attach. Repeatable.")] = None,
    dry_run: Annotated[bool, typer.Option("--dry-run", help="Print the plan only.")] = False,
):
    """Release a version to an environment."""
    print(f"{version=} {env=} {replicas=} {label=} {dry_run=}")


if __name__ == "__main__":
    typer.run(release)
```

[Typer](https://github.com/fastapi/typer) reads the function signature, so each option is declared once and your editor knows its type.

**What changed:** many pages, including the Awesome Python README, still describe Typer as "built on Click". That's out of date in two ways.

- Since [0.26.0](https://typer.tiangolo.com/release-notes/) (May 26, 2026), Typer carries its own copy of Click's code. [Its docs](https://typer.tiangolo.com/tutorial/click/) say Click plug-ins, Click types and extracting a Click app are no longer supported. In our Typer environment, `import click` failed. If your project imports Click but only lists Typer, add Click to your dependencies before you upgrade.
- Since 0.29.0 (November 9, 2026), Typer checks values with Pydantic, which is now a required dependency. The release also removed the `click_type` parameter, made some defaults stricter and changed how dates are parsed, so read its notes before you upgrade. Error messages and help text changed too, which can break snapshot tests.

**The cost:** it was the largest install and the slowest to run a command. It accepts `str | None`, but not other unions yet: `int | Literal["default"]` stopped with "Typer currently doesn't support Union types".

**Pick it when** you already use type hints or Pydantic and want the larger community of the two type-hint libraries. On December 22 it had about 20,600 GitHub stars to 1,300 for Cyclopts. That says nothing about quality, but it does affect how easily you'll find answers.

## Cyclopts: Typer's idea with docstrings and unions

```python
from typing import Literal

import cyclopts


def release(
    version: str,
    /,
    *,
    env: Literal["dev", "staging", "prod"] = "dev",
    replicas: int = 2,
    label: list[str] | None = None,
    dry_run: bool = False,
):
    """Release a version to an environment.

    Parameters
    ----------
    version
        Version to release.
    env
        Target environment.
    replicas
        Number of copies to run.
    label
        Label to attach. Repeatable.
    dry_run
        Print the plan only.
    """
    print(f"{version=} {env=} {replicas=} {label=} {dry_run=}")


if __name__ == "__main__":
    cyclopts.run(release)
```

[Cyclopts](https://github.com/BrianPugh/cyclopts) leaves the function as plain Python. Help text comes from the docstring, and it supports the union types Typer refuses. Its author keeps a [point-by-point comparison with Typer](https://cyclopts.readthedocs.io/en/latest/vs_typer/README.html), which is useful but written from one side.

**The surprise:** parameters can be passed by position or by name unless you say otherwise. Our first draft left out the `/`, so our `version` argument took over the built-in `--version` option. The `/` makes it position-only, and the `*` makes the rest options.

**The cost:** showing help took twice as long as running the command. And set your own version with `cyclopts.App(version="2.0")`: in the script above, `--version` printed the version of Cyclopts itself.

**Pick it when** your options need richer types than Typer accepts, or you already write docstrings and don't want to repeat them.

## Python Fire: fast to add, risky to share

```python
import fire


def release(version, env="dev", replicas=2, label=(), dry_run=False):
    """Release a version to an environment.

    Args:
        version: Version to release.
        env: Target environment.
        replicas: Number of copies to run.
        label: Labels to attach, as a list.
        dry_run: Print the plan only.
    """
    print(f"{version=} {env=} {replicas=} {label=} {dry_run=}")


if __name__ == "__main__":
    fire.Fire(release)
```

[Python Fire](https://github.com/google/python-fire) needs an import and one call to turn a function you already have into a command. Two of its behaviors matter if that command changes anything.

**It runs before it checks for unknown flags.** With `--replcas 3`, Fire called our function with the default of 2 replicas, and only then printed `Could not consume arg: --replcas` and exited with code 2. We confirmed it with a version that writes a file: the file was there after the "failed" command. In a real deploy script, that typo would have deployed. The behavior was [reported in 2019](https://github.com/google/python-fire/issues/168) and the issue is still open; a maintainer explained there that it comes from Fire letting you chain calls. The thread links to workarounds, including a decorator that rejects unknown flags. We haven't tested them.

**It guesses types.** `1.10` became `1.1`. An ID such as `1e3` became `1000.0`. You can fix this per function:

```python
from fire import decorators


@decorators.SetParseFns(str, env=str)
def release(version, env="dev", replicas=2):
    ...
```

With that decorator, `1.10` arrived as text.

**Pick it when** you're exploring your own code from a terminal. For anything that writes, deletes or deploys, use one of the other four.

## Which projects are still active?

From the GitHub API and PyPI on December 22, 2026:

| Project | Latest release | Last commit on the default branch | License | Python |
| --- | --- | --- | --- | --- |
| [Click](https://github.com/pallets/click) | 8.5.1, Nov 6, 2026 | Dec 10, 2026 | BSD-3-Clause | 3.10+ |
| [Typer](https://github.com/fastapi/typer) | 0.29.5, Dec 18, 2026 | Dec 19, 2026 | MIT | 3.11+ |
| [Cyclopts](https://github.com/BrianPugh/cyclopts) | 5.8.1, Dec 18, 2026 | Dec 21, 2026 | Apache-2.0 | 3.11+ |
| [Python Fire](https://github.com/google/python-fire) | 0.7.1, Aug 16, 2025 | Aug 16, 2025 | Apache-2.0 | 3.7+ |

None is archived. Fire has gone 16 months without a commit on its default branch. It still ran fine on Python 3.13, but don't wait for the open issue above to be fixed. Typer is still on 0.x versions, and both 0.26.0 and 0.29.0 changed things that can break an app, so pin it.

## How to test your choice

You can test all five without starting a new process. We ran each of these:

- **argparse:** `parser.parse_args(["1.10", "--replicas", "3"])` checks the parsing only; pass `vars(...)` of the result to `release` to run it
- **Click:** `click.testing.CliRunner().invoke(release, [...])`
- **Typer:** `typer.testing.CliRunner().invoke(app, [...])`, where `app` is a `typer.Typer()` with the command added
- **Cyclopts:** `app([...], result_action="return_value")`, where `app` is a `cyclopts.App()`
- **Fire:** `fire.Fire(release, command=[...])`

Before you commit, copy the example closest to your tool, change it to your real options, and try the six inputs from the first table. A misspelled option is the one people forget to test.

## Limits of this comparison

This was one small command on Linux. We didn't test nested subcommands, shell completion, Windows or large plugin systems. What we say about completion and plugins comes from each project's docs. Timing on your machine will be different.

For more options, see the [Awesome Python list](/lists/awesome-python/), which has a CLI development section, or [Awesome CLI Apps](/lists/awesome-cli-apps/) for finished tools to learn from. Our guide to [shortlisting GitHub repositories](/blog/how-to-shortlist-github-repositories/) has a worksheet for recording what you checked. Choosing a library for documents instead? We ran [seven Python PDF libraries](/blog/python-pdf-library-comparison/) on the same files.
