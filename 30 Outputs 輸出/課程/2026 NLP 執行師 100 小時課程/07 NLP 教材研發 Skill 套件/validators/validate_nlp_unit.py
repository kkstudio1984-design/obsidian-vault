#!/usr/bin/env python3
"""
NLP 2026 100-Hour Practitioner Curriculum — Automated Unit Validator (Skill v1.1)
Checks any archived unit directory or the entire course root for:
  1. Obsidian YAML frontmatter (created, updated, project, tags)
  2. Vault-wide unique filenames
  3. Zero ChatGPT footer artifacts / mojibake
  4. Zero broken [[wikilink]] references across the vault
  5. Complete structural coverage (Chapter 01-12, TD01-TD20, D06-D12, separated Handoff, QA01-QA15)
  6. Zero-error minute-by-minute lesson table arithmetic (total + T/D/P/F/A breakdown)
"""
import argparse
import pathlib
import re
import sys

DEFAULT_VAULT = pathlib.Path(r"D:\Obsidian-vault")
DEFAULT_COURSE = DEFAULT_VAULT / "30 Outputs 輸出" / "課程" / "2026 NLP 執行師 100 小時課程"

# Authoritative MASTER-004 / MASTER-007 unit minute budgets (T, D, P, F, A, TOTAL)
UNIT_BUDGETS = {
    "M01-U01": {"T": 30, "D": 15, "P": 45, "F": 10, "A": 0, "TOTAL": 100},
    "M01-U02": {"T": 10, "D": 10, "P": 45, "F": 10, "A": 5, "TOTAL": 80},
    "M01-U03": {"T": 20, "D": 20, "P": 60, "F": 15, "A": 5, "TOTAL": 120},
    "M02-U01": {"T": 20, "D": 10, "P": 45, "F": 5, "A": 0, "TOTAL": 80},
    "M02-U02": {"T": 10, "D": 15, "P": 60, "F": 10, "A": 5, "TOTAL": 100},
    "M02-U03": {"T": 20, "D": 10, "P": 60, "F": 5, "A": 5, "TOTAL": 100},
    "M02-U04": {"T": 10, "D": 15, "P": 45, "F": 5, "A": 5, "TOTAL": 80},
    "M03-U01": {"T": 15, "D": 15, "P": 50, "F": 10, "A": 0, "TOTAL": 90},
    "M03-U02": {"T": 10, "D": 15, "P": 55, "F": 5, "A": 5, "TOTAL": 90},
    "M03-U03": {"T": 10, "D": 15, "P": 60, "F": 10, "A": 5, "TOTAL": 100},
    "M03-U04": {"T": 10, "D": 10, "P": 45, "F": 10, "A": 5, "TOTAL": 80},
    "M04-U01": {"T": 25, "D": 15, "P": 70, "F": 10, "A": 0, "TOTAL": 120},
    "M04-U02": {"T": 20, "D": 15, "P": 70, "F": 10, "A": 5, "TOTAL": 120},
    "M04-U03": {"T": 20, "D": 15, "P": 70, "F": 10, "A": 5, "TOTAL": 120},
    "M04-U04": {"T": 30, "D": 10, "P": 65, "F": 10, "A": 5, "TOTAL": 120},
    "M04-U05": {"T": 30, "D": 15, "P": 60, "F": 10, "A": 5, "TOTAL": 120},
    "M04-U06": {"T": 20, "D": 25, "P": 55, "F": 15, "A": 5, "TOTAL": 120},
    "M05-U01": {"T": 20, "D": 15, "P": 75, "F": 10, "A": 0, "TOTAL": 120},
    "M05-U02": {"T": 15, "D": 15, "P": 75, "F": 10, "A": 5, "TOTAL": 120},
    "M05-U03": {"T": 25, "D": 20, "P": 60, "F": 10, "A": 5, "TOTAL": 120},
    "M06-U01": {"T": 15, "D": 15, "P": 50, "F": 10, "A": 0, "TOTAL": 90},
    "M06-U02": {"T": 15, "D": 25, "P": 90, "F": 15, "A": 5, "TOTAL": 150},
    "M06-U03": {"T": 10, "D": 20, "P": 65, "F": 10, "A": 5, "TOTAL": 110},
    "M06-U04": {"T": 10, "D": 25, "P": 80, "F": 10, "A": 5, "TOTAL": 130},
    "M06-U05": {"T": 10, "D": 20, "P": 75, "F": 10, "A": 5, "TOTAL": 120},
    "M07-U01": {"T": 15, "D": 15, "P": 75, "F": 15, "A": 0, "TOTAL": 120},
    "M07-U02": {"T": 10, "D": 15, "P": 60, "F": 10, "A": 5, "TOTAL": 100},
    "M07-U03": {"T": 10, "D": 20, "P": 75, "F": 10, "A": 5, "TOTAL": 120},
    "M07-U04": {"T": 10, "D": 25, "P": 80, "F": 10, "A": 5, "TOTAL": 130},
    "M07-U05": {"T": 20, "D": 20, "P": 70, "F": 15, "A": 5, "TOTAL": 130},
    "M08-U01": {"T": 15, "D": 20, "P": 70, "F": 10, "A": 5, "TOTAL": 120},
    "M08-U02": {"T": 10, "D": 20, "P": 75, "F": 10, "A": 5, "TOTAL": 120},
    "M08-U03": {"T": 15, "D": 15, "P": 55, "F": 10, "A": 5, "TOTAL": 100},
    "M08-U04": {"T": 15, "D": 20, "P": 70, "F": 10, "A": 5, "TOTAL": 120},
    "M08-U05": {"T": 20, "D": 20, "P": 60, "F": 15, "A": 5, "TOTAL": 120},
    "M08-U06": {"T": 45, "D": 15, "P": 60, "F": 15, "A": 5, "TOTAL": 140},
    "M09-U01": {"T": 10, "D": 20, "P": 75, "F": 10, "A": 5, "TOTAL": 120},
    "M09-U02": {"T": 15, "D": 20, "P": 85, "F": 15, "A": 5, "TOTAL": 140},
    "M09-U03": {"T": 20, "D": 15, "P": 50, "F": 10, "A": 5, "TOTAL": 100},
    "M10-U01": {"T": 15, "D": 15, "P": 55, "F": 5, "A": 5, "TOTAL": 95},
    "M10-U02": {"T": 15, "D": 10, "P": 45, "F": 10, "A": 5, "TOTAL": 85},
    "M10-U03": {"T": 10, "D": 15, "P": 45, "F": 5, "A": 5, "TOTAL": 80},
    "M10-U04": {"T": 10, "D": 15, "P": 45, "F": 5, "A": 5, "TOTAL": 80},
    "M10-U05": {"T": 10, "D": 15, "P": 50, "F": 5, "A": 5, "TOTAL": 85},
    "M10-U06": {"T": 15, "D": 15, "P": 50, "F": 5, "A": 5, "TOTAL": 90},
    "M10-U07": {"T": 15, "D": 15, "P": 40, "F": 10, "A": 5, "TOTAL": 85},
    "M11-U01": {"T": 15, "D": 15, "P": 55, "F": 10, "A": 5, "TOTAL": 100},
    "M11-U02": {"T": 10, "D": 20, "P": 65, "F": 10, "A": 5, "TOTAL": 110},
    "M11-U03": {"T": 10, "D": 20, "P": 65, "F": 10, "A": 5, "TOTAL": 110},
    "M11-U04": {"T": 25, "D": 10, "P": 65, "F": 15, "A": 5, "TOTAL": 120},
    "M11-U05": {"T": 50, "D": 10, "P": 20, "F": 10, "A": 10, "TOTAL": 100},
    "M12-U01": {"T": 10, "D": 20, "P": 60, "F": 25, "A": 5, "TOTAL": 120},
    "M12-U02": {"T": 10, "D": 20, "P": 60, "F": 25, "A": 5, "TOTAL": 120},
    "M12-U03": {"T": 15, "D": 20, "P": 55, "F": 25, "A": 5, "TOTAL": 120},
    "M12-U04": {"T": 5, "D": 5, "P": 35, "F": 15, "A": 60, "TOTAL": 120},
}

