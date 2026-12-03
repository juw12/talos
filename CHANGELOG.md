# Versions

## 0.2.8 (3 Dec 2026)

An editor is told which tool call a result and a question belong to.

Fixed
- `talos acp` gave a tool call a name when it started and then left that name off its result and
  off the question "may this run?". The Agent Client Protocol requires the name (`toolCallId`) on
  both. Checked against the protocol's own schema (version 1), 3 of the 11 messages of a small run
  did not fit. Each call now has one name, for example `acp_1_call_1`, on its start, on its result
  and on the question. After the fix all 11 fit.
- The start of a call and the question now say what kind of call it is (read, edit, search,
  execute, fetch, think or other) and carry its arguments. CodeCompanion.nvim showed every call of
  Talos as "Other"; it now shows "Edit" and "Execute", and its auto mode can tell an edit from a
  command.
- `initialize` answered with whatever protocol version the editor asked for. It now answers 1, the
  version Talos speaks.
- A file linked in the prompt (`resource_link`) was dropped. Its name and address now reach the
  model, and so does text an editor sends along with the prompt (`resource`).

Measured
- The first run in a real editor: Neovim 0.12.7 with CodeCompanion.nvim on Windows 10, the scripted
  stand-in model. The editor connected, the write waited for Accept, the file was written and the
  chat ended with *Proof: checked*. How to set it up and the runs are in
  [docs/install.md](docs/install.md#in-an-editor) and [docs/checked.md](docs/checked.md).

Project
- 163 tests (the same number: the test for `talos acp` now checks all of the above).

## 0.2.7 (2 Dec 2026)

A model that writes its tool call the way a program calls a function.

Fixed
- Talos did not read a tool call written as code. On a real task gemma3:12b (Ollama, 8.2 GB, no tool
  calling of its own) answered with `write(filePath="hello.py", content="print(12*12)")` in a block
  marked `tool`, was asked once to use its tools, wrote the same again, and the run ended after 248 s
  with no file. A block marked `tool` that holds only calls of that form, each value named and written
  out (text, a number, true, false), is now read as those tool calls. The text is read, never run. A
  block marked `python`, a value that would have to be worked out, an argument with no name or
  anything that is not a call stays text, as before.

Measured
- The same task, model and PC after the fix (processor only, other work running, one run): the file
  was written and run, the answer was 144 and the run ended with
  *Proof: checked (1 file(s) changed; `python hello.py` exit 0)*, in 542 s.
- The lines of the README and of [docs/install.md](docs/install.md) were typed on a Windows 10 PC, among them
  `curl.exe -LO https://github.com/juw12/talos/releases/latest/download/talos.exe; .\talos.exe demo`
  in Windows PowerShell 5.1 (19 s with the download of 13 MB). The runs are in
  [docs/checked.md](docs/checked.md).

Project
- 163 tests (0.2.6 had 161).
- The README gives the first line once for PowerShell and once for Mac and Linux, and the other
  ways to get Talos moved to [docs/install.md](docs/install.md).

## 0.2.6 (2 Dec 2026)

A provider that answers in the model's place, and small models that change a file they have not read.

Fixed
- A run ended as finished when the provider had refused the request. A company gateway answered two
  unattended runs, 30 and 17 steps in, with a 35-character notice (your message was blocked under the
  content safety policy) one second after a tool result with source code in it. The notice came as an
  ordinary reply, so Talos took it for the model's answer. Such a reply (a short text that says so, or
  the finish reason `content_filter`) now ends the run as **blocked by the provider's content filter**.
  The answer quotes the notice, names the newest part that was sent (for example "the result of the
  bash tool (10,385 characters)") and the session that keeps the work. Talos does not send the request
  again: it would be refused again, and each refusal is on the provider's record.
- A small model changed a file it had not read. With a small window, the short files a task names
  (up to 3 files of 1,200 characters, 2,400 in all, inside the working folder) are now shown with the
  task, so the first edit starts from what is there.
- `edit` with text copied without its indentation went through and left the file broken: the new text
  went in with the same missing indentation. The new lines now get the indentation the file has there.
- `edit` with text that is not in the file answered "Read the file again". A file of up to 1,500
  characters is now shown in that answer, since a small model guessed again instead of reading.
- A small model that answers a failed check with "I'll fix it and run the test again." and stops is
  asked once to do it. 0.2.2 asked only when nothing had been changed yet.
- The example call in "you showed code but did not call a tool" named the first file in the task. For
  "test_calc.py fails. Fix calc.py" that was the test, and a model overwrote it. It names the file
  after the verb.

Measured
- `talos tune` on the same laptop as 0.2.2 (Core Ultra 7 258V, processor only, other work running),
  two runs each. gemma3:1b: 2 of 3 both times (0.2.2: the same). qwen2.5:3b: 3 of 3 both times, 141 s
  and 162 s (0.2.2: 3 of 3 and 2 of 3). qwen3.5:4b: 3 of 3 both times, 319 s and 209 s (0.2.2: the
  same score, 416 s and 261 s). "Fixes a failing test" on the two smallest models went from 1 of 4 to
  2 of 4: qwen2.5:3b 2 of 2, gemma3:1b 0 of 2. gemma3:1b now sees the file and names the right one,
  but the call it writes is not valid JSON. Two runs are few: read this as a direction.

Project
- 161 tests (0.2.5 had 157).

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
