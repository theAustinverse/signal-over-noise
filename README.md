# Signal over Noise：每日 AI 與全球經濟新聞簡報

從 17 個 RSS 新聞來源抓新聞，用關鍵字篩選、排序，產出一份一行一則的文字簡報。

這是台北商業大學（NTUB）證照班的 Python 期末專題。

## 動機

每天的新聞很多，跟 AI 和全球經濟有關的只占一部分。這個工具想減少雜訊，把重點集中在一份簡報裡。

## 功能

- 讀取 `sources.txt` 裡的 RSS 網址，抓下每則新聞的標題、連結、發布日期和來源網站
- 去掉標題裡的 HTML 標籤和多餘空白
- 用 `keywords.txt` 的關鍵字比對標題（整字比對、不分大小寫），符合幾個關鍵字就得幾分，0 分的不收
- 標題完全相同的新聞只留一則
- 依分數由高到低排序，同分的維持原本順序
- 存成文字版 `brief_執行當天日期.txt`，並在畫面上印出前 10 則
- 另外存成網頁版 `brief_執行當天日期.html`（名次、分數、命中關鍵字、來源、日期、標題連結），並自動用瀏覽器打開

簡報每則一行，格式是：

```
[月/日] 標題 - 來源網站（分數）
```

來源沒有提供日期時，開頭會顯示 `[--/--]`。

## 安裝與執行

1. 安裝 Python 3（開發時用的是 Python 3.14）。
2. 先 `cd` 進專案資料夾，安裝套件：

   ```
   pip install -r requirements.txt
   ```

3. 想改關鍵字或新聞來源，就編輯 `keywords.txt` 或 `sources.txt`，一行一個，`#` 開頭的行是註解，程式會跳過，不用改程式。
4. 在專案資料夾裡執行：

   ```
   python signal_over_noise.py
   ```

   程式用相對路徑找 `keywords.txt` 和 `sources.txt`，站在別的資料夾執行會找不到檔案。

## 互動介面

`app.py` 是本機用的互動介面（Streamlit），在瀏覽器裡依來源、關鍵字、最低分數、日期和主題（AI／總經）篩選新聞，看各來源則數和關鍵字命中次數的長條圖，用卡片或表格瀏覽結果。只在自己的電腦上跑，沒有部署到網路上。

1. 第一次使用，先在專案資料夾建立 `.venv` 並安裝套件：

   ```
   python -m venv .venv
   .\.venv\Scripts\pip.exe install -r requirements.txt
   ```

2. 啟動：

   ```
   .\.venv\Scripts\streamlit.exe run app.py
   ```

3. 瀏覽器打開 http://localhost:8501 （通常會自己打開）。
4. 要關閉時，在執行它的終端機按 Ctrl+C；只關瀏覽器分頁不會停止它。

## 使用的套件

- [feedparser](https://pypi.org/project/feedparser/) 6.0.14：解析 RSS
- 其餘都是 Python 標準函式庫：`time`、`html`、`pathlib`、`webbrowser`

## 檔案結構

```
signal-over-noise/
├── signal_over_noise.py   主程式
├── keywords.txt           關鍵字，一行一個，可以是詞組
├── sources.txt            RSS 網址，一行一個
├── requirements.txt       需要安裝的套件（feedparser 6.0.14）
├── DESIGN.md              設計決定與計畫
├── NOTES.md               每段程式的逐行說明
└── README.md              這份說明
```

執行後產生的 `brief_*.txt` 和 `brief_*.html` 不放進 repo。

## 已知限制

- 單字比對會混進雜訊：標題只要碰到關鍵字就會被收進來，就算內容和 AI 或經濟無關。例如 trade、tariff、markets 這類字，也會對到其他主題的新聞。
- 只去除完全相同的標題：不同媒體報導同一件事、標題寫法不一樣時，會被當成不同新聞。
- 日期可能差一天：日期用 UTC 時間計算，和台灣時間比對時可能差一天。

## 免責聲明

這是個人學習專案，不轉載文章內容，簡報裡只有新聞標題、來源網站和發布日期。

部分來源（如 The Guardian、CNBC、Al Jazeera）的使用條款限制自動抓取，使用者需要自行遵守各來源的條款。
