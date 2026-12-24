"""Hook preToolUse do GitHub Copilot CLI para o AgentSpec.

Lê o payload JSON do stdin, extrai o comando de shell de `toolArgs`
(ou `tool_input`, no formato PascalCase) e bloqueia os padrões destrutivos
definidos em security_pre_hook.DENIED_PATTERNS.

Contrato de saída:
- Bloqueio: imprime exatamente um objeto JSON com permissionDecision "deny".
- Liberação: não imprime nada.
- Sempre sai com código 0. Código diferente de 0 em preToolUse nega a
  ferramenta, então payload malformado é tratado como liberação (fail-open).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from security_pre_hook import find_denied_pattern  # noqa: E402

COMMAND_KEYS = ("command", "CommandLine", "commandLine", "cmd")


def _parse_tool_args(raw: object) -> dict | str | None:
    """Converte toolArgs em dict; mantém strings não-JSON como comando bruto."""
    if isinstance(raw, dict):
        return raw
    if isinstance(raw, str):
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError:
            return raw
        return parsed if isinstance(parsed, dict) else None
    return None


def extract_command(payload: object) -> str:
    """Extrai o comando de shell do payload preToolUse, se existir."""
    if not isinstance(payload, dict):
        return ""
    args = _parse_tool_args(payload.get("toolArgs", payload.get("tool_input")))
    if isinstance(args, str):
        return args
    if args is None:
        return ""
    for key in COMMAND_KEYS:
        value = args.get(key)
        if isinstance(value, str) and value:
            return value
    return ""


def main() -> int:
    try:
        payload = json.loads(sys.stdin.buffer.read())
    except (ValueError, OSError):
        return 0

    command = extract_command(payload)
    pattern = find_denied_pattern(command) if command else None
    if pattern:
        decision = {
            "permissionDecision": "deny",
            "permissionDecisionReason": (
                "[SECURITY BLOCKED] Comando bloqueado pelo AgentSpec Security Hook: "
                f"corresponde ao padrão proibido '{pattern}'."
            ),
        }
        print(json.dumps(decision))
    return 0


if __name__ == "__main__":
    sys.exit(main())
