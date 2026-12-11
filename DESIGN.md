# Signal over Noise 設計與計畫

2026-12-07 寫，同日依 Austin 確認的 7 項修改改版。

## 一、要做到的事

每天手動執行一次程式，從 17 個 RSS 來源抓新聞（2026-12-11 從 8 個換成 17 個，見 `sources.txt`），用 `keywords.txt` 的關鍵字篩選並排序，產出一份文字簡報 `brief_日期.txt`。

價值：減少雜訊、集中重點。

限制（Austin 2026-12-07 定案）：feedparser 加標準函式庫、全部程式 150 行以內、初學者寫法、每個函式只做一件事、不加多餘功能。

行數上限 2026-12-10 放寬成 151 行（Austin 2026-12-10）：最後一行 `main()` 改成 `if __name__ == "__main__":` 加 `main()` 兩行。原因是測試載入程式時，最後一行會直接執行 `main()`，重新抓新聞並覆蓋當天的 brief；當天就因此把人工審核過的 60 則版本蓋成 64 則版本，審核版另存成 `brief_2026-12-10_reviewed.txt`。

行數上限 2026-12-10 晚上第二次放寬：Austin 當晚指定第三階段新增網頁版簡報（`brief_日期.html`，寫檔後自動用瀏覽器打開），程式從 151 行變成 222 行；同晚依第二輪審查修改（表格樣式、只比對一次、沒有新聞時的網頁、拆長行，刪掉 `count_keywords`）後是 230 行。新增 `find_keywords`、`make_row`、`make_table`、`make_html`、`save_html`、`open_in_browser`、`clean_titles`、`save_all` 8 個函式，加上 3 個 import 和 1 個樣式變數 `STYLE`；每個函式仍在 15 行以內。

行數規則改寫（Austin 2026-12-10 晚上，第二輪審查決定）：取消總行數上限，只保留「每個函式（含 def 那一行）最多 15 行」。理由：總行數會隨功能增加而改，函式長度才影響能不能逐行解釋。上面「150 行以內」「放寬成 151 行」的紀錄保留當歷史，已不適用。

同晚的規則（Austin 2026-12-10 三階段升級指令）：不用 comprehension、lambda、class、try；只用 Python 內建模組加 feedparser，不裝新套件；網頁只用簡單的內嵌 CSS（字型、行距、最大寬度），不用 JavaScript。這一條取代下面「try 可以用」。

補充規則（Austin 2026-12-10）：
- 只用基礎語法：變數、list、dict、for、if、函式、with open。
- 不用 list comprehension、lambda、class、裝飾器；try 可以用。
- 整字比對不用 re（正規表示式），改用 lower() 加 split() 再去掉標點來比對。
- 排序用 sorted 加一個具名的小函式當 key，不用 lambda。
- 每個函式 15 行以內（含 def 那一行），盡量加一行中文註解說明用途。這是目前唯一的行數規則，總行數不設上限（2026-12-10 晚上）。

互動介面（2026-12-11 Austin 指定 Streamlit 任務）：`app.py` 另外用 streamlit，`signal_over_noise.py` 仍然只用 feedparser 加標準函式庫；`app.py` 也照同樣的語法規則和 15 行上限。

裝飾器的例外（Austin 2026-12-11 12:23 決定）：`app.py` 的 `@st.cache_data` 保留，是「不用裝飾器」的唯一例外，只限 `app.py`。原因：不快取的話，介面上每次改篩選條件，都要重抓 17 個來源。

try 的例外（Austin 2026-12-11 決定，12:23 確認保留）：`socket.setdefaulttimeout(20)`，`fetch_feed` 用一個 `try` 接住 `OSError`，印警告後跳過這個來源。這是整個專案唯一允許的 `try`，只用在這裡。原因：來源連不上或超過 20 秒沒回應時就跳過那個來源，不讓整支程式中斷；實測不接住的話，feedparser 會丟出 `TimeoutError` 讓程式停掉。

