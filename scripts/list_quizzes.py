#!/usr/bin/env python3
"""公開リポジトリ内のクイズHTMLを集めて、一覧(JSON)として標準出力に出す。
使い方: python3 scripts/list_quizzes.py <リポジトリのパス> <公開URLの先頭>"""
import json, re, sys
from pathlib import Path
from urllib.parse import quote

root = Path(sys.argv[1]).resolve()
base = sys.argv[2].rstrip("/") + "/"
SKIP = {"index.html", "random.html"}
KIND = {
    "panel": "パネルクイズ",
    "mosaic": "モザイククイズ",
    "zatsugaku": "雑学クイズ",
    "tegakari": "手がかりクイズ",
    "shunkan/coin": "瞬間クイズ（硬貨）",
    "shunkan/coinhard": "瞬間クイズ（硬貨難）",
    "shunkan/counthard": "瞬間クイズ（数える難）",
    "shunkan/count": "瞬間クイズ（数）",
    "shunkan/missing": "瞬間クイズ（間違い探し）",
}
rows = []
for html in sorted(root.rglob("*.html")):
    rel = html.relative_to(root)
    if html.name in SKIP or "回答" in rel.parts or rel.parts[0].startswith("."):
        continue
    folder = "/".join(rel.parts[:-1])
    kind = KIND.get(folder, folder)
    m = re.search(r"<title>(.*?)</title>", html.read_text(encoding="utf-8"), re.S)
    title = m.group(1).strip() if m else html.stem
    rows.append({"kind": kind, "title": title, "url": base + quote(rel.as_posix())})
print(json.dumps(rows, ensure_ascii=False, indent=1))
