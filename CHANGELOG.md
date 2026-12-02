# Versions

## 0.2.5 (2 Dec 2026)

The `Proof:` line names the program that ran, not its folder.

Fixed
- The `Proof:` line showed the first 70 characters of each check. With a Python in a long folder that was
  the folder and nothing else: `"C:\Users\me\AppData\Local\Programs\Python\Python313\python.exe`, cut
  before `area.py`, the part that says what was checked. The line now shows the program by its name
  (`python area.py`, in the exe `talos --python area.py`), and a check that is still too long ends in
  `...`. The record of the run (`talos run --json`, the session) keeps the whole command.
- So `talos demo` now prints the line the README shows, and a test holds the two together.

Checked
- `talos.exe` 0.2.4 on the real PC (Windows 10 Pro, empty data folder, an OpenCode config that turns
  `build` off, no Python on PATH): the demo ends with *Proof: checked*. Details in `docs/checked.md`.

Project
- 157 tests (0.2.4 had 156).

## 0.2.4 (2 Dec 2026)

A fault found on a real PC: with an OpenCode setup that turns the `build` agent off, every run ended
with an error.

Fixed
- An OpenCode config can turn an agent off (`"disable": true`). Some company setups do that for
  `build`, `plan`, `general` and `explore` and allow only their own agents. Talos read that, found no
  `build` to work as, and every run ended with `KeyError: 'build'`, the demo included. Now a run uses
  Talos's own build agent and says so in one line, with the setting that stops the note. An agent of
  that setup still runs when it is named (`--agent NAME`).
- The same for helpers: with `general` turned off, the `task` tool could not start one. It now starts
  Talos's own helper.
- `talos demo` is the same on every PC. It no longer reads the OpenCode or Hermes setup of the PC and
  uses Talos's own four agents, so no model, permission or agent of that setup can reach it.

Checked
- `talos.exe` 0.2.3 on the real PC (Windows 10 Pro), started with an empty data folder: `--version`,
  `doctor` (**python in commands**: the Python inside talos.exe, also with the Store shortcut for
  `python.exe` on PATH), a script, `-c` and `-m` worked; the demo did not, for the reason above. The
  run of 0.2.2 on that PC had passed because its own Talos config turned `build` back on.
- Each build of `talos.exe` now runs the demo a second time on GitHub's machine, beside an OpenCode
  config that turns `build` and `general` off.

Project
- 156 tests (0.2.3 had 154).

## 0.2.3 (2 Dec 2026)

`talos.exe` on a PC with no Python: a command written as `python ...` now runs.

Added
- In `talos.exe`, on a PC where no Python is on PATH, the commands `python` and `python3` start the
  Python inside the exe. A model writes `python area.py` or `python -m unittest` whatever the PC has;
  until now such a command ended with "not found" there. A Python that is installed stays in charge.
  The Store shortcut that Windows calls `python.exe` on a PC with no Python is not taken for one.
- `talos --python` also runs `-c "code"`, `-m module` (the standard library and the modules of the
  working folder) and `-V`. What it cannot do it says in one line: there is no prompt and no `pip`.
- `talos doctor` has a row **python in commands**: which Python a command starts. In the exe it runs
  `python -c "print(6 * 7)"` through the shell and shows whether 42 came back.

Checked
- `talos.exe` 0.2.2 on a real PC (Windows 10 Pro, every folder with a Python taken off PATH):
  `--version`, the demo (*Proof: checked*) and a script with standard modules. The build of this
  version is started the same way on GitHub's machine, with the new row of `talos doctor`.

Changed
- README: the demo and the `Proof:` line are explained once, the part about the apps is shorter (the
  detail is in `docs/checked.md`), and the picture of the app window is new: it now shows the Proof line.

Project
- 154 tests (0.2.2 had 150).

## 0.2.2 (2 Dec 2026)

Talos on a busy PC: next to other Talos processes, and next to an Ollama that is slow to answer.

Added
- `talos doctor` has a row **Ollama**: how many local models it found, or why it found none. An Ollama
  that runs but does not send its list of models is named as that. Until now this looked like "no Ollama".

Fixed
- Local models came and went. Ollama's list of models was slow on a PC whose processor was fully used
  while three other programs asked the same Ollama: 16 to 80 s, or an error, where it takes 0.1 s when
  nobody else asks. Talos waits 2 s. It now keeps the last list Ollama sent and shows that one while
  Ollama runs and its list does not come. A model named in full (`ollama/<name>`) never needed the list.
- A run on a small model ended with no answer: asked to check its change, the model sent nothing, and
  that empty reply replaced the answer it had given. The answer is kept.
