# What was checked, and what was not

The short form is in the [README](../README.md#what-was-checked). This page keeps every run with its
date and its numbers. The number of tests grew with the program: 80 on 21 Nov 2026, 93 on 22 Nov 2026,
143 in version 0.2.0, 145 in version 0.2.1, 150 in version 0.2.2,
154 in version 0.2.3, 156 in version 0.2.4, 157 in version 0.2.5, 161 in version 0.2.6, 163 in versions 0.2.7 and 0.2.8. The README's number is held to the real one by `tests/test_readme.py`.

## What was checked

- 21 Nov 2026: the 80 tests of that day passed on the PC where Talos was written (Windows, Python 3.13), in about 4 minutes.
- 22 Nov 2026: on a Mac (macOS, Intel) all 93 tests of that day pass with Python 3.14 and with Python 3.9, in about a
  minute. Two are for Windows only and are skipped there; one more needs Python 3.10.
- The first run on that Mac found five faults, all fixed and each with a test: every HTTPS call
  failed on a fresh python.org Python (it ships no certificates; Talos now loads the system's
  list and still checks every certificate); model calls named no program, so the Cloudflare in
  front of a provider answered 403; such an error was shown as a page of HTML; OpenCode and
  Claude Code were installed but not found, because they are not on the PATH an app gets; and
  a job handed to OpenCode was done in the folder Talos was started in, not the project folder.
- A real job through the engines bridge on that Mac: `talos engine opencode` had OpenCode write
  and run a FizzBuzz file in the project folder, and gave its answer back, in 16 seconds.
- The app's page opens on the Mac (looked at in Chrome), and `install-shortcut` makes a
  `Talos.app` that macOS accepts, with the logo; its launcher was started and Talos answered.
  The window itself was not clicked through there. On a Mac the app gets its own window with
  Chrome, Edge, Chromium or Brave; with Safari only, it opens as a tab.
- That commit was read by a second model (OpenCode, `deepseek-v4.1-flash-free`) that did not
  write it. It found no weakening of the certificate check and asked for four fixes, which are
  in: a redirect from http to https, an unbounded error page, two forms of colour code.
- A real run on a free local model (Ollama `gemma3:1b`, 4096-token window, no tool calling):
  asked for a file `hello.py` that prints 12*12. The model first only showed the code; Talos
  asked it to act; the file was created with the right content. The model did not run the file,
  and Talos reported the result as *unverified*, which is correct.
- On a PC kept busy by other programs, the app's own pages answered in 0.2 s while the model
  was working (13 to 19 s before the fix), and a second double-click on the shortcut reused
  the running app instead of starting another copy.
- The app window opens from the Desktop shortcut on Windows 10 with its own taskbar button and
  the Talos logo (checked by reading the window's icon back and looking at the taskbar).
- CI runs the tests, the demo and the install on Windows, Linux and macOS, each with Python 3.13
  and 3.9: six jobs. On 22 Nov 2026 all six passed. Linux with Python 3.9 runs on Ubuntu 24.04,
  the last of GitHub's Linux images that offers that Python; the other Linux job runs on the newest.

- Each Windows, Mac and Android app build is opened on GitHub's machines before it is published: on
  Windows and on a Mac the page loads, the app starts and can store data; on an Android emulator it
  installs, opens and stays up.
- `talos.exe` (Talos as one file for a Windows PC with no Python): each build is started on GitHub's
  Windows machine with Python taken off its PATH. It prints its version, runs the demo, runs a script
  that uses standard modules, and from 0.2.3 on `talos doctor` must show that a command written as
  `python ...` reached the Python inside the exe.
- 2 Dec 2026, `talos.exe` 0.2.2 on a real PC (Windows 10 Pro 19045, every folder holding `python.exe`,
  `python3.exe` or `py.exe` taken off PATH for the run): `--version` in 1.2 s, the demo in 6.7 s with
  *Proof: checked*, a script with standard modules in 1.1 s. Not covered by that run: Python is
  installed on that PC, only off PATH; the file came through `curl`, so the SmartScreen question that
  follows a download in a browser and a double-click was not seen; no real model was used.
- 2 Dec 2026, `talos.exe` 0.2.3 on the same PC, this time with an empty data folder: `--version`,
  `doctor` (row **python in commands**: the Python inside talos.exe, also with the Store shortcut that
  Windows calls `python.exe` on PATH), a script, `-c` and `-m` worked. The demo ended with
  `KeyError: 'build'`: the OpenCode config on that PC turns the `build` agent off. The run of 0.2.2 had
  passed because that PC's own Talos config turned it back on. Fixed in 0.2.4, with two tests.
- 2 Dec 2026, `talos.exe` 0.2.4 on the same PC, empty data folder, the same OpenCode config: the demo
  ends with *Proof: checked* (3.2 s; 8.0 s with the Store shortcut on PATH), its two checks run as
  `talos.exe --python area.py`, and the other steps are as before. The same limits apply.
- 2 Dec 2026, `talos.exe` 0.2.5 on the same PC, same conditions: the demo ends with
  *Proof: checked (1 file(s) changed; `talos_025 --python area.py` exit 0)* (4.2 s; 11.3 s with the
  Store shortcut on PATH; the file was saved as `talos_025.exe` for the run), so the line names what
  ran. The other steps are as before, and the same limits apply.

- 2 Dec 2026, the lines of the README's Start on that PC (Windows 10, version 0.2.6):
  `git clone https://github.com/juw12/talos; cd talos; python -m talos demo` in Windows PowerShell 5.1
  got the code and ended with *Proof: checked* (9 s); the same line with `&&` did the same in cmd.exe
  (6 s) and is refused by PowerShell 5.1 (*The token '&&' is not a valid statement separator*).
  `talos.exe` 0.2.6, downloaded from the release: `talos.exe demo` is not found by PowerShell,
  `.\talos.exe demo` works there and in cmd.exe; `demo` (7 s) and `doctor` (9 s) passed.
- 2 Dec 2026, a real task on the free model with no account, same PC, an office network, an empty
  data folder: `-m glow/auto run "make a file hello.py that prints 12*12, run it, and tell me what it
  printed" --yes` wrote the file, ran it, answered 144 and ended with *Proof: checked*, in 121 s with
  Python and in 115 s with `talos.exe` 0.2.6. Two of the three model answers waited about 45 s for a
  free service. Python was on PATH for the run of `talos.exe`. With that PC's own data folder (83
  skills, notes) the same line was refused after 23 s: the other services were busy or refused, and the last
  one said the prompt was over its 16,000 characters. Talos said so and named another way.
- 2 Dec 2026, the same task on two local models of Ollama, same PC, empty data folder, processor
  only, other work running: `-m ollama/qwen2.5:3b` (1.9 GB) wrote the file, ran it and ended with
  *Proof: checked* in 296 s. `-m ollama/gemma3:12b` (8.2 GB) wrote its tool calls in a form Talos
  does not read (`write(filePath="hello.py", content=...)` in a code block), was asked once to use
  its tools, wrote the same again, and the run ended after 248 s with no file. One run each.
- 2 Dec 2026, version 0.2.7, which reads such a call: the same task with `-m ollama/gemma3:12b` on
  the same PC wrote the file, ran it, answered 144 and ended with
  *Proof: checked (1 file(s) changed; `python hello.py` exit 0)*, in 542 s. One run, with other work
  running on the PC.
- 2 Dec 2026, the one line of [install.md](install.md) for a Windows PC with no Python, in Windows
  PowerShell 5.1 on that PC: `curl.exe -LO https://github.com/juw12/talos/releases/latest/download/talos.exe; .\talos.exe demo`
  downloaded the 13 MB file (version 0.2.6) and ended with
  *Proof: checked (1 file(s) changed; `talos --python area.py` exit 0)*, 19 s in all. On that office
  network `curl.exe` also needed the address of the proxy (`-x`); without it the download was reset.
  Python was on PATH for the run.
- 2 Dec 2026, no git: `python -m pip install https://github.com/juw12/talos/archive/main.zip` into
  a fresh virtual environment on that PC, then `python -m talos demo`: *Proof: checked*.
- The picture of the app window in the README and on the site (`docs/app.png`) was taken on 2 Dec 2026
  from version 0.2.6 on Windows 10, after the scripted run of the demo.
- 3 Dec 2026, `python -m talos acp` over real stdin and stdout, every message it sent checked
  against the schema of the Agent Client Protocol (version 1, `schema/v1/schema.json` of
  agentclientprotocol/agent-client-protocol) with the `jsonschema` package; scripted stand-in model,
  a write that asks first and a command. Version 0.2.7: 3 of 11 messages did not fit (the result of
  each call and the permission question had no `toolCallId`). Version 0.2.8: 11 of 11 fit.
- 3 Dec 2026, version 0.2.8 in a real editor: Neovim 0.12.7 (headless) with CodeCompanion.nvim
  (commit 564ca3f) on Windows 10, Talos set up as in [install.md](install.md#in-an-editor), scripted
  stand-in model. The editor connected and opened a session, showed *Edit write* and asked for
  approval; a script pressed Accept (`g2`); `plan.txt` was written, the command was shown as
  *Execute bash*, and the chat ended with
  *Proof: checked (1 file(s) changed; `python -c "print(open('plan.txt').read())"` exit 0)*.
  Version 0.2.7 did the same job in that editor, with both calls shown as *Other*. One run each.

## What is not checked, and limits

- The chat gateways (Telegram, Discord, Slack and others) were tested only against local fake
  servers, never against the real services. Email and IRC are untested.
- Docker and SSH backends are tested with stand-in programs, not real containers or hosts.
- The engines bridge has run a real job with OpenCode (on a Mac). Hermes, Claude Code, Codex and
  Gemini were only tested with a stand-in program.
- The free AI (`glow/...`) depends on services that count requests per network and change their
  limits without notice. Measured on 25 Nov 2026 from an office network: OVHcloud (the only one
  with DeepSeek and Qwen, so `glow/deepseek` and `glow/qwen`) answered once and then refused for
  36 days; LLM7 answered once or twice and then refused for up to a day; Pollinations answered
  once every 45 seconds. So `glow/auto` was in practice one small model (gpt-oss-20b), slowly:
  a real task of three steps (write a file, run it, answer) was done right and took 5 minutes
  before Talos learned to pace its requests; two answers in a row then came 46 s apart.
  On 2 Dec 2026 the same kind of task took 2 minutes, and the prompt of a PC with many skills was
  too long for the one service that had room (the run is in the list above).
- Talos Relay was used in a real browser at phone size (Edge, 390 x 844) against a local relay:
  new chat, chat list, an answer with a table, a permission question, a second computer added by
  its code, All chats. It was not used on a real phone, and never on iOS. Sign-in start on macOS
  and Linux is tested only by the files it writes. The mode for the local Wi-Fi without the relay
  (`relay mode local`) is tested on one computer only: a phone asking through the relay inside
  Talos, the page's own cipher against the cipher of Node, and the page in Edge at phone size
  over plain http, where the browser has no cipher (chat list, an answer with a table, a new
  prompt). No real phone on a real Wi-Fi has used it, the address changes when the router gives the computer another one, and the 4-digit
  code and a second computer on the same page need the relay on the internet. It has no desktop
  app of its own (Vector Relay has one; on a PC, open the page in a browser). The Android app is checked only on an emulator: it installs, opens and stays up. A
  photo travels slowly: the
  lock is plain Python, about 150 KB a second on the PC where it was measured, and the model
  must be one that reads pictures.
- The model picker and **This phone (no computer)** were used in Edge at phone size (390 x 844,
  headless) on 2026-11-26: the list of a computer's models, a prompt answered by a real free model
  with no computer (5 s; the first service said 429 and the next one answered), the key dialog, a
  computer that hands out no key, and a real OpenRouter key (12 free models listed; the prompt
  itself was refused because the free requests of that day were used up, and the page said so).
  Groq and Cerebras were not tried with a key. Not used on a real phone, and never on iOS.
- More free AI with a key of your own (`python -m talos auth set <provider> <key>`): `groq`,
  `google`, `mistral`, `cerebras`, `nvidia`, `sambanova`, `github` and `openrouter` are known by
  name. Only OpenRouter was run for real. Their free limits change; a company network can block
  some of them.
- Free models of OpenCode Zen answer only inside OpenCode. With such a model picked, Talos says
  so in one line and names the agents installed on the computer that can take the job.
- `talos.exe` is not code-signed. The Python inside it has the standard library only: a command
  such as `pip install` or `python -m pytest` needs a Python installed on the PC.
- A very small model (1 GB) follows instructions poorly. In two real runs it created the file
  once and wrote a broken tool call once. Size alone does not say which model works: on 2 Dec 2026
  qwen2.5:3b (2 GB) did a task that gemma3:12b (8 GB) did only from version 0.2.7 on, and more
  slowly (the runs are in the list above).
  `python -m talos tune` measures the models of a PC.
- No run with a real key of OpenAI, Anthropic or Google is on this page. The real runs used local
  models, the free services, OpenRouter (the list of models; the prompt was refused that day) and
  one company gateway that speaks OpenAI's protocol.
- `talos acp` was run in one editor only (Neovim with CodeCompanion.nvim), headless, with the
  stand-in model and one write, one command and one answer. Zed and the other editors that speak
  the protocol were not tried. Talos does not send the changes of an edit as a diff, does not
  load an old session and does not use the editor's own file access or terminal.
- Missing: OpenCode's terminal themes and its IDE extension; Hermes' voice input and its
  reinforcement-learning tools. Listed in [PARITY.md](../PARITY.md).
- Version 0.1.0 was made in one long session; 0.2.0 is eleven days of fixes and additions on top ([CHANGELOG](../CHANGELOG.md)). Expect rough edges.