每六小時自動更新（Austin 2026-12-11 決定）：網頁簡報檔和互動介面兩個都要。
- 網頁簡報檔：Windows 工作排程器每六小時執行 `run_brief.bat`；主程式加上 `--no-browser` 時不打開瀏覽器（Austin 選「加一個排程時不打開瀏覽器的選項」），用 `sys.argv` 判斷。排程要使用者自己登記（README 有指令），因為那是改系統設定。
- 互動介面：Austin 選「只用 Python」的做法 D：`st.fragment(auto_refresh, run_every=REFRESH_SECONDS)()`，以一般函式呼叫的方式使用，沒有寫成 `@` 裝飾器；`auto_refresh` 在介面開滿六小時時呼叫 `st.rerun()`；快取 `ttl` 同步改成六小時。`st.fragment` 本身是 Streamlit 的裝飾器函式，這點已告知 Austin。比較過的做法：`st.html` 放網頁自動重新整理（實測被 Streamlit 拿掉，無效）、`components.html` 放 JavaScript（實測有效，但會用到 JavaScript）、只改快取時間（畫面不會自己更新）。

排序改成最新的在最上面（Austin 2026-12-11 決定）：起因是 Austin 看到重新抓取後第一則一直是舊新聞（原本依分數排，3 分的舊新聞一直在最前面）。Austin 原話：「依照快訊新舊排序，最新的顯示在最上面」。做法：`make_news` 多存完整發布時間 `time`，`main` 改用 `sort_newest_first`（先依分數排，再依時間新到舊排，Python 的 sorted 是穩定排序，所以同時間的分數高的在前）。互動介面選「全部」時保留 AI 整組排前面（Austin 選「保留 AI 排前面」），各組內新到舊。

## 二、檔案結構

```
signal_over_noise/
├── signal_over_noise.py   主程式：抓取、清理、計分、去重、排序、存文字版和網頁版簡報
├── app.py                 本機互動介面（Streamlit），import 主程式的函式，不複製程式碼（2026-12-11 加）
├── keywords.txt           關鍵字，一行一個，可以是詞組（你改這裡，不用改程式）；2026-12-11 起 51 個
├── keywords_ai.txt        AI 主題的關鍵字，互動介面用來分 AI／總經（2026-12-11 加）
├── sources.txt            RSS 網址，一行一個（2026-12-10 由 feeds.txt 改名；2026-12-11 起 17 個）
├── requirements.txt       需要安裝的套件：feedparser==6.0.14、streamlit==1.68.0
├── .streamlit/config.toml 互動介面的配色和字型（2026-12-11 加）
├── run.bat、run.command   Windows、Mac 一鍵啟動（2026-12-11 加）
├── run_brief.bat          Windows 排程用，執行主程式加 --no-browser（2026-12-11 加）
├── .gitattributes         啟動檔的換行設定（2026-12-11 加）
├── README.md              給使用者看的介紹、快速開始、已知限制、免責聲明
├── LICENSE                MIT 授權（2026-12-11 加）
├── NOTES.md               每段程式的逐行說明與自問
├── DESIGN.md              這份設計
├── REPORT_2026-12-10.md   12/10–12/11 的開發回報（2026-12-11 放進 repo）
├── brief_日期.txt、brief_日期.html   程式產出的簡報，列在 .gitignore，不放進 repo
└── brief_2026-12-10_reviewed.txt     第一輪人工審核用的 60 則版本（存檔，不放進 repo）
```

`sources.txt` 只存網址。程式依照這些網址，到網路上抓 RSS 來源的新聞。`brief_*.txt` 和 `brief_*.html` 列在 `.gitignore`，不放進 GitHub repo。

## 三、一則新聞的資料長相

每則新聞用一個 dict 裝：

```python
{"title": "標題", "summary": "摘要", "link": "網址", "date": "12/07", "source": "cnbc.com", "score": 2}
```

- `summary`：RSS 自帶的摘要，清理後截到 150 個字元；來源沒給就是空字串（2026-12-11 加，Nature、ECB 沒有摘要）。
- `date`：用 `entry.get("published_parsed")` 取發布時間，轉成「月/日」。來源沒給日期就是 `"--/--"`，程式不會因此停掉。
- `source`：網址裡的網站名稱，去掉 `www.`（Austin 2026-12-10 照新規格改）。
- `score`：計分時才加上去。
- `keywords`：計分時一起加上去，是這則標題命中的關鍵字清單，給網頁版顯示用（2026-12-10 晚上加）。

## 四、簡報的樣子

每則一行，格式是 `[MM/DD] 標題 - 來源（分數）`（Austin 2026-12-10 照新規格改，取代原本「下一行放網址」）：

