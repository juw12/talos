# What Talos has that neither OpenCode nor Hermes Agent has

24 features in the table of [PARITY.md](../PARITY.md), each with its test. In words:

- **Proof.** Every run that changed files ends with one honest line: *checked* (it ran something
  after the change and it passed), *re-read only*, *unverified*, or *check failed*.
- **Any model can use tools.** Models with no tool calling get the tools as plain text. Talos
  switches by itself.
- **Small local models work.** Talos reads the model's window size and sends a short prompt that
  fits. If a small model only shows code instead of doing the work, Talos asks it once to act.
  A tool call it cannot read is sent back with the reason instead of ending the run.
- **It knows what you already have.** It searches your Obsidian or Cairn notes where they are, and
  lists your GitHub and local projects (the **Knowledge** page; the `notes` and `projects` tools).
- **One setup for all.** It reads the config, skills, agents and commands that OpenCode, Hermes,
  Claude Code, Codex and Vector already have on your PC. Nothing is copied.
- **A guard.** Skills, memory, rule files and MCP tool descriptions are scanned for hidden
  instructions before the model sees them. A flagged skill is held back until you trust it.
- **Budgets.** A run stops at the number of steps, tokens or money you set.
- **Spare models.** `"fallback_model": "glow/auto"` in `talos.json`: when your model does not
  answer (no network to it, a bad key, a server that is down, a free limit that is used up), the
  spare one finishes the run. A list is tried in its order:
  `"fallback_model": ["groq/openai/gpt-oss-120b", "openrouter/openrouter/free", "glow/auto"]`.
  While another one stands by, a busy model is asked twice and not four times.
- **Free AI with no key.** `glow/auto` asks several free services in turn and leaves a busy one
  alone for as long as it says.
- **A run other programs can follow.** `talos run --events` prints each step as one line of JSON
  (the tool calls, their results, the answer), for a phone page or an editor.
- **OpenRouter without copying a key.** `python -m talos auth login openrouter` opens the
  browser; press Authorize and the key is saved.
- **Engines.** Hand a job to OpenCode, Hermes, Claude Code, Codex or Gemini from Talos.
- **Tune.** `python -m talos tune` measures your models on fixed tasks and says which to use.
- **No dependencies.** Python standard library only.
- **Talos Relay: your phone**, on your own Wi-Fi with nothing on the internet, and a chat on the
  phone with no computer at all: [relay.md](relay.md).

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
