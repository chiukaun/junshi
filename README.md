# 軍師 Junshi：講歷史故事給你聽的決策參謀

你講你遇到的處境，軍師先問清楚脈絡，再從論語、易經、韓非子、鬼谷子、三字經、史記、左傳裡，找出做過同一種抉擇的古人，寫一篇白話文章給你：把那段歷史從頭講清楚（沒讀過也看得懂）、講為什麼這段歷史能拿來想你的事、你可以從哪幾個角度看，最後給你一個有史實撐的建議。什麼題目都能問，學哪種程式語言也一樣。

A decision companion that finds historical patterns in seven Chinese classics: it asks about your situation first, finds someone in the classics who faced the same kind of choice, and writes you a plain-language essay — the story told from the beginning, why it applies to you, the angles it opens up, and one recommendation grounded in it. Every quote is verbatim and source-checked.

## 為什麼做這個

歷史上的人物做過的抉擇，換了時代、換了表象，底層常常是同一種。可是讓 AI 講歷史，它很會講，也很會編：引文記錯、出處張冠李戴、把結果講錯、把自己的意見包裝成古人說的。

軍師會給建議，可是講到古人的事實一定要在書庫裡查得到，建議也要從那些史實長出來：

- 故事用白話講，照 `典籍/` 那一篇寫的講，講明是哪本書哪一篇；最關鍵的一兩句用 `>` 貼原文，逐字複製，附書名篇名
- 書庫裡沒記的結果，就說沒記，不憑記憶補
- 每個建議都從前面講過的故事來，沒有史實撐的不講

## 怎麼用

