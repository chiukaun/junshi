"""跑測試題：python3 tests/run_tests.py
每題開一個全新的 claude -p，在 repo 根目錄跑（讀得到 CLAUDE.md）。第一輪送 questions.txt 的題目，看軍師問什麼脈絡；
第二輪在同一個對話送 answers.txt 同一行的回答，看分析。兩輪都存 tests/results/題號.md，
再用 tools/verify.py 獨立比對兩輪的引文，結果彙整到 tests/results/verify.txt。
只重新比對存好的回覆、不重跑 claude：python3 tests/run_tests.py --verify-only"""
import json, os, subprocess, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(root, "tests", "results")
os.makedirs(out, exist_ok=True)
ans_lines = [a.strip() for a in open(os.path.join(root, "tests", "answers.txt"), encoding="utf-8") if a.strip()]
qs = [q.strip() for q in open(os.path.join(root, "tests", "questions.txt"), encoding="utf-8") if q.strip()]
verify_only = "--verify-only" in sys.argv  # 不重跑 claude，只重新比對已經存好的回覆
only = set(a for a in sys.argv[1:] if not a.startswith("--"))
tools = ["Read", "Grep", "Glob", "Bash(python3 tools/find.py:*)", "Bash(python3 tools/verify.py:*)"]
summary = []
for i, q in enumerate(qs, 1):
    if only and str(i) not in only:
        continue
    path = os.path.join(out, f"{i:02d}.md")
    if verify_only:
        txt = open(path, encoding="utf-8").read()
        first = txt.split("軍師先問：", 1)[1].split("\n\n回答：", 1)[0].strip()
        ans = txt.split("\n---\n", 1)[1].strip()
    else:
        def ask(msg, sid=None):
            cmd = ["claude", "-p", msg, "--output-format", "json", "--allowedTools", *tools] + (["--resume", sid] if sid else [])
            r = json.loads(subprocess.run(cmd, cwd=root, capture_output=True, text=True, timeout=1200).stdout)
            return r["result"].strip(), r["session_id"]
        first, sid = ask(q)
        ans, _ = ask(ans_lines[i - 1], sid)
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"# 第 {i} 題\n\n問：{q}\n\n軍師先問：\n\n{first}\n\n回答：{ans_lines[i - 1]}\n\n---\n\n{ans}\n")
    v = subprocess.run([sys.executable, "-I", os.path.join(root, "tools", "verify.py"), "-"], input=first + "\n\n" + ans, capture_output=True, text=True)
    summary.append(f"## 第 {i} 題\n{v.stdout.strip()}\n")
    print(f"第 {i} 題：{v.stdout.strip().splitlines()[-1]}", flush=True)
with open(os.path.join(out, "verify.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(summary))
