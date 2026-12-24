"""Valida o manifesto legacy do GitHub Copilot CLI e os componentes que ele referencia.

Verifica plugin.json (name kebab-case, version, caminhos de agents/skills/hooks/mcpServers),
hooks.json (formato version 1 e scripts existentes), .mcp.json e o instalador PowerShell.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEBAB_CASE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
HOOK_EVENTS = ("preToolUse", "sessionStart")


def _load_json(path: Path) -> dict:
    assert path.exists(), f"{path.name} não encontrado"
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert isinstance(data, dict), f"{path.name} deve conter um objeto JSON"
    return data


def test_plugin_manifest() -> dict:
    data = _load_json(ROOT / "plugin.json")

    assert "$schema" not in data, "plugin.json legacy do Copilot não deve declarar $schema"
    name = data.get("name", "")
    assert isinstance(name, str) and len(name) <= 64 and KEBAB_CASE.match(name), (
        f"name inválido (kebab-case, até 64 caracteres): {name!r}"
    )
    assert re.match(r"^\d+\.\d+\.\d+", str(data.get("version", ""))), "version deve começar com MAJOR.MINOR.PATCH"
    assert len(str(data.get("description", ""))) > 10, "description ausente ou curta demais"

    for field in ("agents", "skills"):
        value = data.get(field)
        assert value and (ROOT / value).is_dir(), f"'{field}' aponta para diretório inexistente: {value}"
    for field in ("hooks", "mcpServers"):
        value = data.get(field)
        assert value and (ROOT / value).is_file(), f"'{field}' aponta para arquivo inexistente: {value}"

    print(f"[PASS] plugin.json é válido (name: {name}, version: {data['version']})")
    return data


def test_hooks() -> None:
    data = _load_json(ROOT / "hooks.json")
    assert data.get("version") == 1, "hooks.json deve declarar \"version\": 1"
    hooks = data.get("hooks")
    assert isinstance(hooks, dict), "hooks.json deve conter o objeto 'hooks'"

    for event in HOOK_EVENTS:
        assert event in hooks, f"evento '{event}' ausente em hooks.json"
    for event, entries in hooks.items():
        assert isinstance(entries, list), f"evento '{event}' deve ser uma lista"
        for entry in entries:
            assert entry.get("type") == "command", f"hook de '{event}' deve ser do tipo command"
            bash_cmd = entry.get("bash", "")
            match = re.search(r"scripts[/\\][\w.]+\.py", bash_cmd)
            assert match, f"hook de '{event}' não referencia um script em scripts/"
            script = ROOT / match.group(0).replace("\\", "/")
            assert script.exists(), f"script de hook não encontrado: {match.group(0)}"

    print(f"[PASS] hooks.json é válido ({len(hooks)} eventos)")


def test_mcp_config() -> None:
    data = _load_json(ROOT / ".mcp.json")
    servers = data.get("mcpServers", {})
    for required in ("context7", "seq-think"):
        assert required in servers, f"servidor MCP '{required}' ausente em .mcp.json"
    print(f"[PASS] .mcp.json é válido ({len(servers)} servidores)")


def test_installer_script() -> None:
    installer = ROOT / "scripts" / "install_local_plugin.ps1"
    assert installer.exists(), "scripts/install_local_plugin.ps1 ausente"
    print("[PASS] scripts/install_local_plugin.ps1 presente")


if __name__ == "__main__":
    print("=== VALIDAÇÃO DO PLUGIN SDD-FOR-COPILOT ===")
    try:
        test_plugin_manifest()
        test_hooks()
        test_mcp_config()
        test_installer_script()
        print("\nTODAS AS VERIFICAÇÕES PASSARAM.")
    except AssertionError as e:
        print(f"\n[VALIDATION FAILED] {e}", file=sys.stderr)
        sys.exit(1)
