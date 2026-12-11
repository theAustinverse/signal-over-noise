# Signal over Noise：每日 AI 與全球經濟新聞簡報

從 17 個 RSS 新聞來源抓新聞，用關鍵字篩選、排序，產出一份一行一則的文字簡報。

這是台北商業大學（NTUB）證照班的 Python 個人專題。

## 快速開始

### 最簡單的方式（不用寫程式）

1. 在 GitHub 頁面按綠色的 Code 按鈕 → Download ZIP，下載後解壓縮。資料夾名稱會是 `signal-over-noise-main`。
2. 安裝 Python，建議 3.13 或 3.14：https://www.python.org/downloads/
   - Windows 安裝畫面最下面，一定要勾選「Add python.exe to PATH」。
   - 裝完先確認：Windows 打開「命令提示字元」輸入 `python --version`，Mac 打開「終端機」輸入 `python3 --version`，看到 `Python 3.13.x` 或 `Python 3.14.x` 就對了。Windows 輸入 `python` 卻跳出 Microsoft Store，代表安裝時沒勾 PATH，要重新安裝並勾選。
3. 打開解壓縮後的資料夾：
   - Windows：雙擊 `run.bat`。
   - Mac：對 `run.command` 按右鍵 → 打開。第一次會被系統擋下，說無法確認開發者，選「打開」允許它執行。
     如果跳出的視窗沒有「打開」可以選，到「系統設定 → 隱私權與安全性」，往下找到 run.command 被擋的訊息，按「強制打開」。
4. 第一次會自動建立虛擬環境、安裝套件，大約要幾分鐘；之後再打開就直接啟動。
5. 瀏覽器會自動打開 http://localhost:8501。介面第一次載入大約要等 20 秒，畫面沒動是正常的。
6. 要關閉時，在跑著的那個黑色視窗按 Ctrl+C（Mac 是 Control+C），再關掉視窗。只關瀏覽器分頁不會停止介面。

### Python 版本的依據

- streamlit 1.68.0 在 PyPI 標示 `Requires-Python: >=3.11`，分類列出 Python 3.11 到 3.15：https://pypi.org/project/streamlit/1.68.0/
- 2026-12-11 在 Python 3.14 安裝時，裝到的 numpy 2.5.5、pandas 3.1.2、pyarrow 26.0.1、pillow 13.0.0，在 PyPI 都有 Python 3.13 和 3.14 的 Windows 與 macOS 安裝檔；其中 numpy 2.5.5 要 Python 3.12 以上：https://pypi.org/project/numpy/2.5.5/ 、https://pypi.org/project/pandas/3.1.2/ 、https://pypi.org/project/pyarrow/26.0.1/ 、https://pypi.org/project/pillow/13.0.0/
- 實際測過的只有 Python 3.14（Windows）。

### 進階：用 VS Code 執行和修改程式

#### 1. 下載程式

兩種方式擇一。git 是選用的，沒裝 git 就用 ZIP。

- 在 GitHub 頁面按綠色的 Code 按鈕 → Download ZIP，下載後解壓縮。
- 用 git 下載：

  ```
  git clone https://github.com/theAustinverse/signal-over-noise.git
  ```

#### 2. 安裝 Python 和 VS Code

1. 安裝 Python，建議 3.13 或 3.14（見上面「最簡單的方式」第 2 步）。
2. 安裝 VS Code：https://code.visualstudio.com/
3. 在 VS Code 左邊的 Extensions 搜尋「Python」，安裝 Microsoft 出的 Python 擴充套件：https://marketplace.visualstudio.com/items?itemName=ms-python.python

#### 3. 用 VS Code 打開專案

