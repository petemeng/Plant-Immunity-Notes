"""Generate the two history directories and single-tab navigation from the reviewed catalog.

Run with --check to detect stale directory/navigation output and missing profiles.
The checks cover publishing structure, not scientific accuracy.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "  # BEGIN HISTORY CATALOG\n"
END = "  # END HISTORY CATALOG\n"


def directory(kind, records):
    genes = kind == "genes"
    title = "经典基因研究史" if genes else "课题组研究脉络"
    intro = (
        "本系列以基因、蛋白家族或核心功能模块为单位，追踪从遗传表型、分子克隆到结构机制与模型修订的完整证据链。"
        "每篇包含关键发现年表、代表性原始研究的逻辑拆解、科学问题演进对比及四道折叠自测题。"
        if genes else
        "本系列按研究方向梳理国际与中国代表性课题组的学术脉络，围绕核心科学问题的提出、实验体系突破与模型更新展开。"
        "每篇包含代表论文年表、阶段性关键突破拆解、合作归属说明及四道折叠自测题。"
    )
    parts = [f"# {title}（{len(records)} 篇）\n\n{intro}\n",
             "[科学史总导览](../index.md) · [跨主题发现年表](../timeline.md) · [资料与署名规则](../sources-and-attribution.md)\n"]
    if genes:
        parts.append("初次阅读建议从 [FLS2](FLS2.md)、[RIN4](RIN4.md)、[ZAR1](ZAR1.md) 与 [NPR1](NPR1.md) 开始；希望体会科学模型自我修正的过程，推荐阅读 [水稻 Pi-ta](Pi-ta.md)、[水稻 XA21](XA21.md) 与 [MPK3/MPK6](MPK3-MPK6.md)。\n")
    else:
        parts.append("希望理解学科奠基脉络，可读 [Boller](Boller.md)、[Baker](Baker.md)、[Dangl](Dangl.md) 与 [Staskawicz](Staskawicz.md)；希望追踪长期问题的持续攻坚，可读 [董欣年](Dong-Xinnian.md)、[Parker](Parker.md)、[周俭民](Zhou-Jianmin.md) 与 [柴继杰](Chai-Jijie.md)。\n")
    parts.append('<div class="history-tools" hidden>\n<label for="history-filter">筛选本系列目录</label>\n<input id="history-filter" type="search" placeholder="输入名称、基因或研究方向" autocomplete="off">\n<p id="history-filter-status" role="status" aria-live="polite"></p>\n</div>\n')
    groups = defaultdict(list)
    for record in records:
        groups[record[2]].append(record)
    for category, group in groups.items():
        table = f"## {category}\n\n| {'基因或模块' if genes else '课题组脉络'} | 核心阅读焦点 |\n|---|---|\n"
        table += "".join(f"| [{name}]({slug}.md) | {focus} |\n" for slug, name, _, focus in group)
        parts.append(table)
    other = "[课题组研究脉络](../labs/index.md)" if genes else "[经典基因研究史](../genes/index.md)"
    parts.append(f"## 延伸阅读建议\n\n读完单篇后，可尝试用“核心问题—关键对照—认知转折—适用范围”四句话做读书小结，并沿文末配对链接对照阅读{other}。\n")
    return "\n".join(parts)


def navblock(data):
    lines = [START.rstrip("\n")]
    # Tab 1: classic gene & module histories
    lines += [
        f"  - 经典基因史 ({len(data['genes'])}篇):",
        "      - 基因与模块目录 (可检索): history/genes/index.md",
        "      - 科学史总导览与配对阅读: history/index.md",
        "      - 跨主题发现年表: history/timeline.md",
    ]
    gene_groups = defaultdict(list)
    for record in data["genes"]:
        gene_groups[record[2]].append(record)
    for category, records in gene_groups.items():
        lines.append(f"      - {category}:")
        for slug, name, _, _ in records:
            lines.append(f"          - {name}: history/genes/{slug}.md")

    # Tab 2: representative laboratory histories
    lines += [
        f"  - 课题组脉络 ({len(data['labs'])}篇):",
        "      - 课题组目录 (可检索): history/labs/index.md",
        "      - 资料与署名规则: history/sources-and-attribution.md",
    ]
    lab_groups = defaultdict(list)
    for record in data["labs"]:
        lab_groups[record[2]].append(record)
    for category, records in lab_groups.items():
        lines.append(f"      - {category}:")
        for slug, name, _, _ in records:
            lines.append(f"          - {name}: history/labs/{slug}.md")

    lines.append(END.rstrip("\n"))
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = json.loads((ROOT / "data/history-catalog.json").read_text(encoding="utf-8"))
    errors = []
    for kind in ("genes", "labs"):
        records = data[kind]
        if len({r[0] for r in records}) != len(records):
            errors.append(f"Duplicate slug: {kind}")
        output = directory(kind, records)
        path = ROOT / "docs/history" / kind / "index.md"
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != output:
                errors.append(f"Stale directory: {path}")
            actual = {p.name for p in path.parent.glob("*.md")}
            for slug, *_ in records:
                if slug + ".md" not in actual:
                    errors.append(f"Missing or wrong-case profile: {kind}/{slug}.md")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(output, encoding="utf-8")
    config = ROOT / "mkdocs.yml"
    old = config.read_text(encoding="utf-8-sig")
    if START in old:
        before, rest = old.split(START, 1)
        _, after = rest.split(END, 1)
        new = before + navblock(data) + after
    else:
        marker = "  - 附录与索引:\n"
        if marker not in old:
            raise SystemExit("Missing navigation insertion point")
        new = old.replace(marker, navblock(data) + marker, 1)
    if args.check:
        if old != new:
            errors.append("Stale history navigation")
    else:
        config.write_text(new, encoding="utf-8")
    if errors:
        raise SystemExit("\n".join(errors))
    print(json.dumps({"genes": len(data["genes"]), "labs": len(data["labs"]), "mode": "checked" if args.check else "generated"}))


if __name__ == "__main__":
    main()