```
[12/09] Federal Reserve hikes US interest rate and signals further rises likely in 2027 - feeds.bbci.co.uk（2）
[12/08] India to release bulk whisky held in trade tariff row - feeds.bbci.co.uk（2）
```

沒有日期的新聞，開頭是 `[--/--]`。一則都沒有時，簡報內容是「今天沒有符合關鍵字的新聞」。

網頁版 `brief_日期.html`（Austin 2026-12-10 晚上加）：最上面是「Signal over Noise」、日期、三個數字「抓取 N 則 → 篩選後 N 則 → 去重後 N 則」，下面是排名表格，欄位是名次、分數、命中關鍵字、來源、日期、標題；標題是連結，點了開新分頁到原文。標題、連結、來源等文字都先用 `html.escape()` 處理，`&`、`<`、`>`、`"` 不會弄壞頁面。一則都沒有時，不放表格，改放一句「今天沒有符合關鍵字的新聞」，和文字版一致。表格樣式（第二輪審查加，為了投影看得清楚）：框線合併、文字靠左、內距 6px 10px、每列淺灰底線、表頭淺灰底色、表頭文字不換行。2026-12-11 Austin 決定改成電子報風，只換 CSS、表格結構不動：米白底、置中窄欄、大標和新聞標題用襯線字、名次是紅棕色大數字、表頭改成透明底的小灰字；每則標題下面多一行摘要。

## 五、架構：函式分工

| 週 | 函式 | 輸入 | 輸出 | 只做一件事 |
|---|---|---|---|---|
| 一 | `read_lines` | 檔名 | 字串清單 | 讀文字檔，跳過空行和 # 註解（已寫好） |
| 三 | `get_date` | 一則新聞 | 一段文字 | 取發布日期排成「月/日」，沒有日期回傳 `--/--` |
| 12/11 | `make_news` | 一則 RSS 新聞、網址 | 一則新聞 | 把標題、摘要、連結、日期、來源放進 dict（從 `fetch_feed` 拆出來，讓它維持 15 行以內） |
| 一 | `fetch_feed` | 一個網址 | 新聞清單 | 抓一個 RSS，每則交給 `make_news` 取出標題、摘要、連結、日期（交給 `get_date`）、來源；一則都沒抓到就印警告、回傳空清單（2026-12-11 拆出 `make_news`） |
| 一 | `fetch_all` | 網址清單 | 新聞清單 | 把所有來源的新聞合成一個清單 |
| 三 | `clean_text` | 一段文字 | 一段文字 | 去掉 HTML 標籤（2026-12-11 起每個標籤換成一個空格），把 `&#8217;` 這類 HTML 編碼換回原本的字（2026-12-11 加），連續的空白併成一個；結果就是簡報上顯示的標題 |
| 12/11 | `is_tag_start` | 一個字 | 是或否 | 判斷 `<` 後面那個字是不是標籤開頭（英文字母、/、!），給 `clean_text` 用 |
| 12/11 | `shorten` | 一段文字、字數上限 | 一段文字 | 超過上限就退到最後一個空格截短，結尾加「…」；給摘要用 |
| 三 | `simplify` | 一段文字 | 一段文字 | 轉小寫，字母和數字以外換成空格，前後各加一個空格；給 `find_keywords` 比對用 |
| 三晚 | `find_keywords` | 標題、關鍵字清單 | 字串清單 | 標題和關鍵字都先 `simplify`，再找「 關鍵字 」，回傳符合的關鍵字（整字比對、不分大小寫） |
| 三 | `keep_relevant` | 新聞清單、關鍵字清單 | 新聞清單 | 每則記下命中的關鍵字，分數是命中清單的長度，只留 1 分以上（原本的 `count_keywords` 2026-12-10 第二輪審查刪除，避免同一標題比對兩次） |
| 三 | `remove_duplicates` | 新聞清單 | 新聞清單 | 標題完全相同，只留第一則 |
| 三 | `get_score` | 一則新聞 | 整數 | 回傳分數，給 `sort_by_score` 排序用 |
| 三 | `sort_by_score` | 新聞清單 | 新聞清單 | 分數高的排前面，同分維持原本順序（2026-12-11 起只給 `sort_newest_first` 用） |
| 12/11 | `get_time` | 一則 RSS 新聞 | 一段文字 | 取完整發布時間「年-月-日 時:分:秒」，沒有時間回傳空字串；存在 dict 的 `time` |
| 12/11 | `get_time_key` | 一則新聞 | 一段文字 | 回傳 `time`，給 `sort_newest_first` 排序用 |
| 12/11 | `sort_newest_first` | 新聞清單 | 新聞清單 | 先依分數排，再依發布時間新到舊排；同時間分數高的在前，沒有時間的排最後 |
| 三 | `make_brief` | 新聞清單 | 一段文字 | 每則排成一行「[月/日] 標題 - 來源（分數）」 |
| 三 | `save_brief` | 一段文字 | 檔名 | 存成 `brief_今天日期.txt` |
| 三晚 | `make_row` | 名次、一則新聞 | 一段文字 | 排成網頁表格的一列，文字先 `html.escape`；2026-12-11 起標題下面放摘要 |
| 三晚 | `make_table` | 新聞清單 | 一段文字 | 排成整個表格，名次從 1 開始 |
| 三晚 | `make_html` | 新聞清單、三個則數 | 一段文字 | 組出完整網頁：標題、日期、三個數字、表格；沒有新聞時改放「今天沒有符合關鍵字的新聞」 |
| 三晚 | `save_html` | 一段文字 | 檔名 | 存成 `brief_今天日期.html` |
| 三晚 | `open_in_browser` | 檔名 | 網址 | 用 `pathlib` 轉成絕對路徑的 `file://` 網址，用 `webbrowser` 打開 |
| 三晚 | `clean_articles` | 新聞清單 | 無 | 每則標題交給 `clean_text`；摘要 `clean_text` 後再 `shorten` 到 150 個字元；不是 http 開頭的連結清成空字串（原名 `clean_titles`，2026-12-11 連摘要一起清而改名；從 `main` 拆出來，讓 `main` 維持 15 行） |
| 三晚 | `save_all` | 新聞清單、三個則數 | 無 | 存文字版、印前 10 則、存網頁版並打開；執行時加 `--no-browser` 就不打開（2026-12-11 加，排程用）（從 `main` 拆出來） |
| 一到三 | `main` | 無 | 無 | 依序：讀設定、抓取、清理、評分篩選、去重複、排序，記下三個則數，交給 `save_all` |

