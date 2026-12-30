"""比對引文：把回覆從 stdin 餵進來，或給檔名。
python3 tools/verify.py 回覆.md
回覆裡每一段引文的寫法：
  出處那一行用《書・篇》開頭（三字經寫《三字經》，論語接章號），下一行起用 > 開頭貼原文
引文中間省略用「⋯⋯」，每一截至少四個字，都要在同一段原文裡、照順序出現。
只比對字跟出處，不判斷意思；省略號有沒有剪出原文沒有的意思，要人讀。
全部通過印「全部通過」、回傳 0；有一條沒過印出哪條、回傳 1。"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load, norm

if len(sys.argv) > 1 and sys.argv[1] != "-":
    if not os.path.isfile(sys.argv[1]):
        print(f"找不到檔案：{sys.argv[1]}"); sys.exit(1)
    src = open(sys.argv[1], encoding="utf-8").read()
else:
    src = sys.stdin.read()
rows = load()
D = dict(zip("〇一二三四五六七八九", range(10)))
def cn(s):
    """二二、二十二 都是 22；十二是 12；十是 10"""
    if "十" in s:
        a, _, b = s.partition("十")
        return (D.get(a, 1) if a else 1) * 10 + (D.get(b, 0) if b else 0)
    n = 0
    for c in s:
        n = n * 10 + D.get(c, 0)
    return n
def zhang_num(z):
    a, _, b = z.partition("之")
    return (cn(a), cn(b)) if b else None

BOOKS = sorted({r[0] for r in rows})

def paras_for(book, part, zhang=None, sec=None):
    """回傳 (這個出處底下的每一段原文（正規化）, 錯誤說明)。zhang 是論語章號，例：四之五"""
    book = {"周易": "易經"}.get(book, book)
    if book not in BOOKS:
        return None, f"書庫沒有《{book}》"
    if not part and book != "三字經":
        return None, "沒寫篇名，要寫《書名・篇名》"
    if part and book == "易經":
        part = re.sub(r"(?<=.)卦$", "", part)
    inbook = [r for r in rows if r[0] == book]
    sel = [r for r in inbook if part is None or norm(r[1]) == norm(part)]
    if not sel and book == "鬼谷子":
        # 《鬼谷子・捭闔第一》：小節名當篇名寫也認
        sel = [r for r in inbook if norm(r[2]) == norm(part)]
    if not sel and part:
        # 《論語・學而》對「學而第一」：篇名寫開頭幾個字也認，但只能對到一篇
        sel = [r for r in inbook if norm(r[1]).startswith(norm(part))]
        names = sorted({r[1] for r in sel})
        if len(names) > 1:
            return None, f"篇名對到好幾篇（{'、'.join(names)}），寫完整"
    if not sel:
        return None, "篇名查不到"
    if book == "論語":
        if not zhang:
            return None, "論語要寫章號（例：四之五）"
        sel = [r for r in sel if zhang_num(r[2]) == zhang_num(zhang)]
        if not sel:
            return None, "章號查不到"
    elif sec and book != "三字經":
        if book == "易經":
            hit = [r for r in sel if r[2] == sec or r[2] == sec + "象" or (sec == "象" and r[2].endswith("象"))]
            if not hit and sec.endswith("象"):
                hit = [r for r in sel if r[2] == "象"]  # 乾卦的小象併在「象」那一節
            must = True
        else:
            hit = [r for r in sel if r[2] == sec]
            must = book == "鬼谷子" or any(r[2] == sec for r in inbook)
        if hit:
            sel = hit
        elif must:
            return None, f"小節「{sec}」不在這一篇"
    return [norm(r[4]) for r in sel], None

QUOTE = re.compile(r"「([^「」]+)」")
MARK = re.compile(r"((原文|原句|原話|書上|書裡|古書)[^「」，。；]{0,3}|》[^「」，。；]{0,6}?[曰說云]|曰)[：:]?\s*$")
NAMED = re.compile(r"(孔子|孟子|荀子|老子|孫子|孫武|道德經|孫子兵法|貞觀政要|人物志|唐太宗|魏徵|劉邵|夫子|仲尼|子路|子貢|曾子|有子|周公|韓非子?|鬼谷子|管仲|太公望|慎子|易經|論語|三字經|史記|左傳|太史公|書上|書裡)(也|又|就|還)?(說過|說|講過|講|寫過|寫|提過)[：:]?\s*$")
def said_original(line):
    """回傳這一行裡標成原文的「⋯」：緊接在「原文寫」「》⋯說：」後面的，跟緊接在它後面的"""
    out, prev_end, flag = [], 0, False
    for m in QUOTE.finditer(line):
        before = line[prev_end:m.start()]
        # 「A」和「B」、「A」「B」：B 跟著 A 算
        if prev_end == 0 or before.strip(" 、，") not in ("", "和", "與", "跟", "及", "或", "又寫", "還寫", "也寫"):
            flag = bool(MARK.search(before)) or (not line.lstrip().startswith("白話") and bool(NAMED.search(before)))
        if flag:
            out.append(m.group(1))
        prev_end = m.end()
    return out

cites, cur, last = [], None, None
loose = []  # 不在任何出處底下、也不是 > 的行
for line in src.splitlines():
    m = re.search(r"《([^》・·]+)(?:[・·]([^》]+))?》", line)
    if m and not line.lstrip().startswith(">") and re.match(r"^\s*\d*[.、．]?\s*《", line):
        z = re.search(r"》\s*([一二三四五六七八九十]+之[一二三四五六七八九十]+)", line)
        sm = re.match(r"\s*〈?([^\s，。、（(》〈〉：:]+)", line[m.end():])
        cur = last = {"book": m.group(1).strip(), "part": (m.group(2) or "").strip() or None, "zhang": z.group(1) if z else None,
                      "sec": re.sub(r"(?<=.)曰$", "", sm.group(1)) if sm else None, "head": line.strip(), "quote": "", "notes": []}
        cites.append(cur)
        cur["hq"] = QUOTE.findall(line[m.end():])  # 出處那一行後面帶的「⋯」也要查得到
        continue
    if line.lstrip().startswith(">"):
        if cur is None:
            # 同一個出處底下隔了別的字又一段 > 引文，照上一個出處比；前面完全沒出處就算沒過
            cur = dict(last, quote="", notes=[]) if last else {"book": None, "head": "（這段引文前面沒寫出處）", "quote": "", "notes": []}
            cites.append(cur)
        cur["quote"] += line.lstrip()[1:].strip()
        continue
    if line.strip():
        (last["notes"] if last else loose).append(line)
        if cur is not None and cur["quote"]:
            cur = None

bad = 0
def fail(msg):
    global bad
    print(msg); bad += 1

ALL = norm("".join(r[4] for r in rows))
for line in [l for c in cites for l in c["notes"]] + loose:
    if re.search(r"曰[：:]?\s*「", line):
        fail(f"✗ 原文沒用 > 貼：{line.strip()[:40]}")
for line in loose:
    for q in said_original(line):
        if norm(q) not in ALL:
            fail(f"✗ 說是原文但查不到：「{q}」")

if not [c for c in cites if c["quote"]]:
    if "沒找到對得上的原文" in src and not bad:
        print("沒有引文，回覆說了找不到。通過"); sys.exit(0)
    if not bad:
        print("沒有找到任何引文（出處行要有《書・篇》，原文用 > 開頭）")
    sys.exit(1)
n = 0
for c in cites:
    if not c["quote"] and not c["notes"]:
        continue
    paras, err = paras_for(c["book"], c["part"], c["zhang"], c["sec"]) if c["book"] else (None, "沒寫出處")
    if c["quote"]:
        n += 1
    if paras is None:
        fail(f"✗ 出處不對：{c['head']}（{err}）"); continue
    hay = "".join(paras)
    for q in c.get("hq", []):
        if norm(q) not in hay:
            fail(f"✗ 說是原文但這一段裡查不到：{c['head']}\n   「{q}」")
    for line in c["notes"]:
        for q in said_original(line):
            if norm(q) not in hay:
                fail(f"✗ 說是原文但這一段裡查不到：{c['head']}\n   「{q}」")
    if not c["quote"]:
        continue
    pieces = [norm(p) for p in re.split(r"⋯+|…+|\.\.\.+", c["quote"])]
    if any(len(p) < 4 for p in pieces if p) or not any(pieces):
        fail(f"✗ 引文太短：{c['head']}（省略號隔開的每一截至少四個字）"); continue
    pieces = [p for p in pieces if p]
    def in_order(t):
        pos = 0
        for p in pieces:
            j = t.find(p, pos)
            if j < 0:
                return False
            pos = j + len(p)
        return True
    # 一段引文要在同一段原文裡（省略號不能跨段，把兩個人、兩章的話接成一句）
    if any(in_order(t) for t in paras) or (c["book"] == "三字經" and in_order(hay)):
        print(f"✓ {c['head']}")
    elif in_order(hay):
        fail(f"✗ 引文跨了段：{c['head']}（引文要在同一段原文裡，拆成兩段引文各附出處）")
    else:
        p = next((p for p in pieces if p not in hay), None)
        if p is None:
            fail(f"✗ 順序不對：{c['head']}（省略號兩邊的字要照原文的順序）"); continue
        where = [f"《{r[0]}・{r[1]}》{r[2]}" for r in rows if p in norm(r[4])][:3]
        hint = f"（這句在 {'、'.join(where)}，出處寫錯了）" if where else "（整個典籍都查不到這句，不能用）"
        fail(f"✗ 對不上：{c['head']}\n   查不到：{p}{hint}")
print(f"\n{n} 條引文，" + ("全部通過" if not bad else f"{bad} 個問題，刪掉或改成查得到的原文"))
sys.exit(1 if bad else 0)
