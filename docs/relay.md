# Talos Relay: Talos on your phone

The short form is in the [README](../README.md#what-it-does). What was and was not checked about it:
[checked.md](checked.md#what-is-not-checked-and-limits).

- **Talos Relay: your phone.** `python -m talos relay pair` shows a QR code; scan it and the
  page https://talos-relay.pages.dev lists Talos' chats on this computer. Start a chat in a
  folder, watch the steps, answer its questions, stop it, send a photo. Before a step that can
  destroy work or leaves the work folder, Talos asks on the phone (with `--yes` it asks nobody).
  The page has the dark look and the parts of Vector Relay: the chat list at the side with a
  search box, several computers on one phone (add one with the four digits of
  `python -m talos relay code`, or with its link), and **All chats**, one list over all of them
  that still shows the last copy when a computer is off. The key is only in the QR code and on
  the computer: the relay in between stores locked text it cannot read. `relay install` starts
  it at sign-in (Windows, macOS, Linux); `relay status`, `relay forget`. To run your own relay,
  deploy the `relay/` folder to Cloudflare Pages and set
  `"relay": {"url": "https://your-address"}` in `talos.json`.
- **Talos Relay without the relay.** Talos does not depend on that service: you choose.
  `python -m talos relay mode local` makes `talos relay` hand out the same phone page and pass the
  sealed text on itself, at `http://<this computer>:4749`, for a phone on the same Wi-Fi. Nothing
  on the internet is used. `mode both` does the two at once (one QR code for anywhere, one for the
  same Wi-Fi, same key); `mode relay` is the default. What crosses your network is sealed with the
  same key as before, and only the computer itself can make a channel. On Windows the firewall
  asks once whether Python may be reached on private networks. `"relay": {"port": 4749, "host":
  "0.0.0.0"}` in `talos.json` change where it listens.
- **Talos Relay: pick the model, and chat with no computer.** Below the prompt box the page lists
  the models of the computer (the one in use, the spares, the rest); the next prompt of that chat
  goes to the one you pick. The device **This phone (no computer)** needs no Talos at all: the page
  asks a free model itself (`glow/auto`, `glow/deepseek`, `glow/qwen`, no key), and with a free key
  of OpenRouter, Groq or Cerebras (Models and keys) also the models of that service that cost
  nothing. `python -m talos relay keys openrouter` lets a linked phone fetch that key from the
  computer with one tap (default: no key is handed out; `relay keys none`). The phone alone only
  chats: no files, no steps, no photos. Its prompts go straight to the service of the model, not
  through the relay and not sealed with the link key, and its chats and keys stay in that browser.