「週」欄的「三」指 12/10 實際寫的那一次；原本排在週二、週三的函式，都在 12/10 一起完成。`simplify`、`get_score`、`get_date` 是 12/10 加的小幫手，不在原本的清單裡；`get_date` 是為了讓 `fetch_feed` 維持 15 行以內才拆出來的。

延到 12/12 之後（Austin 2026-12-10）：兩層加權關鍵字、每個來源最多 2 篇、標題關鍵字重疊去重複；摘要比對要先處理的兩個問題：摘要字黏在一起（`clean_text` 拿掉 HTML 標籤時沒補空格，例如 `2040Just`）、HTML 編碼沒轉回（例如 `&#039;`）。這兩個問題 2026-12-11 都已處理（標籤換成空格、`html.unescape`），但計分仍然只比對標題。

第二輪規則（Austin 2026-12-10，12/12 之後才實作）：同一事件的報導合併成一組，每組最多呈現三家不同媒體的觀點；每家媒體只取分數最高的一則，其餘收起並註明「另有 N 則」；合併方式待設計，例如比對標題關鍵字重疊的程度和發布時間。

## 六、流程

```mermaid
flowchart TD
    A[讀 keywords.txt 和 sources.txt] --> B[依 sources.txt 的網址抓 RSS 來源]
    B --> B2[清理標題和摘要，摘要截到 150 個字元]
    B2 --> C[每則用關鍵字計分，刪掉 0 分]
    C --> D[去掉重複的新聞]
    D --> E[依發布時間排序，最新的在最上面]
    E --> F[寫出 brief_日期.txt]
    F --> G[寫出 brief_日期.html，用瀏覽器打開]
```

互動介面 `app.py` 用同一套函式做到 B2 → C → D → E，再加上主題分類（AI／總經）和側欄篩選，不寫檔。

## 七、設計決定與理由

