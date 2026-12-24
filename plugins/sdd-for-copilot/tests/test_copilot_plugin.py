"""Testes do port sdd-for-copilot.

Cobrem o inicializador de projeto, o catálogo de skills, a guarda de segurança,
os manifestos JSON e uma varredura de termos de outras plataformas.
"""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from copilot_sdd_init import initialize  # noqa: E402

EXPECTED_SKILLS = {
    "brainstorm", "define", "design", "build", "validate",
    "review", "create-pr", "iterate", "ship", "create-kb",
}
SECURITY_HOOK = ROOT / "scripts" / "copilot_security_hook.py"


class InitializationTests(unittest.TestCase):
    def test_initialization_creates_layout_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "project"
            project.mkdir()
            sdd = project / ".github" / "sdd"

            created = initialize(project)

            for name in ("features", "reports", "archive", "templates"):
                self.assertTrue((sdd / name).is_dir(), name)
            self.assertTrue((sdd / "features" / ".gitkeep").is_file())
            self.assertTrue((sdd / "templates" / "DEFINE_TEMPLATE.md").is_file())
            self.assertTrue(created)

            personal = sdd / "templates" / "DEFINE_TEMPLATE.md"
            personal.write_text("conteúdo pessoal", encoding="utf-8")
            self.assertEqual(initialize(project), [])
            self.assertEqual(personal.read_text(encoding="utf-8"), "conteúdo pessoal")


class CatalogTests(unittest.TestCase):
    @staticmethod
    def _frontmatter(text):
        match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
        return match.group(1) if match else None

    def test_catalog_has_ten_skills_with_valid_frontmatter(self):
        skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual({path.parent.name for path in skill_files}, EXPECTED_SKILLS)

        for path in skill_files:
            with self.subTest(skill=path.parent.name):
                frontmatter = self._frontmatter(path.read_text(encoding="utf-8"))
                self.assertIsNotNone(frontmatter, "frontmatter ausente")
                name = re.search(r"^name:\s*(\S+)\s*$", frontmatter, re.MULTILINE)
                self.assertIsNotNone(name, "campo name ausente")
                self.assertEqual(name.group(1).strip("\"'"), path.parent.name)
                description = re.search(r"^description:\s*(\S.*)$", frontmatter, re.MULTILINE)
                self.assertIsNotNone(description, "campo description vazio")


class SecurityHookTests(unittest.TestCase):
    def run_hook(self, raw_stdin):
        result = subprocess.run(
            [sys.executable, str(SECURITY_HOOK)],
            input=raw_stdin,
            capture_output=True,
            text=True,
            timeout=20,
        )
        return result

    def payload(self, command):
        return json.dumps({"toolName": "bash", "toolArgs": json.dumps({"command": command})})

    def test_denies_destructive_command(self):
        result = self.run_hook(self.payload("DROP DATABASE prod"))
        self.assertEqual(result.returncode, 0)
        decision = json.loads(result.stdout)
        self.assertEqual(decision["permissionDecision"], "deny")

    def test_allows_harmless_command_without_output(self):
        result = self.run_hook(self.payload("git status"))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "")

    def test_malformed_payload_does_not_crash(self):
        for raw in ("não é json", json.dumps({"toolArgs": None}), json.dumps({"toolArgs": "{quebrado"})):
            with self.subTest(raw=raw):
                result = self.run_hook(raw)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertNotIn("permissionDecision", result.stdout)


class ManifestTests(unittest.TestCase):
    def load(self, name):
        return json.loads((ROOT / name).read_text(encoding="utf-8"))

    def test_manifests_are_valid_json(self):
        for name in ("plugin.json", "hooks.json", ".mcp.json"):
            with self.subTest(file=name):
                self.assertIsInstance(self.load(name), dict)

    def test_plugin_manifest_has_no_schema_and_references_existing_resources(self):
        manifest = self.load("plugin.json")
        self.assertNotIn("$schema", manifest)
        for key in ("agents", "skills", "hooks", "mcpServers"):
            with self.subTest(key=key):
                self.assertIn(key, manifest)
                self.assertTrue((ROOT / manifest[key]).exists(), manifest[key])

    def test_mcp_declares_servers(self):
        servers = self.load(".mcp.json").get("mcpServers")
        self.assertIsInstance(servers, dict)
        self.assertEqual(set(servers), {"context7", "seq-think"})

    def test_hook_commands_point_to_existing_scripts(self):
        hooks = self.load("hooks.json")["hooks"]
        commands = [
            entry["bash"]
            for event in hooks.values()
            for entry in event
            if "bash" in entry
        ]
        self.assertTrue(commands)
        for command in commands:
            with self.subTest(command=command):
                match = re.search(r"scripts/([\w.-]+\.py)", command)
                self.assertIsNotNone(match)
                self.assertTrue((ROOT / "scripts" / match.group(1)).is_file())


class ForeignTermSweepTests(unittest.TestCase):
    # Termos de outras plataformas que não devem aparecer no plugin.
    FORBIDDEN = re.compile(r"codex|antigravity|\.agents/", re.IGNORECASE)
    # kb/ e tests/ são material de referência ou o próprio teste.
    SKIP_DIRS = {"kb", "tests", "__pycache__", ".git", ".pytest_cache"}
    # O histórico de versões cita as versões anteriores por design.
    SKIP_FILES = {"CHANGELOG.md"}

    def test_no_foreign_platform_terms_in_plugin_text(self):
        offenders = []
        for path in ROOT.rglob("*"):
            if not path.is_file():
                continue
            relative = path.relative_to(ROOT)
            if relative.parts[0] in self.SKIP_DIRS or any(part in self.SKIP_DIRS for part in relative.parts):
                continue
            if path.name in self.SKIP_FILES:
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for number, line in enumerate(text.splitlines(), start=1):
                if self.FORBIDDEN.search(line):
                    offenders.append(f"{relative.as_posix()}:{number}: {line.strip()[:120]}")
        self.assertEqual(offenders, [])


if __name__ == "__main__":
    unittest.main()
