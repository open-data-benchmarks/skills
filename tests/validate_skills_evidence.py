#!/usr/bin/env python3
"""Automated inventory, evidence-ledger, copy-hygiene, and supply-chain CI gate
for open-data-benchmarks/skills.

Zero external dependencies (Python 3 standard library only).

Usage:
    python3 tests/validate_skills_evidence.py
    python3 tests/validate_skills_evidence.py --strict
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
README_PATH = ROOT / "README.md"
EVIDENCE_PATH = ROOT / "docs" / "SOURCE-VERIFICATION.md"
FIXTURES_DIR = ROOT / "tests" / "fixtures"
SNAPSHOT_PATH = FIXTURES_DIR / "catalog_snapshot.json"
REGRESSION_PATH = FIXTURES_DIR / "forbidden_regression_cases.json"
VALID_SAMPLE_PATH = FIXTURES_DIR / "valid_skill_sample.md"

SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REF_RE = re.compile(r"\?ref=([A-Za-z0-9_-]+)")
VALID_REF_RE = re.compile(r"^[a-z0-9-]{3,32}$")
APP_LINK_RE = re.compile(r"https://everyinfra\.com/app\?[^\s)\"'<>`]+")
MAX_SKILL_LINES = 500

# Stale EveryInfra catalog numbers that must never reappear as current live counts
STALE_CATALOG_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("stale_catalog_count", re.compile(r"\b(110|121|126|127|138|139|143|145|157|159|160|171|176|178|182|183)[-\s]+platforms?\b", re.I)),
    ("stale_catalog_count", re.compile(r"(?<![,\d])(871|873|944|954|1,?080|1,?142|1,?151|1,?201|1,?232|1,?269|1,?274|1,?581|1,?583|1,?595|1,?606|1,?639|1,?640|1,?713|1,?753|1,?784|1,?785|1,?818|1,?820|1,?826|1,?830|1,?842|1,?844|1,?872|1,?873)\s+(?:structured\s+)?(?:data\s+)?capabilities\b", re.I)),
    ("stale_catalog_count", re.compile(r"156\s+platforms\s*(?:/|and|·)\s*1,?(?:274|583|595)\b", re.I)),
]

FORBIDDEN_COPY_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("forbidden_copy", re.compile(r"\b(vendor_pay_a|vendor_pay_b|legacy_brand_x)\b", re.I)),
    ("forbidden_copy", re.compile(r"\bfailed\s+(?:calls|rows|sync\s+calls)\s+`?\$0`?", re.I)),
    ("forbidden_copy", re.compile(r"\buncharged\s+failures\b", re.I)),
    ("forbidden_copy", re.compile(r"\bempty\s+(?:sync\s+)?results\b", re.I)),
    ("forbidden_copy", re.compile(r"\bSearch\s*&\s*SEO\b", re.I)),
    ("forbidden_copy", re.compile(r"\b5\s+US\s+cents\b", re.I)),
    ("forbidden_copy", re.compile(r"\bpinduoduo\.product_detail\b", re.I)),
]

BINARY_EXTENSIONS = {".exe", ".dll", ".so", ".dylib", ".bin", ".wasm", ".msi", ".pkg"}


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return None, "missing opening --- frontmatter delimiter"
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, "missing closing --- frontmatter delimiter"
    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if not line.strip() or line.strip().startswith("#"):
            continue
        if ":" not in line:
            return None, f"malformed frontmatter line: {line!r}"
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, ""


def scan_text_rules(text: str, *, skip_historical_section: bool = False) -> list[tuple[str, str]]:
    """Return list of (rule_id, detail) violations found in text."""
    violations: list[tuple[str, str]] = []
    target = text
    if skip_historical_section:
        # Exclude lines inside docs/SOURCE-VERIFICATION.md that explicitly document blocked rules
        filtered = []
        for line in text.splitlines():
            if "Fails CI if legacy counts" in line or "blocks inaccurate billing claims" in line:
                continue
            filtered.append(line)
        target = "\n".join(filtered)

    for rule_id, pat in STALE_CATALOG_PATTERNS:
        m = pat.search(target)
        if m:
            violations.append((rule_id, f"matched {m.group(0)!r}"))
    for rule_id, pat in FORBIDDEN_COPY_PATTERNS:
        m = pat.search(target)
        if m:
            violations.append((rule_id, f"matched {m.group(0)!r}"))
    for m in REF_RE.finditer(target):
        val = m.group(1)
        if not VALID_REF_RE.match(val):
            violations.append(("invalid_ref_param", f"?ref={val} violates ^[a-z0-9-]{{3,32}}$"))
    for m in APP_LINK_RE.finditer(target):
        if "ui_locales=en" not in m.group(0):
            violations.append(("bare_app_link", f"{m.group(0)} missing &ui_locales=en"))
    return violations


def run_validation(strict: bool = False) -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Load catalog snapshot fixture
    if not SNAPSHOT_PATH.is_file():
        errors.append(f"Missing fixture: {SNAPSHOT_PATH}")
        return _report(errors, warnings, strict)
    snapshot = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
    expected_count = int(snapshot["expected_skill_count"])
    live_plat = int(snapshot["live_catalog"]["platforms"])
    live_caps = int(snapshot["live_catalog"]["data_capabilities"])
    live_seo = int(snapshot["live_catalog"]["seo_geo_capabilities"])
    live_tools = int(snapshot["live_catalog"]["standalone_ai_search_tools"])

    # 2. Validate every skill directory under skills/
    skill_dirs = sorted([p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")])
    if len(skill_dirs) != expected_count:
        errors.append(f"Inventory mismatch: found {len(skill_dirs)} skill dirs, expected {expected_count}")

    readme_text = README_PATH.read_text(encoding="utf-8")
    for sdir in skill_dirs:
        slug = sdir.name
        if not SLUG_RE.match(slug):
            errors.append(f"[{slug}] invalid directory slug (must match ^[a-z0-9]+(-[a-z0-9]+)*$)")
        sm = sdir / "SKILL.md"
        if not sm.is_file():
            errors.append(f"[{slug}] missing SKILL.md")
            continue
        text = sm.read_text(encoding="utf-8")
        line_count = len(text.splitlines())
        if line_count > MAX_SKILL_LINES:
            errors.append(f"[{slug}] SKILL.md exceeds {MAX_SKILL_LINES} lines ({line_count})")
        meta, err = parse_frontmatter(text)
        if err or meta is None:
            errors.append(f"[{slug}] frontmatter error: {err}")
        else:
            if meta.get("name") != slug:
                errors.append(f"[{slug}] frontmatter name={meta.get('name')!r} != dir {slug!r}")
            desc = meta.get("description", "")
            if len(desc) < 25:
                errors.append(f"[{slug}] frontmatter description too short ({len(desc)} chars)")
        if f"`{slug}`" not in readme_text:
            errors.append(f"[{slug}] missing from README.md catalog table")
        for rule_id, detail in scan_text_rules(text):
            errors.append(f"[{slug}/SKILL.md] {rule_id}: {detail}")

    # 3. Validate README.md & docs/SOURCE-VERIFICATION.md
    for rule_id, detail in scan_text_rules(readme_text):
        errors.append(f"[README.md] {rule_id}: {detail}")
    if f"{live_plat} platforms" not in readme_text or f"{live_caps:,}" not in readme_text:
        errors.append(f"[README.md] missing current live catalog truth ({live_plat} platforms / {live_caps:,})")
    if "docs/SOURCE-VERIFICATION.md" not in readme_text:
        warnings.append("[README.md] does not link to docs/SOURCE-VERIFICATION.md")

    if not EVIDENCE_PATH.is_file():
        errors.append("Missing docs/SOURCE-VERIFICATION.md")
    else:
        ev_text = EVIDENCE_PATH.read_text(encoding="utf-8")
        for token in [str(live_plat), f"{live_caps:,}", str(live_seo), str(live_tools), f"All `{expected_count}` Agent Skills", "**VERIFIED**"]:
            if token not in ev_text:
                errors.append(f"[docs/SOURCE-VERIFICATION.md] missing required verified token: {token!r}")
        for rule_id, detail in scan_text_rules(ev_text, skip_historical_section=True):
            errors.append(f"[docs/SOURCE-VERIFICATION.md] {rule_id}: {detail}")

    # 4. Supply-chain invariant across entire repo (zero node_modules, zero binary executables)
    for path in ROOT.rglob("*"):
        if ".git" in path.parts:
            continue
        if path.is_dir() and path.name == "node_modules":
            errors.append(f"[supply-chain] forbidden bundled directory: {path.relative_to(ROOT)}")
        if path.is_file() and path.suffix.lower() in BINARY_EXTENSIONS:
            errors.append(f"[supply-chain] forbidden binary file: {path.relative_to(ROOT)}")

    # 5. Positive + Negative fixture regression self-test
    valid_sample = VALID_SAMPLE_PATH.read_text(encoding="utf-8")
    vm, verr = parse_frontmatter(valid_sample)
    if verr or not vm or scan_text_rules(valid_sample):
        errors.append(f"[fixtures/valid_skill_sample.md] valid fixture unexpectedly failed: err={verr}, rules={scan_text_rules(valid_sample)}")

    reg = json.loads(REGRESSION_PATH.read_text(encoding="utf-8"))
    for case in reg.get("cases", []):
        hits = [r for r, _ in scan_text_rules(case["text"])]
        if case["expected_rule"] not in hits:
            errors.append(f"[fixtures/regression:{case['id']}] expected rule {case['expected_rule']!r}, got {hits}")

    return _report(errors, warnings, strict, skill_count=len(skill_dirs), reg_count=len(reg.get("cases", [])))


def _report(errors: list[str], warnings: list[str], strict: bool, skill_count: int = 0, reg_count: int = 0) -> int:
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    if errors or (strict and warnings):
        print(f"FAIL: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"PASS: {skill_count} skills validated, {reg_count} negative regression fixtures verified, 0 errors, {len(warnings)} warnings")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true", help="Treat warnings as failures")
    args = ap.parse_args()
    return run_validation(strict=args.strict)


if __name__ == "__main__":
    raise SystemExit(main())