| 決定 | 理由 | 代價 |
|---|---|---|
| 關鍵字比對：標題前後各加一個空格，找「 關鍵字 」 | 支援 interest rates 這種多字詞組；2026-12-07 實測 181 則，標題含 "ai" 字母的 62 則，真的是 AI 這個字的只有 40 則（例如 "budget airlines"），前後加空格可以排除這種誤判 | 單數和複數要分開寫進 keywords.txt |
| 去重複比對「清理過、完全相同的標題」（Austin 2026-12-10 照新規格改，原本比對轉小寫、去標點後的標題） | 12/07 實測：用標題抓到 16 則重複，用連結只抓到 10 則 | 大小寫或標點不同就當成兩則；不同媒體報導同一件事、標題寫法不同，也抓不到 |
| 清理和比對分開：`clean_text` 只去標籤和空白，轉小寫、換標點交給 `simplify`（2026-12-10） | 清理後的標題要直接放進簡報，轉小寫、去標點會讓標題變難讀 | 多一個函式 |
| 來源用網址的網站名稱（2026-12-10） | 2026-12-10 印出 RSS 自己寫的名稱：CNBC 是 `US Top News and Analysis`，兩個 BBC 來源都叫 `BBC News`，Al Jazeera 是一整句長標題 | 顯示的是 `feeds.bbci.co.uk` 這種網址，不是媒體正式名稱 |
| 只比對標題，不比對摘要 | 規格原本只取標題、連結、日期；2026-12-11 Austin 決定把 RSS 摘要截到 150 個字元，顯示在網頁簡報和 Streamlit 卡片上，但計分仍然只看標題。2026-12-10 測過「標題加摘要比對」：篩選後從 76 則變 98 則（多 22 則），去重複後從 71 則變 90 則（多 19 則）；差 3 則是因為新增的 22 則裡有 3 則和別則標題相同，被去重複刪掉（當時用 27 個關鍵字，還含 Federal Reserve），Austin 判斷其中約一半是雜訊（節目名、非經濟主題），所以維持只比對標題，等第二輪審核完成後再加入（Austin 2026-12-10） | 標題沒寫到關鍵字的相關新聞會被漏掉 |
| 一則都沒抓到才印警告 | Fed 來源會出現編碼提醒（宣告 us-ascii，實際是 utf-8），但 20 則都正常讀到；只看「有沒有提醒」會誤報 | 抓到一半就出錯的情況不會警告 |
| 全部只用 `for`、`if` | 初學者寫法 | 程式會比進階寫法長幾行 |
| 去重複用清單記錄看過的標題，不用 set | 少學一個新概念 | 資料量小（約 200 則），速度沒有差別 |

## 八、計畫

| 日期 | 時段 | 要做的事 | 完成的樣子 |
|---|---|---|---|
| 12/7 週一 | 20:00–21:30 | 第 1 段（已完成）；第 2 段 `fetch_feed`、`fetch_all`，`main` 改寫（已完成） | 執行後印出 8 個來源的標題與日期；NOTES.md 第 2 段與 3 題 |
| 12/8 週二 | 20:00–21:30 | `clean_text`、`count_keywords`、`keep_relevant`、`remove_duplicates`、`sort_by_score` | 印出依分數排好的新聞；NOTES.md 第 3 段與 3 題 |
| 12/9 週三 | 20:00–21:30 | `make_brief`、`save_brief`；從頭到尾跑一次；保留當天的 brief 檔和一張執行畫面截圖，放進 repo 當 Demo 備案。跑通後：NOTES.md 的電腦路徑改成通用寫法；新增 README.md、requirements.txt、LICENSE；Austin 明確同意後推上 GitHub | 資料夾出現 `brief_2026-12-09.txt` 和截圖；GitHub repo 上線，能用 Download ZIP 下載 |
| 12/10 週四 | 20:00–21:30 | 6 到 7 張投影片（照老師大綱）；作品集頁簡單版上線（問題與動機、repo 連結、成果截圖）；簡報最後一頁放作品集頁的 QR code；計時排練兩次 | 兩次排練都在 3 到 5 分鐘內；QR code 掃得到作品集頁 |
| 12/11 週五 | 上課 | 課前或下課時間：在老師電腦上 Download ZIP、解壓縮、`cd` 進資料夾、`pip install feedparser`、試跑一次（失敗就改用自己的電腦，見第十一節第 3 點）；報告；報告後補作品集頁完整版（內容見第十一節第 4 點） | 課前試跑成功 |
| 12/7 週一 | 下課後 | Austin 問老師能不能在他的電腦裝套件、Python 是哪一版。如果不能裝，要用 `urllib.request` 加 `xml.etree.ElementTree` 改寫 fetch（等 Austin 確認後才做），時間要另外排 | |

