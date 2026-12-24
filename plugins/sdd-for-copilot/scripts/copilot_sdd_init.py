"""Inicializa templates SDD em um projeto do GitHub Copilot sem sobrescrever arquivos.

Os artefatos são criados em `.github/sdd/`. Arquivos já existentes são preservados.
"""
import argparse
from pathlib import Path


def initialize(project: Path) -> list[str]:
    source = Path(__file__).resolve().parent.parent / "sdd" / "templates"
    target = project.resolve() / ".github" / "sdd"
    created = []
    for name in ("features", "reports", "archive", "templates"):
        (target / name).mkdir(parents=True, exist_ok=True)
    for name in ("features", "reports", "archive"):
        directory = target / name
        if not any(directory.iterdir()):
            try:
                (directory / ".gitkeep").touch(exist_ok=False)
            except FileExistsError:
                pass
    for template in sorted(source.glob("*.md")):
        destination = target / "templates" / template.name
        try:
            with destination.open("xb") as file:
                file.write(template.read_bytes())
        except FileExistsError:
            continue
        created.append(str(destination))
    return created


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Target project directory")
    args = parser.parse_args()
    if not args.project.is_dir():
        parser.error("project must be an existing directory")
    created = initialize(args.project)
    print(f"AgentSpec SDD initialized; {len(created)} template(s) added, existing files preserved.")
