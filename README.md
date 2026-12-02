# Talos

![Talos logo](talos/web/talos.png)

[![ci](https://github.com/juw12/talos/actions/workflows/ci.yml/badge.svg)](https://github.com/juw12/talos/actions/workflows/ci.yml)
![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)
![no dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
[![MIT](https://img.shields.io/badge/licence-MIT-lightgrey)](LICENSE)

**One AI agent for your computer that does what OpenCode and Hermes Agent do, in one place, and
tells you how it checked its own work.**

You type a task. Talos reads and writes files, runs commands, searches the web and your own
notes, and answers. It works with any model: a free local one (Ollama, LM Studio) or a paid one
(OpenAI, Anthropic, OpenRouter, Google and others). It needs only Python. Nothing else to install.

Try it now, with no model and no key. You need Python 3.9 or newer and git:

```
git clone https://github.com/juw12/talos
cd talos
python -m talos demo
```

This is what the demo prints (a scripted stand-in model, no network; folder names shortened):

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

**The `Proof:` line is the point.** Every run that changed files ends with one of four words:
*checked* (it ran something after the change and it passed), *re-read only*, *unverified* or
*check failed*.

![The Talos app window after the same run](docs/app.png)

The app window, `python -m talos app` (picture taken at version 0.1.0). The site shows the same
run: <https://juw12.github.io/talos/>

**Contents:** [Start](#start) · [Apps for Windows, Mac, Android and iPhone](#get-it-on-your-device) ·
[What it does](#what-it-does) · [Your notes, projects and skills](#your-notes-projects-and-skills) ·
[What was checked](#what-was-checked) · [Limits](#limits) · [Folders](#folders) ·
[Versions](CHANGELOG.md) · [Security](SECURITY.md)

## Start

1. **Get it.** With [Python](https://www.python.org/downloads/) 3.9 or newer on the PC:
   `git clone https://github.com/juw12/talos` and open a terminal in the folder (no git: download
   the folder as a zip from GitHub's green **Code** button). Or
   install it as a command: `pip install git+https://github.com/juw12/talos`, then write `talos`
   where this page writes `python -m talos`.
   No Python on a Windows PC: download
   [`talos.exe`](https://github.com/juw12/talos/releases/latest/download/talos.exe), Talos as one file
   with Python inside, and write `talos.exe` where this page writes `python -m talos`. It is not
   code-signed; each build is started and runs the demo on a Windows machine of GitHub, with Python
   taken off its PATH, before it is published, and no real PC has run it yet. A command that a model
   writes as `python ...` still needs a Python on the PC.
2. **See it work.** `python -m talos demo` (the run above, no model needed).
3. **Find your models.** `python -m talos doctor` shows which models and tools it found on your PC.
   With [Ollama](https://ollama.com) running, Talos finds its models by itself.
4. **Give it a real task**, with one of:
   - a local model: `python -m talos run "make a script that renames my photos by date" --yes`
   - no model and no key: `python -m talos -m glow/auto` uses the free AI services built into
     [Glow](https://juw12.github.io/projects/glow/) (no account). It is slow, about one model answer
     a minute, and your prompt goes to those services. See [Limits](#limits).
   - a paid model: `python -m talos auth set openai YOUR_KEY`, then
     `python -m talos -m openai/gpt-4o-mini`.

| You want | Do this |
|---|---|
| Try it now, no model needed | `python -m talos demo` |
| The app window | `python -m talos install-shortcut`, then click **Talos**: on the Desktop or in the Start menu (Windows), in Launchpad or Spotlight (Mac, it is `Talos.app` in your own Applications folder), in the menu (Linux). Or just `python -m talos app` |
| The terminal | `python -m talos` |
| One task, then exit | `python -m talos run "make a script that renames my photos by date" --yes` |

## Get it on your device

These apps are windows onto the Talos site and Talos Relay. They do not hold the agent: the agent
is the Python program of [Start](#start), and that is the way to a first run. Use an app when you
want Talos' chats on a phone, or the site in a window of its own.

- **Windows:** [`Talos-Windows-Setup.exe`](https://github.com/juw12/talos/releases/download/desktop/Talos-Windows-Setup.exe) (no admin needed; if Windows says it protected your PC, choose *More info → Run anyway*), or without installing [`Talos-Windows-Portable.zip`](https://github.com/juw12/talos/releases/download/desktop/Talos-Windows-Portable.zip).
- **Mac:** [`Talos-macOS-AppleSilicon.dmg`](https://github.com/juw12/talos/releases/download/desktop/Talos-macOS-AppleSilicon.dmg) (M1 and newer) or [`Talos-macOS-Intel.dmg`](https://github.com/juw12/talos/releases/download/desktop/Talos-macOS-Intel.dmg). The first time, macOS blocks it because it is not notarized: **System Settings → Privacy & Security → Open Anyway**.
- **Android:** [`Talos-android.apk`](https://github.com/juw12/talos/releases/download/android/Talos-android.apk): open the file on the phone and allow your browser to install apps once. It opens Talos Relay: the Talos chats of your computers.
- **iPhone:** open https://talos-relay.pages.dev/ in Safari, tap Share, then **Add to Home Screen**.

The Windows and Mac apps open the Talos site in a window of its own, the Android app opens Talos Relay ([`desktop/`](desktop/README.md), [`android/`](android/README.md)); each changes with its page. Talos itself is the Python program (`python -m talos`, see [Start](#start)), not these apps. Each build is opened on GitHub's machines before it is published: on Windows and on a Mac the page loads, the app starts and can store data; on an Android emulator it installs, opens and stays up. They are not code-signed or notarised, and no real phone or PC has run them yet.

The name: Talos was the bronze guard of Crete in Greek myth, a machine built to work without
rest. Bronze is an alloy of two metals, as this is one tool made from two. (Not related to Talos
Linux or Cisco Talos.)

## What it does

**Proof, which neither OpenCode nor Hermes Agent has.** Every run that changed files ends with one
honest line (the `Proof:` line above), so you know whether the work was checked before you trust it.

**OpenCode's features** (37 features built in, 3 through a bridge, 2 missing): terminal chat,
one-shot runs, the same tools (read, write, edit, patch, bash, grep, glob, web), plan and build
agents, your own agents and commands, permissions, undo and redo, sessions, sharing, MCP servers,
language servers, a server with an API, the editor protocol (ACP), GitHub and GitLab jobs.

**Hermes Agent's features** (30 built in, 5 through a bridge, 2 untested, 2 missing): memory
that lasts between chats, skills it writes for itself after long tasks, scheduled jobs, search in
past chats, helper agents, a gateway for Telegram, Discord, Slack and other chat apps, running
commands in Docker or over SSH, voice out, image generation.

**Its own** (24 features that neither has). Five of them:

- **Any model can use tools.** Models with no tool calling get the tools as plain text. Talos
  switches by itself.
- **Small local models work.** Talos reads the model's window size and sends a short prompt that
  fits. If a small model only shows code instead of doing the work, Talos asks it once to act.
  A tool call it cannot read is sent back with the reason instead of ending the run.
- **A guard.** Skills, memory, rule files and MCP tool descriptions are scanned for hidden
  instructions before the model sees them. A flagged skill is held back until you trust it.
- **Spare models.** `"fallback_model": "glow/auto"` in `talos.json`: when your model does not
  answer (no network to it, a bad key, a server that is down, a free limit that is used up), the
  spare one finishes the run. A list is tried in its order.
- **Talos Relay: your phone.** `python -m talos relay pair` shows a QR code; scan it and the page
  https://talos-relay.pages.dev lists Talos' chats on this computer: start one, watch the steps,
  answer its questions, stop it, pick the model. What crosses the relay is sealed with a key that
  is only in the QR code and on the computer. It also runs on your own Wi-Fi with nothing on the
  internet (`relay mode local`), and the page can chat with a free model with no computer at all.
  All of it: [docs/relay.md](docs/relay.md).

The other features of its own (budgets, free AI with no key, engines, tune, your notes and
projects, one setup for all your agents): [docs/features.md](docs/features.md). The full table, one
row per feature with the test that covers it: [PARITY.md](PARITY.md).

## Your notes, projects and skills

Talos finds an Obsidian vault or Cairn folder by itself. To name folders yourself, put this in
`~/.talos/talos.json`:

```json
{
  "model": "ollama/gemma3:12b",
  "notes": ["D:/Notes"],
  "projects": {"folders": ["D:/Projects"], "owners": ["your-github-name"]},
  "skill_paths": ["D:/Shared skills"],
  "skill_hide": ["work-*"]
}
```

Projects come from the `gh` program (sign in once with `gh auth login`). The list is kept for six
hours in `~/.talos/projects.json`. Notes are read where they are and are sent only to the model
you chose, and only the parts the agent looks up.

## What was checked

- The suite has 149 tests. CI runs them, the demo and the install on Windows, Linux and macOS, each
  with Python 3.13 and 3.9 (six jobs), on every change; the badge at the top shows the last run.
- The features table says for each feature which test covers it: [PARITY.md](PARITY.md).
- Real runs, not only tests: a small free local model, a real job through OpenCode on a Mac, and a
  second model that read the Mac fixes and did not write them.
- Each Windows, Mac and Android build is opened on GitHub's machines before it is published.

Every run, with its date and its numbers: [docs/checked.md](docs/checked.md).

## Limits

- The chat gateways (Telegram, Discord, Slack and others) were tested only against local fake
  servers, never against the real services. Email and IRC are untested.
- Docker and SSH backends are tested with stand-in programs, not real containers or hosts.
- The free AI (`glow/...`) depends on services that change their limits without notice; in
  practice it was one small model, slowly.
- Talos Relay and the Android app were never used on a real phone, and never on iOS.
- The Windows and Mac apps are not code-signed or notarised.
- A very small model (1 GB) follows instructions poorly. Use a 7 GB+ local model or a paid model
  for real work.
- Missing: OpenCode's terminal themes and its IDE extension; Hermes' voice input and its
  reinforcement-learning tools. Listed in [PARITY.md](PARITY.md).
- This is version 0.2.2 of a young project. Expect rough edges.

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

Versions: [CHANGELOG.md](CHANGELOG.md). A security hole: [SECURITY.md](SECURITY.md).

MIT licence. Made by Juwen Lie.
