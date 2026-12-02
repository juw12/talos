# Talos

<img src="talos/web/talos.png" alt="Talos logo" width="96">

[![ci](https://github.com/juw12/talos/actions/workflows/ci.yml/badge.svg)](https://github.com/juw12/talos/actions/workflows/ci.yml)
![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)
![no dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
[![MIT](https://img.shields.io/badge/licence-MIT-lightgrey)](LICENSE)

**One AI agent for your computer that does what OpenCode and Hermes Agent do, in one place, and
tells you how it checked its own work: every run that changed files ends with a `Proof:` line,
which neither of them prints.**

You type a task. Talos reads and writes files, runs commands, searches the web and your own
notes, and answers. It works with any model, free or paid, and needs only Python.

Try it now, with no model and no key. One line (Python 3.9 or newer and git, or `talos.exe`):

| Your computer | Type |
|---|---|
| Windows (PowerShell) | `git clone https://github.com/juw12/talos; cd talos; python -m talos demo` |
| Mac, Linux | `git clone https://github.com/juw12/talos && cd talos && python3 -m talos demo` |
| Windows with no Python | Download [`talos.exe`](https://github.com/juw12/talos/releases/latest/download/talos.exe), open a terminal in its folder: `.\talos.exe demo` |

In the Command Prompt (cmd.exe) take the Mac line with `python`. No git: [docs/install.md](docs/install.md).

It prints this. The model is a script, so the run is the same on every computer; the file, the
failed check, the fix and the passing check are real (folder names shortened):

```text
> Write area.py with a circle_area function and prove it works.

  > write area.py
    Created ~/demo/area.py (7 lines).
  > bash python area.py
    Traceback (most recent call last):
  > edit area.py
    Edited ~/demo/area.py.
  > bash python area.py
    area ok
area.py now computes the area correctly. The first run failed its own check (it returned 6.28), I fixed the formula, and the second run printed 'area ok'.
Proof: checked (1 file(s) changed; `python area.py` exit 0)

Undo: took the turn back, area.py exists now: False (1 change(s) restored)
```

**The `Proof:` line is the point.** It says one of four words: *checked* (it ran something after
the change and it passed), *re-read only*, *unverified* or *check failed*. The `Undo:` line is
the demo taking its own change back.

![The Talos app window after the same run](docs/app.png)

The same run in the app window. It is also on the site: <https://juw12.github.io/talos/>

**Contents**

- [Start](#start): the next two steps, the model, the app window
- [Apps for Windows, Mac, Android and iPhone](#get-it-on-your-device)
- [What it does](#what-it-does)
- [What was checked](#what-was-checked) and its [Limits](#limits)
- [Folders](#folders), [Versions](CHANGELOG.md), [Security](SECURITY.md), [Help](#help)

## Start

Step 1 was [the line at the top](#talos): get it and see it work. The next two, one line each
(`talos.exe` is Talos as one file with Python inside):

| Step | Windows | Mac, Linux | Windows with no Python |
|---|---|---|---|
| 2. Find your models | `python -m talos doctor` | `python3 -m talos doctor` | `.\talos.exe doctor` |
| 3. Give it a real task, with a free model | `python -m talos -m glow/auto run "your task" --yes` | `python3 -m talos -m glow/auto run "your task" --yes` | `.\talos.exe -m glow/auto run "your task" --yes` |

A task to begin with: `"make a script that renames my photos by date"`. `--yes` allows everything
without asking: it writes files and runs commands.

The model is the word after `-m`:

| Model | After `-m` | Before the first run | Know this |
|---|---|---|---|
| Free, no account | `glow/auto` | Nothing | Slow: a task of three steps took 2 minutes. Your prompt goes to the free AI services of [Glow](https://juw12.github.io/projects/glow/), and they can refuse ([Limits](#limits)) |
| Free, on your PC | `ollama/qwen2.5:3b` | Install [Ollama](https://ollama.com), then `ollama pull qwen2.5:3b` | A 2 GB download. The same task took 5 minutes on a laptop's processor |
| Paid | `openai/gpt-4o-mini` | `python -m talos auth set openai YOUR_KEY` | The same form for Anthropic, OpenRouter, Google and others |

After that:

| You want | Type |
|---|---|
| A chat in the terminal | `python -m talos` |
| The app window on this computer | `python -m talos app` |
| A **Talos** icon to click (Desktop, Start menu, Launchpad, Linux menu) | `python -m talos install-shortcut` |

Every way to get it, and what is inside `talos.exe`: [docs/install.md](docs/install.md).

## Get it on your device

These apps do not hold the agent. They are windows onto the Talos site and onto Talos Relay
(Talos' chats on a phone). The agent is the program of [Start](#start).

| Device | Get | The first start |
|---|---|---|
| **Windows** | [`Talos-Windows-Setup.exe`](https://github.com/juw12/talos/releases/download/desktop/Talos-Windows-Setup.exe), or without installing [`Talos-Windows-Portable.zip`](https://github.com/juw12/talos/releases/download/desktop/Talos-Windows-Portable.zip) | No admin needed. If Windows says it protected your PC: *More info → Run anyway* |
| **Mac** | [`Talos-macOS-AppleSilicon.dmg`](https://github.com/juw12/talos/releases/download/desktop/Talos-macOS-AppleSilicon.dmg) (M1 and newer) or [`Talos-macOS-Intel.dmg`](https://github.com/juw12/talos/releases/download/desktop/Talos-macOS-Intel.dmg) | macOS blocks it once: **System Settings → Privacy & Security → Open Anyway** |
| **Android** | [`Talos-android.apk`](https://github.com/juw12/talos/releases/download/android/Talos-android.apk) | Open the file on the phone and allow your browser to install apps once |
| **iPhone** | Open https://talos-relay.pages.dev/ in Safari | Tap Share, then **Add to Home Screen** |

How they are built: [`desktop/`](desktop/README.md), [`android/`](android/README.md). How far
they were tested: [Limits](#limits).

## What it does

| | |
|---|---|
| **Proof** | The `Proof:` line at the end of every run that changed files |
| **OpenCode's features** (37 features built in, 3 through a bridge, 2 missing) | Terminal chat, the same tools, plan and build agents, undo and redo, MCP servers, a server with an API, and more |
| **Hermes Agent's features** (30 built in, 5 through a bridge, 2 untested, 2 missing) | Memory between chats, skills it writes for itself, scheduled jobs, a gateway for Telegram, Discord and Slack, and more |
| **Its own** (24 features that neither has) | Six of them are below. In words: [docs/features.md](docs/features.md) |

| Its own | In one line |
|---|---|
| Any model can use tools | A model with no tool calling gets the tools as plain text. Talos switches by itself |
| Small local models work | It sends a short prompt that fits the model's window, and asks a model that only shows code once to act |
| A guard | Skills, memory, rule files and MCP tool descriptions are scanned for hidden instructions before the model sees them |
| Spare models | When your model does not answer, the next one in `fallback_model` finishes the run |
| Your notes and projects | It searches an Obsidian vault or Cairn folder where it is, and lists your GitHub and local projects ([set the folders](docs/features.md#your-notes-projects-and-skills)) |
| Talos Relay: your phone | `python -m talos relay pair` shows a QR code. Scan it to start, watch, answer and stop Talos' chats from the phone ([docs/relay.md](docs/relay.md)) |

One row for each feature, with the test that covers it: [PARITY.md](PARITY.md).

## What was checked

- The suite has 163 tests. CI runs them, the demo and the install on Windows, Linux and macOS, each
  with Python 3.13 and 3.9 (six jobs), on every change; the badge at the top shows the last run.
- This page is held to the program: `tests/test_readme.py` fails when a feature count, the number
  of tests, the version or a link here is wrong, and `tests/test_cli.py` when the program's
  `Proof:` line is not the one printed above.
- Real runs, not only tests: the Windows lines of steps 1 to 3 on a Windows 10 PC (step 3 with
  both free models), a real job through OpenCode on a Mac, and a second model that read the Mac
  fixes and did not write them. The Mac and Linux lines were not typed by hand: CI runs the demo
  there.
- Every build of `talos.exe` and of the Windows, Mac and Android apps is opened on GitHub's
  machines before it is published.

Every run, with its date and its numbers: [docs/checked.md](docs/checked.md).

## Limits

- The chat gateways (Telegram, Discord, Slack and others) were tested only against local fake
  servers, never against the real services. Email and IRC are untested.
- Docker and SSH backends are tested with stand-in programs, not real containers or hosts.
- The free AI (`glow/...`) depends on services that change their limits without notice; in
  practice it was one small model, slowly. On a PC with many skills and notes it refused once:
  the prompt was too long for the only service that had room.
- Nothing is code-signed or notarised: not `talos.exe`, not the Windows and Mac apps.
- No real PC or phone has run the Windows, Mac and Android apps. Talos Relay ran only in a
  browser at phone size, and nothing was tried on iOS. `talos.exe` has run on one real PC.
- Small local models are slow and uneven. One task of three steps, on one laptop's processor:
  qwen2.5:3b (2 GB) took 5 minutes and gemma3:12b (8 GB) 9 minutes, and before version 0.2.7
  Talos could not read the tool calls gemma3:12b wrote. A 1 GB model follows instructions
  poorly. `python -m talos tune` measures yours.
- No run with a real key of OpenAI, Anthropic or Google is on record. The real runs used local
  models, the free services and one company gateway that speaks OpenAI's protocol.
- Missing: OpenCode's terminal themes and its IDE extension; Hermes' voice input and its
  reinforcement-learning tools. Listed in [PARITY.md](PARITY.md).
- This is version 0.2.7 of a young project. Expect rough edges.

The whole list, with what was measured: [docs/checked.md](docs/checked.md#what-is-not-checked-and-limits).

## Folders

| Folder | What is in it |
|---|---|
| `talos/` | The program. `cli.py` is the entry, `agent.py` the loop, `tools.py` the tools |
| `talos/web/` | The app window (one HTML file, no internet needed) |
| `tests/` | The tests. Run: `python -m unittest discover -s tests -t .` |
| `packaging/` | Builds the one-file Windows program for releases |
| `relay/` | Talos Relay: the phone page (`site/`) and the relay (`functions/`, `schema.sql`) for Cloudflare Pages |
| `docs/` | The site. `tests/test_site.py` holds it to what the program does |
| `desktop/`, `android/` | The Windows, Mac and Android apps and their build scripts |

## Help

A question or a fault: [open an issue](https://github.com/juw12/talos/issues). A security hole: [SECURITY.md](SECURITY.md).

The name: Talos was the bronze guard of Crete in Greek myth, a machine built to work without
rest. Bronze is an alloy of two metals, as this is one tool made from two. (Not related to Talos
Linux or Cisco Talos.)

MIT licence. Made by Juwen Lie.
