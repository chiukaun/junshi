"""重做 目錄/：每本書一個檔，一行一篇，連到 GitHub 上的原文。典籍/ 加書或改檔名之後跑：python3 tools/make_toc.py"""
import pathlib
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://raw.githubusercontent.com/chiukaun/junshi/main/"
OUT = ROOT / "目錄"
OUT.mkdir(exist_ok=True)
for book in sorted(p for p in (ROOT / "典籍").iterdir() if p.is_dir()):
    rows = [f"- [{f.stem}]({BASE}{quote(f'典籍/{book.name}/{f.name}')})" for f in sorted(book.glob("*.md"))]
    (OUT / f"{book.name}.md").write_text(f"# {book.name}\n\n" + "\n".join(rows) + "\n", encoding="utf-8")
    print(f"- [{book.name}]({BASE}{quote(f'目錄/{book.name}.md')})：{len(rows)} 篇")
