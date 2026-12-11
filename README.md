# Signal over Noise：每日 AI 與全球經濟新聞簡報

從 17 個 RSS 新聞來源抓新聞，用關鍵字篩選、排序，產出一份一行一則的文字簡報。

這是台北商業大學（NTUB）證照班的 Python 個人專題。

## 快速開始

### 1. 下載程式

兩種方式擇一：

- 在 GitHub 頁面按綠色的 Code 按鈕 → Download ZIP，下載後解壓縮。資料夾名稱會是 `signal-over-noise-main`。
- 用 git 下載：

  ```
  git clone https://github.com/theAustinverse/signal-over-noise.git
  ```

### 2. 安裝 Python 和 VS Code

1. 安裝 Python 3.11 以上（開發時用 Python 3.14）：https://www.python.org/downloads/
   - Windows 安裝時，記得勾選「Add python.exe to PATH」。
2. 安裝 VS Code：https://code.visualstudio.com/
3. 在 VS Code 左邊的 Extensions 搜尋「Python」，安裝 Microsoft 出的 Python 擴充套件：https://marketplace.visualstudio.com/items?itemName=ms-python.python

### 3. 用 VS Code 打開專案

1. File → Open Folder，選剛才下載的專案資料夾。
2. 按 Ctrl+`（反引號，在 Esc 下面）打開終端機。終端機會自動停在專案資料夾，之後的指令都在這裡輸入。

### 4. 建立虛擬環境並安裝套件

第一次使用才需要做。虛擬環境 `.venv` 會把這個專案的套件和電腦上其他 Python 專案分開。

Windows（PowerShell）：

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Mac（Terminal）：

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

啟動成功後，終端機每一行開頭會出現 `(.venv)`。之後每次重新打開終端機，都要先執行上面第二行啟動虛擬環境，再執行程式。

### 5. 執行

主程式（抓新聞、存成 txt 和網頁，並自動打開網頁）：

```
python signal_over_noise.py
```

互動介面（瀏覽器打開 http://localhost:8501，通常會自己打開）：

```
streamlit run app.py
```

要停止時，在終端機按 Ctrl+C。只關瀏覽器分頁不會停止互動介面。

### 常見問題

- PowerShell 顯示不允許執行 `Activate.ps1`（訊息裡有 running scripts is disabled）：執行下面這行，再重新啟動虛擬環境。它只改你這個使用者的設定，允許執行本機的腳本。

  ```
  Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
  ```

- 找不到 `keywords.txt`（`FileNotFoundError`）：程式用相對路徑找設定檔，要在專案資料夾裡執行。先用 `cd` 進到專案資料夾，或照第 3 步用 VS Code 打開專案資料夾。
- Streamlit 第一次啟動時問 email：直接按 Enter 跳過就好。

## 動機

每天的新聞很多，跟 AI 和全球經濟有關的只占一部分。這個工具想減少雜訊，把重點集中在一份簡報裡。

## 功能

- 讀取 `sources.txt` 裡的 RSS 網址，抓下每則新聞的標題、摘要、連結、發布日期和來源網站
- 去掉標題和摘要裡的 HTML 標籤和多餘空白，並把 `&#8217;` 這類 HTML 編碼換回原本的字；摘要超過 150 個字元就截短，結尾加「…」
- 用 `keywords.txt` 的關鍵字比對標題（整字比對、不分大小寫），符合幾個關鍵字就得幾分，0 分的不收
- 標題完全相同的新聞只留一則
- 依分數由高到低排序，同分的維持原本順序
- 存成文字版 `brief_執行當天日期.txt`，並在畫面上印出前 10 則
- 另外存成網頁版 `brief_執行當天日期.html`（名次、分數、命中關鍵字、來源、日期、標題連結，標題下面是摘要），並自動用瀏覽器打開

簡報每則一行，格式是：

```
[月/日] 標題 - 來源網站（分數）
```

來源沒有提供日期時，開頭會顯示 `[--/--]`。

## 互動介面

`app.py` 是本機用的互動介面（Streamlit），在瀏覽器裡依來源、關鍵字、最低分數、日期和主題（AI／總經）篩選新聞，看各來源則數和關鍵字命中次數的長條圖，用卡片或表格瀏覽結果。只在自己的電腦上跑，沒有部署到網路上。安裝和啟動方式見「快速開始」。

## 改關鍵字或新聞來源

編輯 `keywords.txt` 或 `sources.txt` 就好，不用改程式。一行一個，`#` 開頭的行是註解，程式會跳過。互動介面的主題分類另外讀 `keywords_ai.txt`，改 AI 關鍵字時兩個檔要一起改。

## 使用的套件

- [feedparser](https://pypi.org/project/feedparser/) 6.0.14：解析 RSS
- [streamlit](https://pypi.org/project/streamlit/) 1.68.0：互動介面（只有 `app.py` 用到）
- 其餘都是 Python 標準函式庫：`time`、`html`、`pathlib`、`webbrowser`

## 檔案結構

```
signal-over-noise/
├── signal_over_noise.py   主程式
├── app.py                 互動介面（Streamlit）
├── keywords.txt           關鍵字，一行一個，可以是詞組
├── keywords_ai.txt        AI 主題的關鍵字，互動介面用來分 AI／總經
├── sources.txt            RSS 網址，一行一個
├── requirements.txt       需要安裝的套件（feedparser 6.0.14、streamlit 1.68.0）
├── .streamlit/config.toml 互動介面的配色和字型
├── LICENSE                MIT 授權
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

這是個人學習專案，不轉載文章全文。簡報裡有新聞標題、來源網站、發布日期，以及各來源 RSS 提供的摘要前 150 個字元；完整內容請點連結到原網站閱讀。

部分來源的使用條款可能限制自動抓取，使用者需要自行查看並遵守各來源的條款。
