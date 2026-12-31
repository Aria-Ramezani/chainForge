#!/usr/bin/env python3
"""Stdlib-only validator for the ChainForge (`chainforge`) master skill."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_NAME = "chainforge"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)#]+)(?:#[^)]*)?\)")
SKIP_DIRS = {".git", ".github", "__pycache__"}
SECRET_PATTERNS = [
    ("PEM private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub PAT", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("Raw 64-hex private key assignment", re.compile(r"(?i)private[_-]?key\s*[:=]\s*['\"]?0x[0-9a-f]{64}")),
    ("Suspicious live secret bearer", re.compile(r"Bearer\s+[A-Za-z0-9._-]{32,}")),
]
REQUIRED_DIRS = [
    "system",
    "domains",
    "prompt-engine",
    "workflows",
    "checklists",
    "references",
    "schemas",
    "tests",
    "scripts",
]
REQUIRED_SCHEMAS = [
    "engineering-task.schema.json",
    "audit-report.schema.json",
    "prompt-output.schema.json",
]
REQUIRED_SCENARIOS = [f"S0{i}" for i in range(1, 10)] + [
    "Scenario 10",
    "Scenario 11",
    "Scenario 12",
    "Scenario 13",
    "Scenario 14",
    "Scenario 15",
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must begin with YAML frontmatter '---'")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter closing '---' not found")
    fm_lines = text[4:end].splitlines()
    data: dict[str, str] = {}
    current_top: str | None = None
    for line in fm_lines:
        if not line.strip():
            continue
        if line.startswith(" ") and current_top:
            continue
        if ":" not in line:
            raise ValueError(f"Malformed frontmatter line: {line!r}")
        key, val = line.split(":", 1)
        current_top = key.strip()
        data[current_top] = val.strip().strip('"').strip("'")
    return data, text[end + 5 :]


def iter_files(base: Path) -> list[Path]:
    out: list[Path] = []
    for p in sorted(base.rglob("*")):
        if not p.is_file():
            continue
        rel_parts = set(p.relative_to(base).parts)
        if rel_parts & SKIP_DIRS or p.name == ".DS_Store":
            continue
        out.append(p)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the ChainForge Agent Skill.")
    parser.add_argument(
        "--strict-dir-name",
        action="store_true",
        help="Require the parent directory name to equal frontmatter name ('chainforge').",
    )
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    skill_md = ROOT / "SKILL.md"
    if not skill_md.is_file():
        print("FAIL: SKILL.md missing")
        return 1

    # 1. Directory & required folders check
    if ROOT.name != EXPECTED_NAME:
        msg = f"Root directory {ROOT.name!r} != {EXPECTED_NAME!r} (expected for installed copies)"
        if args.strict_dir_name:
            errors.append(msg)
        else:
            warnings.append(msg)
    for d in REQUIRED_DIRS:
        if not (ROOT / d).is_dir():
            errors.append(f"Missing required directory: {d}/")

    # 2. Frontmatter & size budget
    content = skill_md.read_text(encoding="utf-8")
    lines = content.splitlines()
    if len(lines) > 400:
        warnings.append(f"SKILL.md has {len(lines)} lines (recommended <= 400 for progressive disclosure)")
    try:
        fm, _ = parse_frontmatter(content)
    except ValueError as exc:
        errors.append(str(exc))
        fm = {}

    name = fm.get("name", "")
    desc = fm.get("description", "")
    if name != EXPECTED_NAME:
        errors.append(f"Frontmatter name {name!r} must be {EXPECTED_NAME!r}")
    if len(name) > 64 or not NAME_RE.match(name):
        errors.append(f"Frontmatter name {name!r} violates agentskills.io regex/length rules")
    if not desc or len(desc) > 1024:
        errors.append(f"Frontmatter description must be 1..1024 chars (got {len(desc)})")
    if fm.get("license") != "MIT":
        warnings.append(f"Unexpected license field: {fm.get('license')!r}")

    # 3. Routing table references exist
    routing_tokens = re.findall(r"`([a-z0-9-]+)`", "\n".join(l for l in lines if l.startswith("| **")))
    known_stems = {
        p.stem
        for folder in ("domains", "workflows", "checklists")
        for p in (ROOT / folder).glob("*.md")
    }
    for token in routing_tokens:
        if token in {"rava-signer", "evm-rpc-client", "btc-client"}:
            continue
        if "-" in token and token not in known_stems:
            errors.append(f"Routing table token `{token}` does not match any file in domains/workflows/checklists")

    # 4. Internal Markdown link integrity across all skill .md files
    all_files = iter_files(ROOT)
    md_files = [p for p in all_files if p.suffix == ".md"]
    link_count = 0
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "file://")):
                continue
            link_count += 1
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"Broken link in {md.relative_to(ROOT)}: {target}")

    # 5. JSON Schema validation
    for schema_name in REQUIRED_SCHEMAS:
        schema_path = ROOT / "schemas" / schema_name
        if not schema_path.is_file():
            errors.append(f"Missing schema: schemas/{schema_name}")
            continue
        try:
            obj = json.loads(schema_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in schemas/{schema_name}: {exc}")
            continue
        if obj.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            errors.append(f"schemas/{schema_name} missing Draft 2020-12 $schema")
        for key in ("title", "type", "required", "properties"):
            if key not in obj:
                errors.append(f"schemas/{schema_name} missing key {key!r}")

    # 6. Secret-hygiene scan across repo (incl. .github/)
    scan_files = [
        p
        for p in sorted(ROOT.rglob("*"))
        if p.is_file() and ".git" not in p.relative_to(ROOT).parts and "__pycache__" not in p.parts
    ]
    for path in scan_files:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pat in SECRET_PATTERNS:
            if pat.search(text):
                errors.append(f"Potential secret ({label}) in {path.relative_to(ROOT)}")

    # 7. Required 15 test scenarios present
    tests_blob = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "tests").glob("*.md"))
    for scenario in REQUIRED_SCENARIOS:
        if scenario not in tests_blob:
            errors.append(f"Missing required test scenario marker: {scenario}")

    # 8. LICENSE check
    license_file = ROOT / "LICENSE"
    if not license_file.is_file() or "MIT License" not in license_file.read_text(encoding="utf-8"):
        errors.append("Root LICENSE file missing or not MIT")

    print(
        f"Scanned {len(all_files)} skill files ({len(md_files)} markdown, "
        f"{link_count} internal links, {len(REQUIRED_SCHEMAS)} schemas)."
    )
    print(f"SKILL.md lines: {len(lines)} | name: {name} | description chars: {len(desc)}")
    for w in warnings:
        print(f"WARN: {w}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        print(f"FAIL: {len(errors)} error(s)")
        return 1
    print("PASS: All ChainForge skill validation checks succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
