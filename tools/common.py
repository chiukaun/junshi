"""軍師共用：找典籍資料夾、異體字正規化、切段落。"""
import os, re, unicodedata

# 異體字 → 統一用字：查詢跟典籍兩邊都換成右邊那個字再比，只影響比對，不改典籍
VARIANTS = dict(p for p in (
    "爲為 隂陰 衆眾 逺遠 逹達 㣲微 𢖍衡 尙尚 顚顛 脩修 羣群 衞衛 弃棄 强強 彊強 横橫 説說 敎教 眞真 愼慎 卽即 旣既 "
    "吿告 淸清 靑青 庻庶 恆恒 敍敘 叙敘 竝並 牀床 觧解 夲本 没沒 兑兌 悦悅 鋭銳 税稅 内內 户戶 戸戶 温溫 鄕鄉 峯峰 "
    "裡裏 汙污 歎嘆 甞嘗 册冊 綫線 搆構 槪概 兇凶 黄黃 硏研 奬獎 姫姬 絶絕 悳德 徳德 箇個 擧舉 禄祿 僞偽 却卻 争爭 "
    "静靜 黙默 䇿策 筴策 竒奇 状狀 録錄 荡蕩 亊事 冝宜 隣鄰 隷隸 晋晉 恵惠 従從 礼禮 万萬 与與 尽盡 乱亂 虫蟲 "
    "収收 徴徵 稲稻 縁緣 衆眾 吕呂 冨富 宻密 夀壽 畧略 畱留 㝛宿 窻窗 牎窗 綵彩 偪逼 廵巡 鬭鬥 闘鬥 鬪鬥 "
    "虚虛 毁毀 决決 吴吳 隄堤 啓啟 脱脫 舎舍 歳歲 并並 叄參 耻恥 躰體 辝辭 兊兌 盖蓋 鈎鉤 佑祐 冲沖 尒爾 茍苟 "
    "䟽疏 疎疏 踈疏 墻牆 聴聽 㑹會 闗關 楯盾 厤曆"
).split())
PUNCT = re.compile(r"[\s，。、；：？！「」『』（）《》〈〉【】・…⋯—\-,.;:?!()\[\]\"'“”‘’]+")

def corpus_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    d = here
    for _ in range(5):
        if os.path.isdir(os.path.join(d, "典籍")):
            return os.path.join(d, "典籍")
        for sub in sorted(os.listdir(d)):
            if os.path.isdir(os.path.join(d, sub, "典籍")):
                return os.path.join(d, sub, "典籍")
        d = os.path.dirname(d)
    raise SystemExit("找不到「典籍」資料夾")

def norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = "".join(VARIANTS.get(c, c) for c in s)
    return PUNCT.sub("", s)

def load():
    """回傳 [(書, 篇, 小節, 行號, 原文段落, 檔案相對路徑)]"""
    root = corpus_dir()
    out = []
    for book in sorted(os.listdir(root)):
        bdir = os.path.join(root, book)
        if not os.path.isdir(bdir):
            continue
        for fn in sorted(os.listdir(bdir)):
            if not fn.endswith(".md"):
                continue
            path = os.path.join(bdir, fn)
            title = re.sub(r"^\d+\s*", "", fn[:-3])
            section = ""
            with open(path, encoding="utf-8") as f:
                for i, line in enumerate(f, 1):
                    s = line.strip()
                    if not s or s.startswith("# ") or s.startswith("來源："):
                        continue
                    m = re.match(r"^## (.+)$", s) or re.match(r"^【(.+)】$", s)
                    if m:
                        section = m.group(1)
                        continue
                    out.append((book, title, section, i, s, os.path.relpath(path)))
    return out
