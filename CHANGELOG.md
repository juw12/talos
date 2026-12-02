# Versions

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
- `talos.exe`: Talos for Windows as one file with Python inside, attached to the release. It is started
  and runs the demo on GitHub's Windows machine before it is attached.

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
