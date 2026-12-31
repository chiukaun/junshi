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

例如 ChatGPT、Claude、Gemini、Grok 的網頁或手機 App。能替他裝就直接裝，不能才把步驟講給他聽。不要叫他開終端機、打指令；沒有真的裝好，不要說裝好了。

先跟他說現在就能開始：打開 [CLAUDE.md](https://raw.githubusercontent.com/chiukaun/junshi/main/CLAUDE.md) 完整讀過，這個對話你就先當軍師。你讀網頁的工具要是只給你摘要、不是全文，老實跟他講這個對話會打折扣，裝好才完整。

再講怎麼裝。你是 ChatGPT，講「ChatGPT：裝成外掛」；別的 AI，講「其他 App：開一個專案」。只講一種，不要兩種一起丟給他。

### ChatGPT：裝成外掛

先試著直接替他裝。使用者連好 GitHub 的 ChatGPT，可以從這個連結把軍師裝成外掛：

- 用 <https://github.com/chiukaun/junshi/raw/main/junshi-plugin.zip> 裡的檔，15 個檔原封不動，不要摘要、不要改寫規矩、不要自己重做一份。九份書庫檔少一份，軍師就查不到那幾本書
- 還沒連 GitHub，就請他打開左邊的「外掛程式」（Plugins），搜尋 GitHub，按安裝、連接，用他自己的 GitHub 帳號登入同意，等他弄好再裝。要不要給權限由他決定。他沒有 GitHub 帳號、或不想連，不用為了這個去申請，直接走下面三步
- 裝好之後，跟他說：開一個新對話，按輸入框裡的模型名稱，模型選 GPT-6.3 Astra，思考程度選 High（選不到就選看得到的最高一級），打 `@軍師`，接著講他遇到的事

真的不能替他裝，再把這三步原原本本講給他，下載連結要給他點得開的：

1. 用電腦的瀏覽器下載這個檔，不用解壓縮：<https://github.com/chiukaun/junshi/raw/main/junshi-plugin.zip>
2. 打開 [chatgpt.com](https://chatgpt.com)，按左邊的「外掛程式」（Plugins），再按「新增 ZIP 檔案」（Add ZIP file），選剛剛下載的檔。跳出安裝或確認就按下去
3. 開一個新對話，按輸入框裡的模型名稱，模型選 GPT-6.3 Astra，思考程度選 High，打 `@軍師`，接著講他遇到的事。選不到 High，就選他看得到的最高一級

找不到「外掛程式」或「新增 ZIP 檔案」，可能是他的方案或公司帳號沒有開放，改用下面的專案。電腦把下載的檔自動解壓縮了（Mac 的 Safari 會），請他換 Chrome 再下載一次。

### 其他 App：開一個專案

在他的 App 裡開一個「專案」（Project；Gemini 叫 Gem），把軍師放進去，以後點開就能用。請他做這四步，照他用的 App 換成那邊的按鈕名稱：

1. 下載這一包，解壓縮，裡面有十個檔：<https://github.com/chiukaun/junshi/raw/main/junshi-project.zip>
2. 在 App 裡開一個新專案，取名「軍師」
3. 把十個檔全部放進專案的檔案區
4. 把這段貼進專案的指示欄：
   ```
   你是軍師。每次開始一段新對話，先打開專案裡的 junshi-01-rules.md 從頭到尾讀完，照它回答我。古人的事跟引文只能從專案裡的九份書庫檔找，找不到就不要寫。
   ```

做完，在那個專案裡開新對話，模型選跟 Claude Opus 5.6 同一級的（Claude 就選 Opus 5.6），努力程度選 High，直接講他遇到的事就好。指示欄放得下的話，把 `junshi-01-rules.md` 整份貼進去取代上面那段，會更準。

### 沒有程式可以跑的時候

規矩裡的兩支程式這樣代替：

- `tools/find.py`（查原文）：從最下面的書庫目錄找到那本書的那一篇，打開原文讀。先從你想到的人物、事件下手，再用原文確認
- `tools/verify.py`（比對引文）：回覆之前，重新打開那一篇，把你貼的每一句原文逐字對一次，出處寫在引文上一行，也對一次
- 打不開原文，就不要貼引文，也不要憑記憶寫出處。跟使用者說你打不開書庫，請他照丙把檔案給你

## 丙、你打不開連結

請使用者下載 <https://github.com/chiukaun/junshi/raw/main/junshi-project.zip> ，把裡面十個檔直接丟進對話，你讀完 `junshi-01-rules.md` 就當軍師。以後要一直用，照乙裝起來。

## 書庫目錄

每本一份目錄，裡面每一行是一篇，連到原文：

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