需要 [Claude Code](https://claude.com/claude-code)（或任何會讀 `CLAUDE.md`、能跑 python3 的 coding agent），跟 Python 3.8 以上。程式只用標準函式庫，不用裝套件。

```bash
git clone https://github.com/chiukaun/junshi.git
cd junshi
claude
```

開起來之後直接講你的處境，例如「我剛升主管，以前的同期同事不服我，交代的事會拖」。軍師會先問幾題脈絡，你回完它再分析；想跳過就說「直接講」。

用其他 agent（例如 Codex）：`cp CLAUDE.md AGENTS.md`，或把 `CLAUDE.md` 的內容貼進系統提示。

不用 AI 也能用兩支程式：

```bash
python3 tools/find.py 道 謀            # 查原文，異體字跟標點不影響
python3 tools/find.py 信 --book 史記   # 只查一本
python3 tools/verify.py tests/results/01.md   # 逐條比對一份回覆裡的引文跟出處
```

verify.py 認的回覆格式：出處那一行用《書名・篇名》開頭（前面可以有編號「1.」），三字經只寫《三字經》；論語可以接章號（例：《論語・里仁第四》四之五；「十二之二二」「十二之二十二」都認），易經可以接小節（卦辭、彖、象、初九、初九象、文言），鬼谷子可以接小節名（例：《鬼谷子・卷上》捭闔第一），史記寫篇名（例：《史記・項羽本紀》），左傳寫年（例：《左傳・隱公元年》）。下一行起用 `>` 開頭貼原文，中間省略用「⋯⋯」，每截至少四個字，不跨段。也可以從 stdin 餵：`python3 tools/verify.py - < 回覆.md`

repo 裡附了 `.claude/settings.json`，預先允許 Claude Code 跑這兩支程式，不用每次按同意。

## 書庫

七本原文都早已是公有領域（三字經是宋代的書，這個通行本有明清補的句子）。只留本文，不放後人的註解。每個檔開頭寫了來源。

- 論語：二十篇，[Kanseki Repository KR1h0004](https://github.com/kanripo/KR1h0004)（漢達文庫本），保留章號（例：四之五，照這個本子的分章）
- 易經：六十四卦（卦辭、爻辭、彖、象、文言，每卦分小節），加繫辭上下、說卦、序卦、雜卦，[Kanseki Repository KR1a0001](https://github.com/kanripo/KR1a0001)（TLS 本）
- 韓非子：五十五篇，[維基文庫](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90)，去掉後人註解
- 鬼谷子：卷上、卷中、卷下，[維基文庫](https://zh.wikisource.org/wiki/%E9%AC%BC%E8%B0%B7%E5%AD%90)，去掉陶弘景注
- 史記：本紀、書、世家、列傳一百二十篇（表是表格，不收），[Kanseki Repository KR2a0001](https://github.com/kanripo/KR2a0001)（TLS 本）
- 左傳：只收傳，一年一個檔，[Kanseki Repository KR1e0001](https://github.com/kanripo/KR1e0001)（TLS 本）
- 三字經：通行本，[chinese-poetry](https://github.com/chinese-poetry/chinese-poetry)〈蒙学/sanzijing-traditional.json〉

處理方式：去掉頁碼、分行標記、拼音標注、維基頁面的版面標籤，同一段的行接回一段；韓非子、鬼谷子的舊字形、簡體字改成台灣通行字形（爲→為、内→內）。底本跟通行本不同的字照通行本改，論語、易經對的是十三經注疏本，每一處都列在 [典籍/改字.md](典籍/改字.md)。史記、左傳照 TLS 本，沒有逐字對過通行本，個別字可能跟你手上的版本不同。其餘的字、標點照來源。

## 怎麼確保它不編

1. `CLAUDE.md` 規定古人的事只能照 `典籍/` 的原文講、引文附出處、書庫沒記的不補、故事要是同一種抉擇、建議要從講過的史實來
2. 回覆之前，軍師要把整份回覆餵給 `tools/verify.py`。它比對字跟出處：每一段 `>` 引文都要在它寫的那本書、那一篇（論語還要那一章，寫了小節的還要那一節；易經寫爻名的，那一爻的小象也算，寫「象」的，大象跟各爻小象都算）的同一段原文裡逐字查得到；省略號兩邊每一截至少四個字、照順序出現；回覆裡寫「原文寫「⋯」」「書上寫「⋯」」「孔子說「⋯」」（只認書裡的主要人物：孔子、夫子、仲尼、子路、子貢、曾子、有子、周公、韓非、鬼谷子、管仲、太公望、慎子，跟「史記說」「左傳說」「太史公說」）的字，跟出處那一行後面帶的「⋯」，也要在那一篇原文裡查得到；「某某曰：「⋯」」這種寫法要用 `>` 貼。沒寫篇名、論語沒寫章號、篇名對到好幾篇、小節不在那一篇的，都算沒過。常見異體字（爲／為、擧／舉）跟標點不影響比對，簡體字不認

   verify.py 只看貼出來的原文，用白話講的情節它不比對，也不判斷意思：省略號有沒有剪出原文沒有的意思、說的話是不是那個人講的、白話有沒有翻對、原文跟處境是不是同一種抉擇、建議推得對不對，也認不出換個說法冒充的原文（它只認上面那幾種寫法），這些靠 `CLAUDE.md` 的規矩跟人讀
3. 測試：六個真實處境題，先看軍師問什麼，再餵寫好的回答看分析，結果在 [tests/RESULTS.md](tests/RESULTS.md)

自己重跑測試：`python3 tests/run_tests.py`（每題開一個全新的 `claude -p`，第二輪的回答在 `tests/answers.txt`），只重新比對存好的回覆：`python3 tests/run_tests.py --verify-only`

## 授權

- 程式跟說明文字（`典籍/` 以外的檔，加上 `典籍/改字.md`）：[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)，隨你用
- `典籍/論語`、`典籍/易經`、`典籍/史記`、`典籍/左傳`：古籍原文是公有領域；Kanseki Repository 的數位化、標點、分段以 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 釋出，轉用請署名「Kanseki Repository 漢籍リポジトリ」並用同一授權
- `典籍/韓非子`、`典籍/鬼谷子`：古籍原文是公有領域；維基文庫的標點、分段以 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 釋出，轉用請署名「維基文庫 Wikisource」並用同一授權
- `典籍/三字經`：來自 chinese-poetry，MIT 授權，授權全文在 `典籍/三字經/LICENSE-chinese-poetry-MIT.txt`

各路徑的授權也寫在 [LICENSE](LICENSE)。
