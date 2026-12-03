# Getting Talos: every way, and what is inside talos.exe

The short form is in the [README](../README.md#start). This page keeps the other ways and the detail.

## With Python 3.9 or newer (Windows, Mac, Linux)

| Way | Type | Then |
|---|---|---|
| git | `git clone https://github.com/juw12/talos`, then `cd talos` | `python -m talos demo` |
| No git | Download the folder as a zip from GitHub's green **Code** button, unpack it and open a terminal in the folder | `python -m talos demo` |
| No git, as a command | `python -m pip install https://github.com/juw12/talos/archive/main.zip` | `python -m talos demo` |
| As a command | `pip install git+https://github.com/juw12/talos` | Write `talos` where the pages write `python -m talos`: `talos demo` |

- Python itself: <https://www.python.org/downloads/>. Talos uses its standard library only, so
  there is nothing else to install.
- On a Mac and on Linux the program is usually called `python3`.
- The one line of the README has `;` for PowerShell and `&&` for the others because Windows
  PowerShell 5.1, the one that comes with Windows 10 and 11, does not know `&&`, and the Command
  Prompt (cmd.exe) does not know `;`.

## A Windows PC with no Python: talos.exe

[`talos.exe`](https://github.com/juw12/talos/releases/latest/download/talos.exe) is Talos as one
file with Python inside. Download it, open a terminal in its folder and write `.\talos.exe` where
the pages write `python -m talos`: `.\talos.exe demo`. The `.\` in front is needed in PowerShell;
the Command Prompt takes it with or without.

As one line in PowerShell (`curl.exe` comes with Windows 10 and 11; behind a company proxy it
also needs `-x` and the proxy's address):

    curl.exe -LO https://github.com/juw12/talos/releases/latest/download/talos.exe; .\talos.exe demo

- It is not code-signed. Windows may ask before the first start.
- A command that a model writes as `python ...` runs the Python inside the exe when the PC has
  none: scripts, `-c` and `-m` with the standard library. There is no `pip` in it, so a command
  such as `pip install` or `python -m pytest` needs a Python installed on the PC.
- Each build is started and runs the demo on a Windows machine of GitHub, with Python taken off
  its PATH, before it is published. One real PC (Windows 10) has run it the same way. The runs,
  with dates and times: [checked.md](checked.md).

## The app window and its icon

- `python -m talos app` opens the app window.
- `python -m talos install-shortcut` adds a **Talos** icon: on the Desktop and in the Start menu
  (Windows), in Launchpad and Spotlight (Mac, it is `Talos.app` in your own Applications folder),
  in the menu (Linux).
- `python -m talos` is the chat in the terminal. `python -m talos run "your task" --yes` does
  one task and exits.

## In an editor

`python -m talos acp` speaks the [Agent Client Protocol](https://agentclientprotocol.com) on its
input and output, so an editor that speaks it can show Talos in its chat. The model is the one of
`~/.talos/talos.json`, or the word after `-m`: `python -m talos -m ollama/qwen2.5:3b acp`.

Tried with Neovim and [CodeCompanion.nvim](https://codecompanion.olimorris.dev) (the run is in
[checked.md](checked.md)). In its setup:

```lua
require("codecompanion").setup({
  adapters = {
    acp = {
      talos = function()
        local helpers = require("codecompanion.adapters.acp.helpers")
        return {
          name = "talos",
          formatted_name = "Talos",
          type = "acp",
          roles = { llm = "assistant", user = "user" },
          commands = { default = { "python", "-m", "talos", "acp" } },
          defaults = { mcpServers = {}, timeout = 20000 },
          parameters = {
            protocolVersion = 1,
            clientCapabilities = { fs = { readTextFile = true, writeTextFile = true } },
            clientInfo = { name = "CodeCompanion.nvim", version = "1.0.0" },
          },
          handlers = {
            lifecycle = {
              setup = function(self) return true end,
              auth = function(self) return true end,
            },
            request = { build_messages = helpers.build_messages },
          },
        }
      end,
    },
  },
  interactions = { chat = { adapter = "talos" } },
})
```

In another editor, name `python -m talos acp` as the command of a custom agent. Only Neovim was
tried.

## The model

`python -m talos doctor` shows which models and tools it found. With [Ollama](https://ollama.com)
running, Talos finds its models by itself. The model for one run is the word after `-m`:

- `-m glow/auto`: the free AI services built into [Glow](https://juw12.github.io/projects/glow/),
  with no account and no key. It is slow, about one model answer a minute, and your prompt goes
  to those services.
- `-m ollama/qwen2.5:3b`: a model of Ollama on your PC (`ollama pull qwen2.5:3b` gets it, 2 GB).
  Which of your local models does the work: `python -m talos tune`.
- `-m openai/gpt-4o-mini` after `python -m talos auth set openai YOUR_KEY`: a paid model.
  `python -m talos models` lists every model that was found.

The apps for Windows, Mac, Android and iPhone are in the
[README](../README.md#get-it-on-your-device).
