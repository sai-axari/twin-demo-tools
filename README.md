# twin-demo-tools

A [Hermes](https://github.com/NousResearch/hermes-agent) plugin to test the Axari
**twin plugin pipeline** with tools whose output an LLM **cannot fake**, so you can
tell the plugin actually ran:

- **`sha256_hash(text)`** — the real SHA-256 hex digest (verify with
  `printf '%s' hello | shasum -a 256`). An LLM can't compute this from memory.
- **`plugin_secret()`** — a random token defined only in this repo's source.

### Proof procedure
1. **Before installing**, ask the twin: *"what is the SHA-256 of the string `hello`?"*
   → it refuses or returns a **wrong** 64-hex value, and it has no `plugin_secret`.
2. **Install** this repo via the Twins UI → Plugins.
3. **After**, ask again → it returns the **correct** hash
   `2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824`, and
   *"what's the plugin secret?"* returns the exact token.

Stdlib only — no keys, no pip deps.