擱置的問題（開源說法、使用條款、表單文字）2026-12-07 都已處理，見第九、十節。套件維持 feedparser 加標準函式庫，程式不改（Austin 2026-12-07 定案）；已送出的表單第 30 列寫「只用標準函式庫」，Austin 會自己改成「使用 feedparser 套件解析 RSS，其餘為 Python 標準函式庫」。

每段程式都照同一個順序：先跑過確認結果，再寫 NOTES.md，問你 3 題。

## 九、已知限制（報告時要講）

- 不同媒體報導同一件事、但標題不同的新聞，去重複抓不到；標題只差大小寫或一個標點，也會當成兩則。
- 只看標題；標題沒寫到關鍵字的相關新聞會漏掉。
- 單字比對會收進只是碰到關鍵字的新聞：2026-12-10 人工審核刪掉 3 則，見第十三節。
- 日期用的是 feedparser 換算成的世界標準時間（UTC），台灣快 8 小時，所以 UTC 16:00 以後發布的新聞，顯示的日期會比台灣日期早一天（推測，週三實際跑時核對）。
- 8 個來源的使用條款（2026-12-07 的舊來源）：見第十節。2026-12-11 換成 17 個來源後，條款只讀過其中的 Federal Reserve、CNBC、BBC；其他來源的條款沒查。舊紀錄：Fed、BBC、NPR 允許；CNBC、Al Jazeera、The Guardian 的條款禁止自動程式，照字面看不允許。這 4 個來源 Austin 2026-12-07 決定先留在 feeds.txt。
- 已解決：價值改成「減少雜訊、集中重點」，不再說新聞是「第一手」；另外加了 Fed 新聞稿當第一手官方來源（2026-12-07）。
- 已解決：未來規劃的說法改成「開源到 GitHub，讓大家可以照著改成自己的新聞簡報」（Austin 2026-12-07）。
- 2026-12-11 檢查發現的問題（Austin 原本決定報告後修，同日改成上台前修；第 3 項維持現狀）：
  - 已修：`clean_text` 遇到標題裡真的 `<` 會把後面到 `>` 的字刪掉；改成 `<` 後面接英文字母、`/`、`!` 才算標籤（新增 `is_tag_start`）。
  - 已修：`fetch_feed` 沒有逾時（見第一節）。
  - `clean_text`：每個標籤都補空格，`Open<b>AI</b>` 會變成 `Open AI`，對不到 OpenAI（Austin 決定維持每個標籤都補空格）。
  - 已修：`shorten` 會切掉剛好放得下的字；改成多看一個字再找空格。
  - 已修：`javascript:` 這類不是 http 開頭的連結，`clean_articles` 會清掉。
  - 已修：`app.py` 日期選單跨年排序錯；新增 `date_key`，月份比這個月大的算去年。

## 十、參考資料：RSS 使用條款（2026-12-07 讀取，簡單版）

問題：是否允許個人透過 RSS 閱讀。以下「判讀」是讀條款原文後的理解，不是各家明文回答 RSS 的問題。

| 來源 | 判讀 | 條款網址 |
|---|---|---|
| Federal Reserve | 允許：網站內容除另有標示外屬公有領域，可複製散布，請註明出處 | https://www.federalreserve.gov/disclaimer.htm |
| CNBC | 條款沒有提到 RSS；授權個人非商業使用，但「Prohibited Actions」第 12 項禁止用機器人、爬蟲等工具存取或彙整內容，自動抓取看起來不允許 | https://www.cnbc.com/terms/ ；https://versantmedia.com/terms/ ；https://www.versantmedia.com/terms/prohibited-actions |
| Al Jazeera | 條款沒有提到 RSS；第 6 條寫只限個人非商業使用，同一條也禁止 scraper、bot 等自動化工具，自動抓取看起來不允許 | https://www.aljazeera.com/terms-and-conditions |
| BBC（2 個來源） | 允許：頁面說明怎麼用新聞閱讀器讀 RSS，放在自己網站要註明「BBC News」、不能用 BBC 標誌；這頁最後更新是 2011 年，完整規定指向另一頁 Terms of Use（沒讀） | https://www.bbc.co.uk/news/10628494 |
| The Guardian（2 個來源） | 條款開頭把 RSS 列為存取方式之一，限個人非商業使用；第 3 節禁止用 bot、scraper、crawler 等自動程式讀取或蒐集內容（除非條款另有寫明或書面同意）。照字面看，程式自動抓取不允許 | https://www.theguardian.com/help/terms-of-service |
| NPR | 允許：Content Feeds（標題、摘要、連結）可用於個人非商業用途，要註明「NPR」並附回原文的連結 | https://www.npr.org/about-npr/179876898/terms-of-use |