BAD_TOKENS = [
    "ChatGPT 可以出錯",
    "ChatGPT can make mistakes",
    "複製程式碼",
    "分享此對話",
    "此回應是否有幫助",
    "\ufffd",
]


def build_vault_index(vault: pathlib.Path):
    name_map = {}
    for p in vault.rglob("*.md"):
        name_map.setdefault(p.stem, []).append(p)
    return name_map


def validate_course(vault: pathlib.Path, course_root: pathlib.Path):
    name_map = build_vault_index(vault)
    errors = []
    checked = 0

    target_files = sorted(course_root.rglob("*.md"))
    for md_path in target_files:
        checked += 1
        rel = md_path.relative_to(course_root)
        txt = md_path.read_text(encoding="utf-8")

        # 1. Unique filename across vault
        if len(name_map.get(md_path.stem, [])) != 1:
            errors.append(f"DUPLICATE_FILENAME: {md_path.stem} ({rel})")

        # 2. YAML frontmatter check
        fm = re.match(r"^---\n(.*?)\n---\n", txt, re.DOTALL)
        if not fm:
            errors.append(f"MISSING_YAML: {rel}")
        else:
            fm_body = fm.group(1)
            for key in ("created:", "updated:", "project:", "tags:"):
                if key not in fm_body:
                    errors.append(f"YAML_MISSING_{key}: {rel}")

        # 3. Footer garbage / mojibake
        for tok in BAD_TOKENS:
            if tok in txt:
                errors.append(f"FOOTER_GARBAGE({tok}): {rel}")

        # 4. Wikilinks check
        for m in re.finditer(r"\[\[([^\]|#]+)", txt):
            target = m.group(1).strip()
            if target not in name_map:
                errors.append(f"BROKEN_WIKILINK([[{target}]]): {rel}")

        # 5. Unit-specific structural & minute-math checks (for generated unit notes)
        unit_m = re.search(r"(M\d{2}-U\d{2})", md_path.name)
        if unit_m and "Golden Samples" in str(rel) or (unit_m and "03 模組教材" in str(rel)):
            uid = unit_m.group(1)
            name = md_path.name
            if "學員正式講義" in name:
                miss = [f"Chapter {i:02d}" for i in range(1, 13) if f"Chapter {i:02d}" not in txt]
                if miss:
                    errors.append(f"MISSING_CHAPTERS({miss}): {rel}")
            elif "講師教案" in name:
                miss_td = [f"TD{i:02d}" for i in range(1, 21) if f"TD{i:02d}" not in txt]
                if miss_td:
                    errors.append(f"MISSING_TD({miss_td}): {rel}")
                if uid in UNIT_BUDGETS:
                    rows = []
                    for line in txt.splitlines():
                        sline = line.strip()
                        rm = re.match(
                            r"^(?:\|\s*)?(\d{2,3}[–\-~]\d{2,3})(?:\s*\|\s*|\t)(\d+)(?:\s*\|\s*|\t)([^|\t]+)(?:\s*\|\s*|\t)([TDPFA])(?:\s*\||\t|$)",
                            sline,
                        )
                        rm_alt = re.match(
                            r"^(?:\|\s*)?(\d{2,3}[–\-~]\d{2,3})(?:\s*\|\s*|\t)(\d+)(?:\s*\|\s*|\t)([TDPFA])(?:\s*\|\s*|\t)([^|\t]+)(?:\s*\||\t|$)",
                            sline,
                        )
                        if rm:
                            rows.append((rm.group(1), int(rm.group(2)), rm.group(4)))
                        elif rm_alt:
                            rows.append((rm_alt.group(1), int(rm_alt.group(2)), rm_alt.group(3)))
                    by_cat = {"T": 0, "D": 0, "P": 0, "F": 0, "A": 0}
                    for _, mins, cat in rows:
                        by_cat[cat] += mins
                    total = sum(by_cat.values())
                    exp = UNIT_BUDGETS[uid]
                    ok = (total == exp["TOTAL"]) and all(by_cat[c] == exp[c] for c in by_cat)
                    print(f"[MINUTE CHECK] {uid}: rows={len(rows)}, total={total}/{exp['TOTAL']}, by_cat={by_cat}, ok={ok}")
                    if not ok:
                        errors.append(f"MINUTE_MATH_ERROR({uid}): got {by_cat} total={total} vs {exp}")
            elif "檢核卡" in name:
                miss_d = [f"D{i:02d}" for i in range(6, 13) if f"D{i:02d}" not in txt]
                if miss_d:
                    errors.append(f"MISSING_D06_D12({miss_d}): {rel}")
            elif "QA審查報告" in name:
                miss_qa = [f"QA{i:02d}" for i in range(1, 16) if f"QA{i:02d}" not in txt]
                if miss_qa:
                    errors.append(f"MISSING_QA({miss_qa}): {rel}")

    print(f"\nValidated {checked} markdown files under {course_root.name}.")
    print(f"Total errors: {len(errors)}")
    for e in errors:
        print("  ERROR:", e)
    return 1 if errors else 0


def main():
    parser = argparse.ArgumentParser(description="Validate NLP 2026 curriculum Obsidian vault notes.")
    parser.add_argument("--vault", type=pathlib.Path, default=DEFAULT_VAULT)
    parser.add_argument("--course", type=pathlib.Path, default=DEFAULT_COURSE)
    args = parser.parse_args()
    sys.exit(validate_course(args.vault, args.course))


if __name__ == "__main__":
    main()
