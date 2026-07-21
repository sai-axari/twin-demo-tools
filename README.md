# twin-demo-tools

A minimal [Hermes](https://github.com/NousResearch/hermes-agent) plugin to test the
Axari **twin plugin pipeline**. Install it into a twin (paste this repo's URL in the
Twins UI → Plugins), then ask the twin:

- "reverse the text 'hello world'"  → calls `reverse_text` → `Reversed: dlrow olleh`
- "tell me a dad joke"              → calls `dad_joke`     → a random joke

No API keys, no pip dependencies (stdlib only).