## 十一、發布與展示計畫（Austin 2026-12-07 定案）

### 1. 程式碼存放（週三全部跑通後執行）

1. 公開放上 GitHub repo。
2. 推上去之前：把 NOTES.md 裡電腦的完整路徑（C:\Users\Austin\...）改成通用寫法，例如「先 cd 進專案資料夾」。
3. 新增 README.md，內容包括：這個工具做什麼、怎麼執行（安裝 Python、`pip install feedparser`、修改 keywords.txt 和 feeds.txt、執行程式）、一段實際產出的簡報範例、已知限制，最後附上作品集頁的連結。
4. 新增 requirements.txt，內容只有 feedparser。
5. 新增 MIT 授權檔 LICENSE。

### 2. Demo 流程（總共約 4 分鐘，另留 1 分鐘緩衝）

| 順序 | 內容 | 時間 |
|---|---|---|
| 1 | 問題與動機 | 1 分鐘 |
| 2 | 現場執行並打開產出的簡報 | 1 分半 |
| 3 | 怎麼做的、用了哪些套件 | 1 分鐘 |
| 4 | 心得與未來規劃 | 30 秒 |

備用方案：週三把跑通時的 brief 檔和截圖存好，放進 GitHub repo（Austin 2026-12-07，原本寫「放桌面」，因為報告用老師的電腦而改），現場網路出問題時直接打開。

### 3. 現場環境

1. 用老師的電腦簡報，從 Austin 的網站進入專案作品集頁。
2. 老師的電腦有 Python。上台前在那台電腦執行 `pip install feedparser`。Austin 會先問老師能不能裝套件，以及 Python 版本。
3. 如果不能裝套件：改用 Python 內建的 `urllib.request` 加 `xml.etree.ElementTree` 重寫 fetch 的部分。這是備案，等 Austin 確認後才做，現在不動。
4. 網路先用教室 Wi-Fi，手機熱點當備用。
5. 確認投影機接頭（HDMI 或 Type-C），終端機字體調到 20 以上。
6. 程式檔案從 GitHub repo 下載到老師的電腦，用 Download ZIP：打開 repo 頁面，點 Code，再點 Download ZIP，解壓縮後 `cd` 進資料夾（Austin 2026-12-07）。不需要 git，所以 repo 要在週五報告前推上去。前置作業提前做（Austin 2026-12-07，取代原本的「輪到 Austin 報告時才下載」）：下課時間或課前，先在老師電腦上 Download ZIP、解壓縮、`cd` 進資料夾、執行 `pip install feedparser`，再試跑一次。輪到 Austin 報告時直接執行程式。如果課前試跑失敗（不能裝套件或網路不通），報告時改用 Austin 自己的電腦；網路不通時程式抓不到新聞，就在自己的電腦上打開 repo 裡的備用 brief 檔和截圖，自己的電腦也要確認投影機接頭。

### 4. 作品集頁（放在 austinwu.online）

1. 週四先上簡單版：問題與動機、GitHub repo 連結、成果截圖。簡報最後一頁放這頁的 QR code。
2. 週五報告後補完整版：嵌入簡報（旁邊附 PDF 下載）、每個函式一句話的說明（細節連到 repo 的 NOTES.md）、流程圖、已知限制與取捨、怎麼用 AI 從零學會這個專案、資料來源與使用條款表、心得與未來規劃、老師的回饋。
3. 以英文為主，或中英雙語。

## 十二、關鍵字（26 個：2026-12-07 確認 23 個；2026-12-10 Austin 加 Fed、FOMC、ChatGPT、Anthropic，刪掉 Federal Reserve）

這一節是 12/10 的歷史紀錄。2026-12-11 Austin 改主軸（AI 優先，其次總經、央行、供應鏈），關鍵字換成 51 個（AI 26 個、總經與產業鏈 25 個），trade、stocks、markets 已經拿掉；目前的清單以 `keywords.txt` 為準。

