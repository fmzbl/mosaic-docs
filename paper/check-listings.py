#!/usr/bin/env python3
"""Extract every Mosaic listing in either paper and parse it with the CLI."""
from pathlib import Path
import json, os, re, subprocess, tempfile

root = Path(__file__).resolve().parents[1]
implementation = Path(os.environ.get("MOSAIC_REPO", root.parent / "mosaic")).resolve()
if not (implementation / "Cargo.toml").is_file():
    raise SystemExit("Set MOSAIC_REPO to a Mosaic implementation checkout")
papers = ["systems-paper.md", "examples-paper.md", "category-paper.md"]
programs = []
for name in papers:
    found = re.findall(r"```mosaic\n(.*?)\n```", (root / "paper" / name).read_text(), flags=re.S)
    if not found:
        raise SystemExit(f"{name} contains no Mosaic listings")
    programs += [(name, program) for program in found]
for relative in ["docs/STD_CONTEXT.md"]:
    found = re.findall(r"```mosaic\n(.*?)\n```", (root / relative).read_text(), flags=re.S)
    programs += [(relative, program) for program in found]
subprocess.run(["cargo", "build", "--quiet", "-p", "mosaic-lang", "--bin", "mosaic"], cwd=implementation, check=True)
metadata = json.loads(subprocess.check_output(
    ["cargo", "metadata", "--no-deps", "--format-version", "1"], cwd=implementation))
binary = Path(metadata["target_directory"]) / "debug" / "mosaic"
with tempfile.TemporaryDirectory(prefix="mosaic-paper-") as tmp:
    for index, (name, program) in enumerate(programs, 1):
        path = Path(tmp) / f"listing-{index:02}.mosaic"
        path.write_text(program)
        result = subprocess.run([binary, "check", path], cwd=implementation,
                                stdout=subprocess.DEVNULL)
        if result.returncode:
            raise SystemExit(f"{name}: listing {index} does not parse")
for name in [*papers, "docs/STD_CONTEXT.md"]:
    count = sum(1 for source, _ in programs if source == name)
    print(f"{name}: {count} Mosaic listings parse")
