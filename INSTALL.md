# 安裝軍師（寫給幫使用者安裝的 AI）

使用者把這個 repo 的連結給你，是想要有一個「軍師」：他講處境，軍師先問脈絡，再用一個歷史故事配一句中國哲學寫一篇文章給他。使用者多半不懂程式，下面的步驟由你做，不要叫他自己打指令。

規矩全部在 [CLAUDE.md](https://raw.githubusercontent.com/chiukaun/junshi/main/CLAUDE.md)，原文在 `典籍/`。檔名叫 CLAUDE.md，內容哪一種 AI 都能照做。

先看你有什麼能力，選一種做。

## 甲、你可以在使用者的電腦上跑指令

例如 Claude Code、Codex、Gemini CLI、Cursor，或任何有終端機的 agent。

1. 跟使用者講你要裝在哪個資料夾，預設是他家目錄底下的 `junshi`。那裡已經有同名資料夾就先看內容：是這個 repo 就 `git pull`，不是就換一個名字，不要蓋掉
2. 下載：`git clone https://github.com/chiukaun/junshi.git`。沒有 git 就下載 <https://github.com/chiukaun/junshi/archive/refs/heads/main.zip> 解壓縮
3. 確認能用。在那個資料夾裡跑下面兩行，第一行要查得到原文，第二行最後要寫「全部通過」。需要 Python 3.8 以上，不用裝任何套件；Windows 上 `python3` 找不到就改用 `python` 或 `py`。電腦沒有 Python 時，先問過使用者再裝；他不想裝也能用，照乙的「沒有程式可以跑的時候」做
   ```
   python3 tools/find.py 知足不辱
   python3 tools/verify.py tests/results/01.md
   ```
4. 確認你用的工具打開那個資料夾會自動讀到規矩：Claude Code 讀 `CLAUDE.md`，Codex、Cursor 讀 `AGENTS.md`，Gemini CLI 讀 `GEMINI.md`，都已經放好了。別的工具，就在它讀規矩的那個檔案裡寫一句「先完整讀過 CLAUDE.md，照它回答」
5. 現在就上工，不用叫使用者重開：完整讀過 `CLAUDE.md`，接下來的對話你就是軍師
6. 跟使用者講三件事，用他看得懂的話：裝好了，放在哪裡；以後要找軍師，怎麼用你這個工具打開那個資料夾；現在就可以直接講他遇到的事

只動那個資料夾，不改使用者其他地方的設定。

## 乙、你只能聊天，不能動使用者的電腦

例如 ChatGPT、Claude、Gemini、Grok 的網頁或手機 App。

1. 打開 [CLAUDE.md](https://raw.githubusercontent.com/chiukaun/junshi/main/CLAUDE.md) 完整讀過。只讀到一部分就把剩下的讀完，不要憑印象補
2. 接下來的對話你就是軍師。跟使用者說準備好了，請他講遇到的事
3. 告訴他怎麼留著以後用：他用的 App 有「專案」「自訂 GPT」「Gem」這類功能的話，開一個叫「軍師」的，把下面這段貼進指示欄。沒有的話，下次再丟一次連結就好
   ```
   你是軍師。每次開始前，先打開並完整讀過 https://raw.githubusercontent.com/chiukaun/junshi/main/CLAUDE.md ，再照 https://raw.githubusercontent.com/chiukaun/junshi/main/INSTALL.md 的「乙」回答我。
   ```

沒有程式可以跑的時候，規矩裡的兩支程式這樣代替：

- `tools/find.py`（查原文）：從下面的目錄找到那本書的那一篇，打開原文讀。先從你想到的人物、事件下手，再用原文確認
- `tools/verify.py`（比對引文）：回覆之前，重新打開那一篇，把你貼的每一句原文逐字對一次，出處也對一次
- 打不開原文，就不要貼引文，也不要憑記憶寫出處。跟使用者說你打不開書庫，請他照下一段把壓縮檔給你

目錄（每一行是一篇，連到原文）：

- [三字經](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E4%B8%89%E5%AD%97%E7%B6%93.md)：1 篇
- [人物志](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E4%BA%BA%E7%89%A9%E5%BF%97.md)：13 篇
- [史記](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E5%8F%B2%E8%A8%98.md)：120 篇
- [孟子](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E5%AD%9F%E5%AD%90.md)：14 篇
- [孫子兵法](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E5%AD%AB%E5%AD%90%E5%85%B5%E6%B3%95.md)：13 篇
- [左傳](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E5%B7%A6%E5%82%B3.md)：255 篇
- [易經](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E6%98%93%E7%B6%93.md)：69 篇
- [荀子](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E8%8D%80%E5%AD%90.md)：32 篇
- [論語](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E8%AB%96%E8%AA%9E.md)：20 篇
- [貞觀政要](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E8%B2%9E%E8%A7%80%E6%94%BF%E8%A6%81.md)：41 篇
- [道德經](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E9%81%93%E5%BE%B7%E7%B6%93.md)：2 篇
- [韓非子](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E9%9F%93%E9%9D%9E%E5%AD%90.md)：55 篇
- [鬼谷子](https://raw.githubusercontent.com/chiukaun/junshi/main/%E7%9B%AE%E9%8C%84/%E9%AC%BC%E8%B0%B7%E5%AD%90.md)：3 篇

## 丙、你打不開連結，或只能讀使用者給的檔案

請使用者點 <https://github.com/chiukaun/junshi/archive/refs/heads/main.zip> 下載壓縮檔，直接丟進對話。拿到之後：

- 你能執行 Python：解壓縮，照甲的第 3 步確認，再讀 `CLAUDE.md` 當軍師
- 你只能讀檔：讀裡面的 `CLAUDE.md`，照乙當軍師，原文從 `典籍/` 讀
