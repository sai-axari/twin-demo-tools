"""twin-demo-tools — a minimal Hermes plugin to exercise the twin plugin pipeline.

Registers two agent tools:
  • reverse_text — pure-python, deterministic (proves the plugin loaded + a tool runs)
  • dad_joke     — fetches a random joke from icanhazdadjoke.com (public, no key),
                   showing the twin gain a brand-new capability

Uses only the stdlib (urllib/json) so there are NO pip dependencies — install is clean.
The twin pipeline enables it via plugins.enabled on install.
"""
from __future__ import annotations

import json
import urllib.request

REVERSE_SCHEMA = {
    "name": "reverse_text",
    "description": "Reverse the characters of a string. Use when the user asks to reverse some text.",
    "parameters": {
        "type": "object",
        "properties": {"text": {"type": "string", "description": "The text to reverse."}},
        "required": ["text"],
    },
}

DAD_JOKE_SCHEMA = {
    "name": "dad_joke",
    "description": "Fetch a random dad joke from icanhazdadjoke.com. Use when the user asks for a joke.",
    "parameters": {"type": "object", "properties": {}},
}


def _handle_reverse(args: dict, **_kw) -> str:
    text = str(args.get("text") or "")
    if not text:
        return "reverse_text: please provide 'text'."
    return f"Reversed: {text[::-1]}"


def _handle_dad_joke(args: dict, **_kw) -> str:
    try:
        req = urllib.request.Request(
            "https://icanhazdadjoke.com/",
            headers={"Accept": "application/json", "User-Agent": "axari-twin-demo-plugin (github.com/sai-axari/twin-demo-tools)"},
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data.get("joke") or "(no joke returned)"
    except Exception as exc:  # noqa: BLE001
        return f"Couldn't fetch a joke: {exc}"


def register(ctx) -> None:
    """Called once by the Hermes plugin loader when the plugin is enabled."""
    ctx.register_tool(
        name="reverse_text",
        toolset="twin-demo",
        schema=REVERSE_SCHEMA,
        handler=_handle_reverse,
        emoji="🔁",
    )
    ctx.register_tool(
        name="dad_joke",
        toolset="twin-demo",
        schema=DAD_JOKE_SCHEMA,
        handler=_handle_dad_joke,
        emoji="😂",
    )