1. File → Open Folder，選剛才下載的專案資料夾。VS Code 問「是否信任這個資料夾的作者」時，按信任。
2. 按 Ctrl+`（反引號，在 Esc 下面）打開終端機。終端機會自動停在專案資料夾，之後的指令都在這裡輸入。

#### 4. 建立虛擬環境並安裝套件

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

啟動成功後，終端機每一行開頭會出現 `(.venv)`。之後每次重新打開終端機，都要先執行上面第二行啟動虛擬環境，再執行程式；沒啟動就執行，會出現 `No module named feedparser`。

#### 5. 執行

主程式（抓新聞、存成 txt 和網頁，並自動打開網頁）：

```
python signal_over_noise.py
```

互動介面（瀏覽器打開 http://localhost:8501，通常會自己打開；第一次載入大約要等 20 秒）：

```
streamlit run app.py
```

要停止時，在終端機按 Ctrl+C。只關瀏覽器分頁不會停止互動介面。

### 常見問題

- 雙擊 `run.bat` 說找不到 Python：照「最簡單的方式」第 2 步安裝並勾選 PATH，再雙擊一次。
- 輸入 `python` 跳出 Microsoft Store：安裝 Python 時沒勾「Add python.exe to PATH」，重新安裝並勾選。
- `No module named feedparser`：終端機沒有先啟動 `.venv`，照進階第 4 步的第二行啟動後再執行。
- PowerShell 顯示不允許執行 `Activate.ps1`（訊息裡有 running scripts is disabled）：執行下面這行，再重新啟動虛擬環境。它只改你這個使用者的設定，允許執行本機的腳本。

  ```
  Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
  ```

- 找不到 `keywords.txt`（`FileNotFoundError`）：程式用相對路徑找設定檔，要在專案資料夾裡執行。先用 `cd` 進到專案資料夾，或照進階第 3 步用 VS Code 打開專案資料夾。
- Streamlit 第一次啟動時問 email：直接按 Enter 跳過就好。
- 介面打開後畫面一直沒動：第一次要抓 17 個來源的新聞，大約要等 20 秒。
- 畫面卡住很久：每個來源最多等 20 秒，沒回應就印出警告並跳過；如果整體還是卡住，在終端機按 Ctrl+C 中斷，再重新執行一次。
- 沒有網路、抓不到新聞：打開之前執行時產生的網頁簡報（檔名是 `brief_執行日期.html`，換成資料夾裡實際的檔名）。Windows 在終端機輸入：

  ```
  start brief_2026-12-11.html
  ```

  Mac 輸入：

  ```
  open brief_2026-12-11.html
  ```

  如果從來沒有成功執行過，資料夾裡就不會有這個檔案。

## 動機

每天的新聞很多，跟 AI 和全球經濟有關的只占一部分。這個工具想減少雜訊，把重點集中在一份簡報裡。

## 功能

- 讀取 `sources.txt` 裡的 RSS 網址，抓下每則新聞的標題、摘要、連結、發布日期和來源網站
- 去掉標題和摘要裡的 HTML 標籤和多餘空白，並把 `&#8217;` 這類 HTML 編碼換回原本的字；摘要超過 150 個字元就截短，結尾加「…」
- 用 `keywords.txt` 的關鍵字比對標題（整字比對、不分大小寫），符合幾個關鍵字就得幾分，0 分的不收
- 標題完全相同的新聞只留一則
- 依發布時間排序，最新的在最上面；同一個時間的，分數高的在前，沒有發布時間的排最後（互動介面選「全部」時，AI 新聞整組排在總經前面，各組內也是新到舊）
- 存成文字版 `brief_執行當天日期.txt`，並在畫面上印出前 10 則
- 另外存成網頁版 `brief_執行當天日期.html`（名次、分數、命中關鍵字、來源、日期、標題連結，標題下面是摘要），並自動用瀏覽器打開

簡報每則一行，格式是：

```
[月/日] 標題 - 來源網站（分數）
```

來源沒有提供日期時，開頭會顯示 `[--/--]`。

## 互動介面

`app.py` 是本機用的互動介面（Streamlit），在瀏覽器裡依來源、關鍵字、最低分數、日期和主題（AI／總經）篩選新聞，看各來源則數和關鍵字命中次數的長條圖，用卡片或表格瀏覽結果。只在自己的電腦上跑，沒有部署到網路上。安裝和啟動方式見「快速開始」。

自己設定篩選條件有兩種方式：介面左邊的側欄，是在已經抓到的新聞裡挑，關掉介面後不會記住；要改計分用的關鍵字或抓哪些新聞來源，改 `keywords.txt`、`sources.txt`，見下一節。

## 每六小時自動更新

- **互動介面**：介面開著的時候，每六小時會自己重新抓一次新聞並更新畫面，不用按「重新抓取」。電腦和介面都要開著。
- **網頁簡報檔（Windows）**：`run_brief.bat` 會在專案資料夾執行主程式並加上 `--no-browser`，更新 `brief_日期.txt` 和 `brief_日期.html`，不打開瀏覽器。要每六小時自動執行，在專案資料夾的 PowerShell 依序輸入下面三行，向 Windows 工作排程器登記一個排程（會從現在開始，每六小時跑一次；電腦要開著）：

  ```
  $action = New-ScheduledTaskAction -Execute "$PWD\run_brief.bat" -WorkingDirectory "$PWD"
  $trigger = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Hours 6)
  Register-ScheduledTask -TaskName "Signal over Noise" -Action $action -Trigger $trigger
  ```

  不想要了，輸入 `Unregister-ScheduledTask -TaskName "Signal over Noise"` 就會刪掉這個排程。Mac 版的排程目前沒有提供。
- 手動執行主程式時也可以加上 `--no-browser`：`python signal_over_noise.py --no-browser`。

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
├── run.bat                Windows 一鍵啟動
├── run.command            Mac 一鍵啟動
├── run_brief.bat          Windows 排程用：執行主程式、不打開瀏覽器
├── requirements.txt       需要安裝的套件（feedparser 6.0.14、streamlit 1.68.0）
├── .streamlit/config.toml 互動介面的配色和字型
├── LICENSE                MIT 授權
├── DESIGN.md              設計決定與計畫
├── NOTES.md               每段程式的逐行說明
└── README.md              這份說明
```

執行後產生的 `brief_*.txt` 和 `brief_*.html` 不放進 repo。

## 已知限制

- 單字比對會混進雜訊：標題只要碰到關鍵字就會被收進來，就算內容和 AI 或經濟無關。例如 chip、Gemini、economy 這類字，也可能對到其他主題的新聞（洋芋片、星座、一般生活新聞）。
- 只去除完全相同的標題：不同媒體報導同一件事、標題寫法不一樣時，會被當成不同新聞。
- 日期可能差一天：日期用 UTC 時間計算，和台灣時間比對時可能差一天。

## 免責聲明

這是個人學習專案，不轉載文章全文。簡報裡有新聞標題、來源網站、發布日期，以及各來源 RSS 提供的摘要前 150 個字元；完整內容請點連結到原網站閱讀。

部分來源的使用條款可能限制自動抓取，使用者需要自行查看並遵守各來源的條款。
