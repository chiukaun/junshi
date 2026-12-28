"""查原文：python3 tools/find.py 關鍵字1 關鍵字2 ⋯ [--top 15] [--book 論語]
每段至少對上一個關鍵字；對上越多排越前面。異體字、標點不影響比對。"""
import argparse, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load, norm, VARIANTS

ap = argparse.ArgumentParser()
ap.add_argument("terms", nargs="+")
ap.add_argument("--top", type=int, default=15)
ap.add_argument("--book")
ap.add_argument("--width", type=int, default=90, help="長段落只印關鍵字前後幾個字")
a = ap.parse_args()
terms = [(t, norm(t)) for t in a.terms]
hits = []
for book, title, sec, ln, text, rel in load():
    if a.book and a.book not in book:
        continue
    n = norm(text)
    got = [t for t, nt in terms if nt and nt in n]
    if got:
        hits.append((len(got), -len(text), book, title, sec, ln, text, rel, got))
hits.sort(key=lambda h: (-h[0], -h[1]))
if not hits:
    print("找不到：典籍裡沒有段落含這些詞。換古文的說法再查（例：背叛→叛、二心；老闆→君、上）")
for k, _, book, title, sec, ln, text, rel, got in hits[: a.top]:
    where = f"《{book}・{title}》" if book != title else f"《{book}》"
    if sec:
        where += f" {sec}"
    show = text
    if len(text) > a.width * 2:
        first = got[0]
        nt = "".join(VARIANTS.get(c, c) for c in text)
        i = max(nt.find(first[0]) if first else 0, 0)
        for t in got:
            j = nt.find("".join(VARIANTS.get(c, c) for c in t))
            if j >= 0:
                i = j; break
        s, e = max(0, i - a.width), min(len(text), i + a.width)
        show = ("⋯" if s else "") + text[s:e] + ("⋯" if e < len(text) else "")
    print(f"■ {where}　對上：{'、'.join(got)}　（{rel} 第 {ln} 行）\n  {show}\n")
print(f"共 {len(hits)} 段，印前 {min(len(hits), a.top)} 段。要看全段跟上下文，打開括號裡的檔案看那一行。")
