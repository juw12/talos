# Security

## Report a hole

Use GitHub's private report: <https://github.com/juw12/talos/security/advisories/new>
(the **Report a vulnerability** button on the Security tab). It reaches only the maintainer.
Please do not open a public issue for a hole that is not fixed yet.

Say what you did, what happened and which version (`python -m talos --version`). There is one
maintainer and no paid support; expect an answer within a week.

## Which version gets fixes

The newest one on `main`. Talos is young (0.x): older versions get no fixes.

## What Talos does to protect you, and what it does not

- Skills, memory, rule files and MCP tool descriptions are scanned for hidden instructions before
  the model sees them (the guard). A scan can miss a new trick: read what you install.
- Before a step that can destroy work or leaves the work folder, Talos asks. With `--yes` it asks
  nobody: use that only on work you can lose.
- Talos Relay stores locked text it cannot read; the key is only in the QR code and on the computer.
  **This phone (no computer)** is different: its prompts go straight to the service of the model.
- Prompts go to the model you chose. With `glow/auto` that is a set of free third-party services.
- Every HTTPS certificate is checked; this is covered by a test.
- The Windows and Mac apps are not code-signed or notarised.
