"""Build the two reading guides and CSV from overlap.json. Python 3.10+, stdlib."""
import argparse
import csv
import io
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
FIELDS = ("id title url year group group_zh group_en tier tags zh en "
          "gap_zh gap_en review locator").split()
TIERS = {
    "direct": ("直接先例", "Direct precedent"),
    "partial": ("部分重合", "Partial overlap"),
    "background": ("理论与方法背景", "Theoretical and methodological background"),
}
REVIEWS = {
    "passage": ("段落", "Passage"),
    "abstract": ("摘要", "Abstract"),
    "reference": ("规范和讲义", "Reference or lecture notes"),
    "secondary": ("二手", "Secondary source"),
    "lead": ("待核线索", "Unverified lead"),
}
FIRST = ("FC-05", "FC-07", "FC-13", "AI-TR1", "AI-TR8", "AI-N3", "DLG-05", "DLG-07", "PS-L10")


def read_groups():
    rows = json.loads((ROOT / "overlap.json").read_text(encoding="utf-8-sig"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty array of entries")
    groups, ids = {}, set()
    for n, row in enumerate(rows, 1):
        if not isinstance(row, dict) or not set(FIELDS).issubset(row):
            raise ValueError(f"Missing fields in entry {n}")
        if any(not isinstance(row[k], str) for k in FIELDS if k != "tags"):
            raise ValueError(f"Expected text fields in entry {n}")
        key = row["id"].lower()
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key) or key in ids:
            raise ValueError(f"Invalid or duplicate ID in entry {n}")
        ids.add(key)
        if row["tier"] not in TIERS or row["review"] not in REVIEWS:
            raise ValueError(f"Unknown tier or review level for {key}")
        if not isinstance(row["tags"], list) or not all(isinstance(t, str) for t in row["tags"]):
            raise ValueError(f"Expected an array of tags for {key}")
        url = urlsplit(row["url"])
        if url.scheme not in ("https", "http") or not url.netloc:
            raise ValueError(f"Invalid source URL for {key}")
        members = groups.setdefault(row["group"], [])
        if members and any(row[k] != members[0][k] for k in ("group_zh", "group_en")):
            raise ValueError(f"Inconsistent group title for {key}")
        members.append(row)
    return list(groups.values())


def csv_text(entries):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, FIELDS, extrasaction="ignore")
    writer.writeheader()
    for row in entries:
        writer.writerow({**row, "tags": json.dumps(row["tags"], ensure_ascii=False)})
    return out.getvalue()


def label(text):
    return re.sub(r"([\[\]\\])", r"\\\1", text)


