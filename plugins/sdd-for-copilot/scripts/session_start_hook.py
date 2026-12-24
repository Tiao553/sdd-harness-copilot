"""
AgentSpec Session Start Hook para GitHub Copilot CLI (evento sessionStart).
Consome o payload do stdin e responde com um objeto JSON vazio, sem contexto adicional.
"""
import json
import sys


def on_session_start() -> None:
    """Consome o payload de sessionStart com segurança e emite um objeto JSON vazio."""
    if not sys.stdin.isatty():
        raw = sys.stdin.buffer.read().strip()
        if raw:
            try:
                json.loads(raw)
            except ValueError:
                pass
    print("{}")


if __name__ == "__main__":
    on_session_start()
    sys.exit(0)
