"""重做 junshi-plugin.zip：給 ChatGPT 的「外掛程式」用，一個檔，不用解壓縮。
書庫取自 junshi-project.zip，所以改了規矩或典籍，先跑 make_pack.py 再跑這支：python3 tools/make_plugin.py"""
import json, pathlib, re, shutil, tempfile, zipfile
SRC = pathlib.Path(__file__).resolve().parent.parent
OUT = SRC / "junshi-plugin.zip"
TMP = tempfile.TemporaryDirectory()
B = pathlib.Path(TMP.name) / "junshi"
SK = B / "skills" / "junshi"
(SK / "scripts").mkdir(parents=True); (SK / "references").mkdir()
# 書庫：沿用專案包併好的九份
FILES = {}
with zipfile.ZipFile(SRC / "junshi-project.zip") as z:
    for n in z.namelist():
        if n == "junshi-01-rules.md": continue
        short = re.sub(r"^junshi-\d+-", "", n)
        t = z.read(n).decode("utf-8")
        (SK / "references" / short).write_text(t, encoding="utf-8")
        FILES[short] = list(dict.fromkeys(re.findall(r"^〔([^・〕]+)・", t, re.M)))
# 程式：common.load 改成讀九份併好的檔，find、verify 不改內容
c = (SRC / "tools/common.py").read_text(encoding="utf-8")
head = c[:c.index("def corpus_dir():")]
norm = c[c.index("def norm(s):"):c.index("def load():")]
load = '''ROW = re.compile(r"^〔([^・〕]+)・([^〕]*)〕(?:【([^】]*)】)?(.+)$")

def load():
    """回傳 [(書, 篇, 小節, 行號, 原文段落, 檔案路徑)]"""
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "references")
    out = []
    for fn in sorted(os.listdir(root)):
        if not fn.endswith(".md"):
            continue
        path = os.path.join(root, fn)
        with open(path, encoding="utf-8") as f:
            for i, line in enumerate(f, 1):
                m = ROW.match(line.strip())
                if m:
                    out.append((m.group(1), m.group(2), m.group(3) or "", i, m.group(4), path))
    if not out:
        raise SystemExit("書庫是空的：" + root)
    return out
'''
(SK / "scripts/common.py").write_text(head + norm + load, encoding="utf-8")
for f in ("find.py", "verify.py"):
    (SK / "scripts" / f).write_text((SRC / "tools" / f).read_text(encoding="utf-8").replace("tools/" + f, "scripts/" + f), encoding="utf-8")
rules = (SRC / "CLAUDE.md").read_text(encoding="utf-8")
rules = rules.split("\n", 1)[1].lstrip()
rules = rules.replace("tools/", "scripts/").replace("`典籍/`", "`references/`")
HEAD = """---
name: junshi
description: 軍師：使用者講一個拿不定主意的處境（生意、帶人、合作、談判、職涯、家人朋友、人生選擇），先問清楚脈絡，再用一個歷史故事配一句中國哲學寫成一篇文章，陪他把路想一遍。使用者說「軍師」「問軍師」「幫我想這件事該怎麼選」時用。A decision companion drawing on thirteen Chinese classics. 不用在查資料、寫程式、翻譯、一般問答。
---

# 軍師

這個資料夾裡有三樣東西：這一份規矩、`references/`（十三本古書的原文，併成九個檔）、`scripts/`（查原文跟核對引文的程式，只用 Python 標準函式庫）。

- 使用者只叫出軍師、還沒講事情：用一兩句話請他講遇到的事，不介紹自己、不講安裝
- 路徑都從這份 SKILL.md 所在的資料夾算起。先找到這個資料夾，再跑程式
- `references/` 每一行開頭的〔書・篇〕跟後面的【】是標記，告訴你這段出自哪裡，不是原文，貼引文時不要貼進去
- 這裡不能跑程式的時候：直接打開 `references/` 的檔案搜尋人名、事件、關鍵字，前後幾段都讀過；回覆之前回到檔案，把貼的每一句原文逐字對一次。打不開檔案，就老實說打不開書庫，不憑記憶寫引文跟出處
- 這個很需要推理。不要為了快跳過「先問脈絡」「讀原文」「改兩遍」

書在哪個檔：

""" + "\n".join(f"- `references/{k}`：{'、'.join(v)}" for k, v in FILES.items()) + "\n\n---\n\n"
(SK / "SKILL.md").write_text(HEAD + rules, encoding="utf-8")
shutil.copy(SRC / "LICENSE", B / "LICENSE")
repo = "https://github.com/chiukaun/junshi"
(B / "plugin.json").write_text(json.dumps({
    "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
    "name": "junshi", "version": "1.0.0",
    "description": "軍師：講你遇到的處境，先問清楚，再用一個歷史故事配一句中國哲學陪你想一遍",
    "repository": repo, "homepage": repo,
    "extensions": {"com.openai": {"interface": {
        "displayName": "軍師", "shortDescription": "用歷史故事陪你做決定",
        "longDescription": "講你遇到的處境，軍師先問五到八題，再從十三本古書裡找出做過同一種抉擇的古人，寫一篇白話文章給你。古人的原文都查得到出處，最後拍板的是你。",
        "category": "Productivity", "websiteURL": repo,
        "defaultPrompt": ["軍師，我有一件事拿不定主意"]}}}}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(B.rglob("*")):
        if p.is_file():
            i = zipfile.ZipInfo(str(p.relative_to(B)), (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o100644 << 16
            z.writestr(i, p.read_bytes())
print("做好了：", OUT)