- A command that fails in another folder than the working folder now says so in its result. A small model
  had named the notes folder from its prompt as the folder to run in, read "No such file", and told the
  user the file was missing. `grep`, `glob` and `list` say so too, where they said "No matches".
- A file that is not where the model looked, but is in the working folder under the same name, is
  pointed at: `use filePath "calc.py"`. A small model put a folder from its prompt in front of the name,
  was told "outside the project folder", and never came back to the file.
- A small model that says what it will do next and stops ("Let's edit `calc.py` with this
  correction.") is asked once to do it. Before, that sentence was the answer and nothing was changed.
- The short prompt for a small window names one folder, the working folder, and names it last. It
  used to end with where the user's notes are, and a small model looked for the task's files there.
  To keep that prompt under 60% of a 4096-token window, it takes 2,000 characters of a rules file (2,400).
- `database is locked`: 6 of 95 batch runs ended this way when several Talos processes used one
  `talos.db`. The file now uses a write-ahead log, so a process that is reading no longer stops another
  one's write, and a write waits up to 60 s for another writer.

Measured
- `talos tune` (three jobs) on two small Ollama models, on a laptop with no graphics card they can use
  (Core Ultra 7 258V, processor only, other work running). 0.2.1, one run: gemma3:1b 1 of 3,
  qwen2.5:3b 1 of 3. 0.2.2, two runs: gemma3:1b 2 of 3 both times, qwen2.5:3b 3 of 3 and 2 of 3.
  "Makes a file" went from 0 of 2 to 4 of 4. "Fixes a failing test" went from 0 of 2 to 1 of 4: a
  model of this size still names the wrong lines to change more often than not.

Project
- 150 tests (0.2.1 had 145).

## 0.2.1 (2 Dec 2026)

Talos for a Windows PC with no Python.

Added
- `talos.exe`: Talos for Windows as one file with Python and its standard library inside, attached to
  the release. Before it is attached, GitHub's Windows machine takes Python off its PATH, starts the
  exe, runs the demo with it and lets it run a script.
- `talos --python script.py`: runs a script the way `python script.py` does. The exe starts the scripts
  of a run this way (the demo, `execute_code`, `talos tune`), because a PC that has only `talos.exe`
  has no `python.exe`. A command that a model writes as `python ...` still needs a Python on that PC.

Fixed
- The first build of `talos.exe` (for 0.2.0) did not find the `talos` package and was never published;
  0.2.0 has no `talos.exe`.

Project
- A change to the release build is now built and started on its pull request, before a tag exists.
- 145 tests (0.2.0 had 143).

## 0.2.0 (2 Dec 2026)

Everything since the first version, eleven days of use on Windows and a Mac.

Added
- Apps: an installer and a portable zip for Windows, a `.dmg` for Apple Silicon and for Intel Macs, an
  Android app, and the site as a home-screen app on iPhone. Each build is opened on GitHub's machines
  before it is published.
- Talos Relay: Talos' chats on your phone (`talos relay pair`), sealed end to end; several computers on
  one phone; a model picker; **This phone (no computer)**; and `relay mode local` for your own Wi-Fi with
  nothing on the internet. See [docs/relay.md](docs/relay.md).
- Free AI with no key (`glow/auto`), and spare models: `fallback_model` takes one model or a list.
- `talos run --events`: each step as one line of JSON, for a phone page or an editor.
- `talos auth login openrouter`: sign in through the browser, no key to copy.
- The site, <https://juw12.github.io/talos/>, held to the program by a test.

Fixed
- Proof: a check that starts with `cd` is counted as a check.
- A tool call written inside a code fence, or with a stray tag, is read instead of ending the run.
- `talos tune` on Windows: a job folder held by an MCP server no longer ends the measurement.
- The first run on a Mac: HTTPS on a python.org Python, a User-Agent on model calls, readable errors,
  engines found off PATH and run in the project folder, `Talos.app`.
- The app stays quick while the model is busy, and a second double-click reuses the running app.
- `talos run --json` on Windows: a sign outside the code page (such as ≤) no longer ends the run.

Project
- Third-party GitHub Actions are pinned to commits and the CI token is read-only by default.
- `SECURITY.md`, this file, and a README whose numbers are held by `tests/test_readme.py`.
- 143 tests (0.1.0 had 80).

## 0.1.0 (21 Nov 2026)

The first version: the features of OpenCode and Hermes Agent in one program, the proof line, tools for
models with no tool calling, the guard, budgets, engines, tune. Python standard library only.