def markdown(groups, entries, lang):
    en = lang == "en"
    ids = {r["id"] for r in entries}
    first = " · ".join(f"[{k}](#{k.lower()})" for k in FIRST if k in ids)
    total = len(entries)
    if en:
        lines = [
            "# Prior work and open tests · AI Intuition Index",
            "[Index](../INDEX.en.md) · [中文](OVERLAP.md) · [Search the index]",
            "## How to read the index",
            f"This targeted search through 2026-12-12 covers **{total} entries**. "
            "Read the result alongside the remaining test. A direct precedent covers a specific "
            "mechanism or a strong comparison. The labels do not establish a complete solution, "
            "a similarity percentage or a claim to priority.",
            "Remove the AI- prefix to look up an ID in the [AI catalogue](SOURCES.en.md). "
            "Remove PS- for the [interdisciplinary sources](neurosis-sources.csv). "
            "Clinical and philosophical concepts alone provide no experimental evidence about AI.",
        ]
    else:
        lines = [
            "# 研究先例与待检验问题 · AI直觉索引",
            "[总索引](../INDEX.md) · [English](OVERLAP.en.md) · [在线检索]",
            "## 怎样读这份索引",
            f"截至 2026-12-12 的定向检索，共 **{total} 条**。请对照阅读已有结果和待检验项。"
            "直接先例指已经研究过某个具体机制或给出强对照。分级不说明完整问题已经解决，"
            "也无法据此计算查重率或认定首创。",
            "去掉 AI- 前缀可查[原 AI 研究表](SOURCES.md)，去掉 PS- 前缀可查[跨学科原表](neurosis-sources.csv)。"
            "临床与哲学概念本身不能充当 AI 实验证据。",
        ]
    lines[1] += "(https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work) · [CSV](overlap.csv) · [JSON](overlap.json)"
    lines.insert(2, ("> **Twinkle** · Can a model anticipate which information and computations "
                     "will determine success or failure before it solves a problem?") if en else
                 "> **Twinkle** · 模型能否在求解之前，预判哪些信息和计算将决定求解的成败？")
    lines.append((
        "FC covers gain prediction, LA the lookahead review and adjacent work, DLG joint inquiry, "
        "ARC and REF earlier technical readings, and FM and PG public formal or engineering records. "
        "We count reading entries. Two dated lectures can belong to one volume. Preprints are grouped "
        "by arXiv ID. Years can refer to the first posting or to the edition used. A blank year is unconfirmed."
    ) if en else (
        "FC 收录收益预测，LA 收录前瞻选取和相邻工作，DLG 收录协作研究，ARC 与 REF 补入早期技术文献，"
        "FM 与 PG 指向公开形式化范围或工程记录。这里按阅读条目计数，同卷的不同讲次可以单列，"
        "同一 arXiv 编号的版本合并。年份取首次发布或所引版本，未确认时留空。"
    ))
    lines.append((
        "To reproduce the [CSV and both pages](build_overlap.py), run "
        "`python -I -B index/build_overlap.py --check` from the repository root. "
        "To regenerate them after editing the JSON, omit `--check`."
    ) if en else (
        "在仓库根目录运行 `python -I -B index/build_overlap.py --check`，可核验 [CSV 与双语目录](build_overlap.py) "
        "是否与主表一致。修改 JSON 后去掉 `--check` 即可重新生成。"
    ))
    if first:
        lines.append(("**Start here**  " if en else "**优先阅读**　") + first)
    for field, labels, heading in [
        ("tier", TIERS, "Overlap" if en else "重合程度"),
        ("review", REVIEWS, "Evidence reviewed" if en else "核对范围"),
    ]:
        counts = Counter(row[field] for row in entries)
        lines.append(f"**{heading}**　" + " · ".join(
            f"{names[en]} {counts[k]}" for k, names in labels.items()))
    lines.append("## Contents" if en else "## 目录")
    names = [label(g[0]["group_" + lang]) for g in groups]
    lines.append("\n".join(f"- [{names[i-1]}](#group-{i:02d}) ({len(g)})"
                           for i, g in enumerate(groups, 1)))
    for i, group in enumerate(groups, 1):
        lines.extend([f'<a name="group-{i:02d}"></a>', f"## {names[i-1]} ({len(group)})"])
        for r in group:
            url = r["url"].replace(" ", "%20").replace("(", "%28").replace(")", "%29")
            title = f'[{label(r["title"])}]({url})'
            meta = " · ".join(x for x in [r["year"], TIERS[r["tier"]][en],
                                           REVIEWS[r["review"]][en]] if x)
            lines.extend([
                "### " + r["id"], title + " · " + meta,
                ("**Finding or proposal**  " if en else "**研究内容**　") + r[lang],
                ("**Open test**  " if en else "**差别与检验**　") + r["gap_" + lang],
                ("**Source location**  " if en else "**原文定位**　") + r["locator"],
            ])
    return "\n\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check for missing or stale outputs without writing")
    args = parser.parse_args()
    try:
        groups = read_groups()
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    entries = [r for group in groups for r in group]
    outputs = {
        "overlap.csv": csv_text(entries),
        "OVERLAP.md": markdown(groups, entries, "zh"),
        "OVERLAP.en.md": markdown(groups, entries, "en"),
    }
    stale = []
    for name, content in outputs.items():
        path = ROOT / name
        if not path.is_file() or path.read_bytes() != content.encode("utf-8"):
            if args.check:
                stale.append(name)
            else:
                path.write_bytes(content.encode("utf-8"))
    if stale:
        raise SystemExit("Missing or outdated files — " + ", ".join(stale))
    print(f"OK — {len(entries)} entries, {len(groups)} groups, {len(outputs)} outputs")


if __name__ == "__main__":
    main()
