# -*- coding: utf-8 -*-
"""统计八路API共同成功且人工确定的1025格人工参考中出现的字符、Unicode码位及频次。

口径与 reports/api-benchmark-20261109-v10-final 的评分一致：
- 参考 = 模型识别结果.csv 的 human_reference 列；
- 1025格 = 八路模型全部 status=success 且 reference_uncertain=False 的来源格；
- NFD 分解后计数，排除空白（U+0020/U+00A0）与零宽空格（U+200B）；
- 类别按项目口径：上标调值数字、附标（含送气' U+2018 与儿化钩 U+02DE）、
  基字母（IPA及希腊字母）、汉字说明、其他标点。

输出 reports/reference-ipa-inventory-20261113/符号频次.csv（UTF-8 BOM），
并打印与评分分母（10840字符 = 5221字母 + 674附标 + 4917调值 + 19汉字 + 9标点）的对账。
默认只读来源CSV，不修改任何数据。
"""
from __future__ import annotations

import csv
import sys
import unicodedata as ud
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "reports" / "api-benchmark-20261109-v10-final" / "模型识别结果.csv"
OUT_DIR = ROOT / "reports" / "reference-ipa-inventory-20261113"
OUT_CSV = OUT_DIR / "符号频次.csv"

EXPECTED_CELLS = 1025
EXPECTED_TOTAL = 10840
EXPECTED_UNITS = {"调值数字": 4917, "附标": 674, "基字母": 5221, "汉字": 19, "其他标点": 9}
TONE_DIGITS = "¹²³⁴⁵"
DIACRITIC_EXTRA = {"\u2018", "\u02de"}  # 送气撇号、儿化钩：非组合字符，项目按附标口径
ZERO_WIDTH = {"\u200b", "\u200c", "\u200d", "\ufeff"}
CATEGORY_ORDER = ["调值数字", "附标", "基字母", "汉字", "其他标点"]


def classify(ch: str) -> str:
    if ch in TONE_DIGITS:
        return "调值数字"
    cat = ud.category(ch)
    if cat in ("Mn", "Mc", "Me") or ch in DIACRITIC_EXTRA:
        return "附标"
    cp = ord(ch)
    if 0x3400 <= cp <= 0x9FFF or 0xF900 <= cp <= 0xFAFF:
        return "汉字"
    if cat.startswith("L"):
        return "基字母"
    return "其他标点"


def load_common_reference() -> tuple[list[str], dict[str, tuple[str, bool]]]:
    success: dict[str, set[str | None]] = {}
    refs: dict[str, tuple[str, bool]] = {}
    with RESULTS.open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            rid = row["record_id"]
            success.setdefault(rid, set()).add(
                row["model_id"] if row["status"] == "success" else None
            )
            refs[rid] = (row["human_reference"], row["reference_uncertain"] == "True")
    common = [
        rid
        for rid, models in success.items()
        if None not in models and len(models) == 8 and refs[rid][1] is False
    ]
    return common, refs


def main() -> int:
    common, refs = load_common_reference()
    if len(common) != EXPECTED_CELLS:
        print(f"共同成功格数 {len(common)} != 预期 {EXPECTED_CELLS}，停止。")
        return 1

    counts: Counter[str] = Counter()
    excluded: Counter[str] = Counter()
    for rid in common:
        for ch in ud.normalize("NFD", refs[rid][0]):
            if ch.isspace() or ch in ZERO_WIDTH:
                excluded[ch] += 1
                continue
            counts[ch] += 1

    grouped: dict[str, list[tuple[str, int]]] = {c: [] for c in CATEGORY_ORDER}
    for ch, n in counts.items():
        grouped[classify(ch)].append((ch, n))
    for items in grouped.values():
        items.sort(key=lambda x: (-x[1], ord(x[0])))

    totals = {c: sum(n for _, n in items) for c, items in grouped.items()}
    total = sum(totals.values())

    if total != EXPECTED_TOTAL:
        print(f"总字符数 {total} != 预期 {EXPECTED_TOTAL}，停止，不写输出。")
        return 1
    for cat, expected in EXPECTED_UNITS.items():
        if totals[cat] != expected:
            print(f"{cat}合计 {totals[cat]} != 预期 {expected}，停止，不写输出。")
            return 1

    OUT_DIR.mkdir(exist_ok=True)
    with OUT_CSV.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["类别", "字符", "码位", "Unicode名称", "频次"])
        for cat in CATEGORY_ORDER:
            for ch, n in grouped[cat]:
                writer.writerow(
                    [cat, ch, f"U+{ord(ch):04X}", ud.name(ch, ""), n]
                )

    print(f"1025格参考符号统计完成 -> {OUT_CSV}")
    print(f"总字符数（排除空白后）: {total} = " + " + ".join(
        f"{totals[c]} {c}" for c in CATEGORY_ORDER
    ))
    print(f"不同字符种数: {len(counts)}；排除空白: " + ", ".join(
        f"U+{ord(c):04X}×{n}" for c, n in sorted(excluded.items(), key=lambda x: -x[1])
    ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
