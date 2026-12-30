"""重做 junshi-project.zip：給 ChatGPT、Claude、Gemini 這類 App 的「專案」用，規矩加十三本書併成十個檔（Gemini 的 Gem 最多放十個）。
CLAUDE.md 或 典籍/ 改過之後跑：python3 tools/make_pack.py"""
import pathlib
import re
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PACK = {
    "junshi-02-shiji.md": ["史記"],
    "junshi-03-zuozhuan.md": ["左傳"],
    "junshi-04-lunyu-mengzi.md": ["論語", "孟子"],
    "junshi-05-xunzi.md": ["荀子"],
    "junshi-06-yijing.md": ["易經"],
    "junshi-07-hanfeizi.md": ["韓非子"],
    "junshi-08-zhenguan.md": ["貞觀政要"],
    "junshi-09-daodejing-sanzijing.md": ["道德經", "三字經"],
    "junshi-10-sunzi-guiguzi-renwuzhi.md": ["孫子兵法", "鬼谷子", "人物志"],
}
RULES = "junshi-01-rules.md"
HEAD = """# 軍師的規矩（專案版）

這個專案有十個檔：這一份是規矩，另外九份是書庫原文。

""" + "\n".join(f"- {fn}：{'、'.join(bs)}" for fn, bs in PACK.items()) + """

下面的規矩是照「電腦上有資料夾、能跑程式」寫的，在專案裡這樣換：

- `典籍/`：就是那九份書庫檔。每一段最前面的〔書・篇〕是標記，告訴你這段出自哪裡，不是原文，貼引文時不要貼進去；接在後面的【】是小節名，也不是原文
- `tools/find.py`：改成在那九份檔裡搜尋人名、事件、關鍵字，把前後幾段都讀過。書庫是文言文、繁體字，用古文的字去搜
- `tools/verify.py`：回覆之前，回到檔案裡把你貼的每一句原文逐字對一次，出處照那一段的〔書・篇〕寫。對不到的不要貼，也不要憑記憶補
- 能執行 Python 的話，直接用它開這九份檔搜尋跟比對，比較準

---

"""
STAMP = (2026, 1, 1, 0, 0, 0)


def merge(book):
    out = []
    for f in sorted((ROOT / "典籍" / book).glob("*.md")):
        name = f.stem.split(" ", 1)[-1]
        sec = ""
        out.append(f"## {book} {name}")
        for line in f.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("# ") or line.startswith("來源："):
                continue
            if line.startswith("#"):
                sec = f"【{line.lstrip('#').strip()}】"
                continue
            if re.fullmatch(r"【[^】]*】", line):
                sec = line
                continue
            out.append(f"〔{book}・{name}〕{sec}{line}")
    return "\n\n".join(out)


files = {RULES: HEAD + (ROOT / "CLAUDE.md").read_text(encoding="utf-8")}
for fn, books in PACK.items():
    files[fn] = "\n\n".join(merge(b) for b in books) + "\n"
assert sorted(b for bs in PACK.values() for b in bs) == sorted(p.name for p in (ROOT / "典籍").iterdir() if p.is_dir())
with zipfile.ZipFile(ROOT / "junshi-project.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for fn, text in files.items():
        info = zipfile.ZipInfo(fn, STAMP)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        z.writestr(info, text.encode("utf-8"))
        print(f"{fn}：{len(text)} 字")
