"""
AgentSpec Security Pre-Hook (padrões compartilhados e verificação via CLI)
Define os padrões destrutivos bloqueados pelo AgentSpec. O hook do GitHub Copilot
CLI (copilot_security_hook.py) importa find_denied_pattern daqui.
Uso manual: python security_pre_hook.py <comando>
"""
import re
import sys

DENIED_PATTERNS = [
    r"\brm\s+-rf\s+[/~]",
    r"\bdel\s+/s\s+/q\s+[C-Z]:\\",
    r"\bDROP\s+(DATABASE|SCHEMA|TABLESPACE)\b",
    r"\bgit\s+push\s+.*--force\b",
    r"\bgit\s+reset\s+--hard\b",
    r"\bTRUNCATE\s+TABLE\s+prod",
]


def find_denied_pattern(cmd_string: str) -> str | None:
    """Return the first matching denied pattern for a command string, if any."""
    for pattern in DENIED_PATTERNS:
        if re.search(pattern, cmd_string, re.IGNORECASE):
            return pattern
    return None


def check_command(cmd_string: str) -> bool:
    """Validate a command string and print a stderr warning when blocked."""
    pattern = find_denied_pattern(cmd_string)
    if pattern:
        print(
            f"[SECURITY BLOCKED] Command blocked by AgentSpec Security Hook: Matches denied pattern '{pattern}'",
            file=sys.stderr,
        )
        return False
    return True


def main() -> int:
    if len(sys.argv) > 1:
        cmd = " ".join(sys.argv[1:])
        if not check_command(cmd):
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
