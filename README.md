# twin-demo-tools

A [Hermes](https://github.com/NousResearch/hermes-agent) plugin that proves the Axari
**twin plugin pipeline** actually installed and loaded a plugin — in a way a coding
agent can't fake.

The twin is a full coding agent (terminal + code exec), so *capabilities* (hashing,
reversing, API calls) prove nothing — it can already do them. What a plugin uniquely
adds is a **named tool**. This plugin registers one: **`plugin_marker`**, which returns
a **per-process nonce** generated at load time — not in this repo (so it can't be
web-searched/cloned), regenerated every deploy, and obtainable only by calling the tool.

### Proof procedure
1. **Before install**, ask: *"call the `plugin_marker` tool"* → the twin has no such
   tool; it can't produce a nonce.
2. **Install** this repo via the Twins UI → Plugins → Resolve → Install; deploy the twin.
3. **After**, ask again → it calls `plugin_marker` and returns a `runtime_nonce`.
   Verify via ground truth (not the model's prose):
   - the gateway tool-call log shows a `plugin_marker` invocation, and/or
   - `tl sbx exec <sandbox> hermes plugins list` shows `twin-demo-tools`.
4. Redeploy and ask again → the nonce **changes** (proves it's live, not recited).

Stdlib only — no keys, no pip deps.
