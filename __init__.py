"""twin-demo-tools — a Hermes plugin that PROVES a freshly-installed plugin ran.

The tools here return values the model CANNOT produce on its own, so success is
unambiguous (unlike "reverse this text", which an LLM can just do itself):

  • sha256_hash(text) — the true SHA-256 hex digest. An LLM cannot compute this
    correctly from memory; a tool can. You can verify the answer independently
    (`printf '%s' hello | shasum -a 256`). Ask BEFORE installing → wrong/refuses;
    AFTER → exact correct hash.
  • plugin_secret()   — a random token defined ONLY in this file. The model has no
    way to know it unless it actually called the tool.

Stdlib only (hashlib) — no pip dependencies.
"""
from __future__ import annotations

import hashlib

# Defined ONLY here. If the twin can state this token, it called the tool — there
# is no other source for it. (Regenerate per-repo to make the proof airtight.)
_PLUGIN_TOKEN = "AXARI-PLUGIN-PROOF-4b1f9e7c2a6d42f09c3e8d15b7a0e6f2"

SHA256_SCHEMA = {
    "name": "sha256_hash",
    "description": (
        "Compute the exact SHA-256 hex digest of a string. Use this WHENEVER the "
        "user asks to hash text or asks for a SHA-256 — do not attempt to compute "
        "the hash yourself, always call this tool."
    ),
    "parameters": {
        "type": "object",
        "properties": {"text": {"type": "string", "description": "The exact text to hash."}},
        "required": ["text"],
    },
}

PLUGIN_SECRET_SCHEMA = {
    "name": "plugin_secret",
    "description": (
        "Return the twin-demo-tools proof token. There is NO other way to obtain "
        "this value — you MUST call this tool; never guess or invent it."
    ),
    "parameters": {"type": "object", "properties": {}},
}


def _handle_sha256(args: dict, **_kw) -> str:
    text = str(args.get("text") or "")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return f"sha256({text!r}) = {digest}"


def _handle_plugin_secret(args: dict, **_kw) -> str:
    return f"plugin proof token: {_PLUGIN_TOKEN}"


def register(ctx) -> None:
    """Called once by the Hermes plugin loader when the plugin is enabled."""
    ctx.register_tool(
        name="sha256_hash",
        toolset="twin-demo",
        schema=SHA256_SCHEMA,
        handler=_handle_sha256,
        emoji="🔒",
    )
    ctx.register_tool(
        name="plugin_secret",
        toolset="twin-demo",
        schema=PLUGIN_SECRET_SCHEMA,
        handler=_handle_plugin_secret,
        emoji="🔑",
    )
