# 軍師 Junshi：只引原典的決策檢驗員

你講你的處境，軍師從三字經、論語、易經、韓非子、鬼谷子裡找出原文接近的段落，附上出處拿給你。它不腦補、不給建議，要不要接受、怎麼做，由你判斷。

A retrieval-only "decision check" agent: describe your situation, and it quotes the closest passages from five Chinese classics, verbatim and with sources. It never invents quotes and never tells you what to do.

## 為什麼做這個

流傳千年的典籍，是每個時代都被驗證過的人性經驗。可是讓 AI 幫你讀經典，它很會講道理，也很會編：引文記錯、出處張冠李戴、把自己的意見包裝成古人說的。

軍師只做圖書館員的事：

- 每一句引文都從 `典籍/` 逐字複製，查得到才能用
- 每一個推論都指著原文的字講，不加原文沒有的意思
- 找不到對得上的，就說找不到，不拿泛泛的道理硬湊
- 不說「你應該」，判斷永遠留給你

## 怎麼用

需要 [Claude Code](https://claude.com/claude-code)（或任何會讀 `CLAUDE.md`、能跑 python3 的 coding agent），跟 Python 3.8 以上。程式只用標準函式庫，不用裝套件。

```bash
git clone https://github.com/chiukaun/junshi.git
cd junshi
claude
```

開起來之後直接講你的處境，例如「我剛升主管，以前的同期同事不服我，交代的事會拖」。

用其他 agent（例如 Codex）：`cp CLAUDE.md AGENTS.md`，或把 `CLAUDE.md` 的內容貼進系統提示。

不用 AI 也能用兩支程式：

```bash
python3 tools/find.py 道 謀            # 查原文，異體字跟標點不影響
python3 tools/find.py 信 --book 論語   # 只查一本
python3 tools/verify.py tests/results/01.md   # 逐條比對一份回覆裡的引文跟出處
```

verify.py 認的回覆格式：出處那一行用《書名・篇名》開頭（前面可以有編號「1.」），三字經只寫《三字經》；論語可以接章號（例：《論語・里仁第四》四之五；「十二之二二」「十二之二十二」都認），易經可以接小節（卦辭、彖、象、初九、初九象、文言），鬼谷子可以接小節名（例：《鬼谷子・卷上》捭闔第一）。下一行起用 `>` 開頭貼原文，中間省略用「⋯⋯」，每截至少四個字，不跨段。也可以從 stdin 餵：`python3 tools/verify.py - < 回覆.md`

repo 裡附了 `.claude/settings.json`，預先允許 Claude Code 跑這兩支程式，不用每次按同意。

## 書庫

五本原文都早已是公有領域（三字經是宋代的書，這個通行本有明清補的句子）。用的是通行本，只留本文，不放後人的註解。每個檔開頭寫了來源。

- 論語：二十篇，[Kanseki Repository KR1h0004](https://github.com/kanripo/KR1h0004)（漢達文庫本），保留章號（例：四之五，照這個本子的分章）
- 易經：六十四卦（卦辭、爻辭、彖、象、文言，每卦分小節），加繫辭上下、說卦、序卦、雜卦，[Kanseki Repository KR1a0001](https://github.com/kanripo/KR1a0001)（TLS 本）
- 韓非子：五十五篇，[維基文庫](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90)，去掉後人註解
- 鬼谷子：卷上、卷中、卷下，[維基文庫](https://zh.wikisource.org/wiki/%E9%AC%BC%E8%B0%B7%E5%AD%90)，去掉陶弘景注
- 三字經：通行本，[chinese-poetry](https://github.com/chinese-poetry/chinese-poetry)〈蒙学/sanzijing-traditional.json〉

處理方式：去掉頁碼、分行標記、拼音標注、維基頁面的版面標籤，同一段的行接回一段；韓非子、鬼谷子的舊字形、簡體字改成台灣通行字形（爲→為、内→內）。底本跟通行本不同的字照通行本改，論語、易經對的是十三經注疏本，每一處都列在 [典籍/改字.md](典籍/改字.md)。其餘的字、標點照來源。

## 怎麼確保它不編

1. `CLAUDE.md` 規定引文只能從 `典籍/` 複製、每段附出處、推論只能引原文的字、不給建議、找不到就說找不到
2. 回覆之前，軍師要把整份回覆餵給 `tools/verify.py`。它比對字跟出處：每一段 `>` 引文都要在它寫的那本書、那一篇（論語還要那一章，寫了小節的還要那一節；易經寫爻名的，那一爻的小象也算，寫「象」的，大象跟各爻小象都算）的同一段原文裡逐字查得到；省略號兩邊每一截至少四個字、照順序出現；回覆裡寫「原文寫「⋯」」「書上寫「⋯」」「孔子說「⋯」」（只認書裡的主要人物：孔子、夫子、仲尼、子路、子貢、曾子、有子、周公、韓非、鬼谷子、管仲、太公望、慎子）的字，跟出處那一行後面帶的「⋯」，也要在那段原文裡查得到；「某某曰：「⋯」」這種寫法要用 `>` 貼。沒寫篇名、論語沒寫章號、篇名對到好幾篇、小節不在那一篇的，都算沒過。常見異體字（爲／為、擧／舉）跟標點不影響比對，簡體字不認

   verify.py 不判斷意思：省略號有沒有剪出原文沒有的意思、說的話是不是那個人講的、白話有沒有翻對、原文跟處境是不是同一種關係，也認不出換個說法冒充的原文（它只認上面那幾種寫法），這些靠 `CLAUDE.md` 的規矩跟人讀
3. 測試：六個真實處境題，結果在 [tests/RESULTS.md](tests/RESULTS.md)

自己重跑測試：`python3 tests/run_tests.py`（每題開一個全新的 `claude -p`），只重新比對存好的回覆：`python3 tests/run_tests.py --verify-only`

## 授權

- 程式跟說明文字（`典籍/` 以外的檔，加上 `典籍/改字.md`）：[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)，隨你用
- `典籍/論語`、`典籍/易經`：古籍原文是公有領域；Kanseki Repository 的數位化、標點、分段以 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 釋出，轉用請署名「Kanseki Repository 漢籍リポジトリ」並用同一授權
- `典籍/韓非子`、`典籍/鬼谷子`：古籍原文是公有領域；維基文庫的標點、分段以 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 釋出，轉用請署名「維基文庫 Wikisource」並用同一授權
- `典籍/三字經`：來自 chinese-poetry，MIT 授權，授權全文在 `典籍/三字經/LICENSE-chinese-poetry-MIT.txt`

各路徑的授權也寫在 [LICENSE](LICENSE)。