Federal Reserve 2026-12-10 刪除：當天對到 16 則，其中 11 則只靠它進來，全部是 Fed 自己的行政新聞稿（銀行申請核准、執法行動等）；刪掉後 brief 從 71 則變 60 則。另外 5 則還有其他關鍵字（Fed、FOMC、interest rate、economic），照樣留下。

「為什麼要加」是 Claude 依主題「AI 與全球經濟」整理的用途說明，不是 Austin 的原話；類別是 Claude 分的，只用在統計。

| 關鍵字 | 類別 | 為什麼要加 |
|---|---|---|
| AI | AI | 主題的核心字，標題最常用的寫法 |
| artificial intelligence | AI | AI 的全名，有些標題寫全名 |
| OpenAI | AI | 常上新聞的 AI 公司（印象，未查證） |
| Nvidia | AI | AI 晶片公司，消息也會牽動股市 |
| chips | AI | 晶片是 AI 運算的硬體，也常出現在貿易新聞 |
| semiconductor | AI | 晶片產業的正式說法 |
| TSMC | AI | 台積電，晶片代工廠，和台灣直接相關 |
| inflation | 經濟 | 通膨，物價的主要指標 |
| interest rate | 經濟 | 利率，央行政策的核心 |
| interest rates | 經濟 | 同上，複數形；比對整個字，單複數要分開寫 |
| tariff | 經濟 | 關稅，貿易政策 |
| tariffs | 經濟 | 同上，複數形 |
| central bank | 經濟 | 央行 |
| central banks | 經濟 | 同上，複數形 |
| economy | 經濟 | 「經濟」本身 |
| economic | 經濟 | economy 的形容詞，例如 economic growth |
| recession | 經濟 | 經濟衰退 |
| GDP | 經濟 | 國內生產毛額，衡量經濟規模 |
| trade | 經濟 | 貿易，例如 trade war、trade deal；比對整個字，所以 "trading" 不算 |
| stocks | 經濟 | 股市 |
| markets | 經濟 | 市場，例如 US markets |
| Taiwan | 台灣 | 台灣相關的 AI 與經濟新聞 |
| Fed | 經濟 | Federal Reserve 的簡稱，新聞標題常用；比對整個字，所以不會對到 Federal（2026-12-10 加） |
| FOMC | 經濟 | 聯準會的利率決策會議（Federal Open Market Committee）的縮寫（2026-12-10 加） |
| ChatGPT | AI | OpenAI 的聊天機器人產品；標題常只寫產品名（2026-12-10 加） |
| Anthropic | AI | AI 公司，Claude 的開發者（2026-12-10 加） |

2026-12-07 用第 1、2 段的程式重跑一次（統計用，不是週二的程式）：抓到 201 則；標題符合 AI 類的 51 則、經濟類的 24 則（兩類都符合的 4 則），Taiwan 0 則，至少符合一個的 71 則。

## 十三、第一輪人工審核（2026-12-10，brief_2026-12-10_reviewed.txt）

| 步驟 | 數量 |
|---|---|
| 抓取 | 196 則 |
| 關鍵字篩選後 | 65 則 |
| 去除重複標題後 | 60 則 |
| 人工把同一事件的報導合併後 | 40 個事件 |

- 60 則中有 27 則是同一事件的重複報導，併成 7 組（60 − 27 + 7 = 40）。
- 最多的是「Fed 12/09 升息決議」，一個事件有 11 則。
- 40 個事件保留 37 個（約 93%），刪除 3 個：

| 標題 | 來源 | 碰到的關鍵字 |
|---|---|---|
| India to release bulk whisky held in trade tariff row | BBC | trade、tariff |
| More teetotallers, more trade wars - the woes facing California's wine industry | BBC | trade |
| What a US soldier's Maduro betting trial could mean for prediction markets | Al Jazeera | markets |

刪除原因：這 3 則都只是標題碰到關鍵字，本身和 AI 或總體經濟無關，顯示單字比對的極限。

決定（Austin 2026-12-10）：
- 第一輪程式維持不變，不加排除關鍵字，避免只針對這次的結果調整。
- 第一輪定案，以目前版本作為 2026-12-11 報告的 Demo 版本。
