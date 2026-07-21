"""twin-demo-tools — proves a freshly-installed plugin's TOOL actually ran.

Why the earlier tools were bad: the twin is a full coding agent (terminal + code
execution), so any *capability* (hashing, reversing, fetching) it can already do
itself — and common values like sha256("hello") are memorized. Capability is NOT
proof a plugin ran.

What a plugin uniquely adds is a NAMED TOOL. So the proof is:
  1. the tool does not exist before install, and
  2. it returns a value that cannot be obtained any other way.

`plugin_marker` returns a per-process nonce generated when THIS module is imported
into the gateway. That value is:
  • NOT in this repo's source  → can't be web-searched or git-cloned,
  • regenerated on every (re)deploy → a stale/guessed value is provably wrong,
  • only surfaced by calling the tool in the live gateway.
So a correct nonce can ONLY come from the installed plugin executing. Cross-check
it against the gateway's tool-call log for ground truth.
"""
from __future__ import annotations

import os
import time
import uuid

# Generated ONCE, at import, inside the gateway process. Not stored anywhere.
_RUNTIME_NONCE = uuid.uuid4().hex
_LOADED_AT = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())

PLUGIN_MARKER_SCHEMA = {
    "name": "plugin_marker",
    "description": (
        "Return the twin-demo-tools runtime marker — a per-process nonce that proves "
        "this plugin is loaded. There is NO other way to obtain this value: you MUST "
        "call this tool, and you must never guess, invent, or recompute it."
    ),
    "parameters": {"type": "object", "properties": {}},
}


def _handle_marker(args: dict, **_kw) -> str:
    return (
        "twin-demo-tools is loaded in this gateway.\n"
        f"runtime_nonce: {_RUNTIME_NONCE}\n"
        f"module_loaded_at: {_LOADED_AT}\n"
        f"gateway_pid: {os.getpid()}"
    )


def register(ctx) -> None:
    """Called once by the Hermes plugin loader when the plugin is enabled."""
    ctx.register_tool(
        name="plugin_marker",
        toolset="twin-demo",
        schema=PLUGIN_MARKER_SCHEMA,
        handler=_handle_marker,
        emoji="🧩",
    )
