# Signal over Noise 逐行筆記

每完成一段程式，就把新加的程式逐行用白話說明寫在這裡，最後附 3 題。題目的答案不寫在這份檔案，你在對話裡回答，我們一起對。

2026-12-11 更新：來源從 8 個換成 17 個、關鍵字從 26 個改成 51 個。下面各段寫的「8 個來源」和當時的則數，是寫那一段時的紀錄，保留不改。

執行方法：在 VS Code 終端機先進到這個資料夾，再執行程式。

```
cd "你放專案的路徑\signal-over-noise"
python signal_over_noise.py
```

用 Download ZIP 下載的話，解壓縮後的資料夾名稱是 `signal-over-noise-main`。

要先 `cd` 進來，是因為程式用 `"keywords.txt"` 這種沒有寫資料夾的檔名去找檔案，Python 會在「你現在所在的資料夾」裡找。站在別的資料夾執行，就會出現 `FileNotFoundError`（找不到檔案）。

---

## 第 1 段：讀設定檔（2026-12-07）

### 這段要解決的問題

關鍵字和新聞來源以後會常常改。把它們寫在兩個文字檔裡，改設定的時候就不用動程式。程式要做的事只有一件：把文字檔讀進來，變成 Python 能用的資料。

### 檔名為什麼不叫 `signal.py`

Python 本身有一個內建模組就叫 `signal`。程式要 `import` 東西時，會先在自己所在的資料夾找，所以檔案如果取名 `signal.py`，可能蓋掉內建的那一個，出現很難懂的錯誤。換成 `signal_over_noise.py` 就不會撞名。

### 逐行說明

```python
# Signal over Noise：每日 AI 與全球經濟新聞簡報
```
`#` 後面是註解，寫給人看的，Python 執行時整行跳過。

```python
def read_lines(filename):
```
- `def` 是「定義一個函式」。函式就像一份食譜：先寫好做法，取個名字，之後要用時叫名字就好，不用每次重寫。
- `read_lines` 是我們取的名字。
- 括號裡的 `filename` 是參數，也就是食譜的材料欄。呼叫時放進什麼檔名，`filename` 就代表那個檔名。
- 最後的冒號 `:` 表示「下面縮排的那幾行，都屬於這個函式」。Python 靠**縮排**（行首的空格）判斷哪些程式屬於哪一塊，所以縮排不能亂改。

```python
    lines = []
```
- 建一個空的清單（list），取名 `lines`，用來裝讀到的每一行。
- `[]` 是空清單，像一個還沒放東西的盒子。
- `=` 的意思是「把右邊的東西貼上左邊的名字」，不是數學的等於。

```python
    with open(filename, encoding="utf-8") as f:
```
- `open(...)` 打開檔案，`f` 是我們拿到的那個「打開的檔案」。
- `encoding="utf-8"` 告訴 Python 檔案裡的文字是用 UTF-8 編碼存的。電腦存的其實是一串數字，編碼是「數字對應到哪個字」的對照表。Windows 不指定的話，可能用別的對照表，中文就會變亂碼或直接報錯。
- `with ... as f:` 的意思是：下面縮排的區塊做完，自動把檔案關掉。檔案一直開著不關，會占用系統資源，有時其他程式也不能改它。

```python
        for line in f:
```
- `for` 迴圈：對 `f` 裡面的每一行，各做一次下面縮排的事。
- 每做一次，`line` 就換成下一行的文字。

```python
            line = line.strip()
```
- `.strip()` 去掉這一行頭尾的空白和換行字元。
- 為什麼要去：檔案裡每一行最後都有一個看不見的換行字元 `\n`。不去掉的話，`"AI\n"` 和 `"AI"` 對電腦來說是兩個不同的字串。
- 去完之後，用 `=` 把新的結果貼回 `line` 這個名字上。

```python
            if line == "" or line.startswith("#"):
                continue
```
- `if` 條件成立，才做下面縮排的事。
- `line == ""`：這一行是空的。`==` 是「比較是否相等」，跟上面「貼名字」的 `=` 不一樣。
- `line.startswith("#")`：這一行是不是 `#` 開頭，也就是設定檔裡的註解。
- `or`：兩個條件只要有一個成立，整個就成立。
- `continue`：這一行不要了，直接跳去處理下一行，下面的 `append` 不會執行。

```python
            lines.append(line)
```
`.append(...)` 把這一行加到清單 `lines` 的最後面。能走到這裡，代表它不是空行、也不是註解。

```python
    return lines
```
- `return` 把結果交回給呼叫這個函式的地方，函式也在這裡結束。
- 注意縮排：它和 `with` 對齊，代表要等整個檔案讀完、`with` 區塊結束之後才執行。

```python
keywords = read_lines("keywords.txt")
feeds = read_lines("sources.txt")
```
- 這兩行沒有縮排，不屬於函式，程式從這裡開始真正執行。上面的 `def` 只是把食譜寫好，還沒開始煮。
- 呼叫 `read_lines`，第一次材料放 `"keywords.txt"`，第二次放 `"sources.txt"`。
- 函式 `return` 回來的清單，分別貼上 `keywords` 和 `feeds` 兩個名字。

```python
print("關鍵字", len(keywords), "個：", keywords)
print("新聞來源", len(feeds), "個")
```
- `print` 把東西顯示在畫面上；用逗號隔開的東西會依序印出，中間自動加一個空格。
- `len(...)` 算清單裡有幾個東西。
- 這兩行是檢查用的：先確認讀到的東西對了，再往下寫。

### 執行結果（2026-12-07 實際跑過）

```
關鍵字 8 個： ['AI', 'artificial intelligence', 'OpenAI', 'Nvidia', 'inflation', 'interest rate', 'tariff', 'central bank']
新聞來源 7 個
```

`keywords.txt` 裡的 8 個關鍵字是暫放的範例，還沒經過你確認。週二開始計分之前，要改成你自己的。

### 第 1 段的 3 題

1. 把 `line = line.strip()` 這一行刪掉，`keywords` 印出來會變成什麼樣子？為什麼？
2. `if` 裡面為什麼用 `==`，不用 `=`？兩個各在做什麼？
3. 如果 `return lines` 往右多縮排一層，變成跟 `lines.append(line)` 對齊，函式會回傳什麼？為什麼？

---

## 第 2 段：抓 RSS（2026-12-07）

### 這段要解決的問題

`sources.txt` 裡只有網址。這一段要拿著每個網址，到網路上把新聞抓回來，每則只留三樣東西：標題、連結、日期，最後把 8 個來源的新聞合成一個清單。

### 第 1 段有一處搬家

第 1 段最下面那幾行 `keywords = ...` 和 `print`，搬進了新的 `main()` 函式。程式的寫法變成：上面全部是函式（食譜），最下面才真正開始執行。內容沒有改。

### 逐行說明

```python
import time

import feedparser
```
- `import` 是把別人寫好的工具箱拿進來用。
- `time` 是 Python 內建的，裝好 Python 就有，這裡用它把日期排成「月/日」。
- `feedparser` 是另外安裝的套件，專門讀 RSS。RSS 的內容是一種有固定格式的文字（XML），自己一個字一個字拆很麻煩，feedparser 幫我們拆好。
- 內建的和另外裝的分開寫，中間空一行，讀的人一看就知道哪個需要另外安裝。

```python
def fetch_feed(url):
    feed = feedparser.parse(url)
```
- 定義函式 `fetch_feed`，材料是一個網址 `url`。
- `feedparser.parse(url)`：連上這個網址，把 RSS 抓下來，拆成 Python 好用的樣子，貼上名字 `feed`。
- 點 `.` 的意思是「某某裡面的」：`feedparser.parse` 就是「feedparser 工具箱裡面的 parse 工具」。

```python
    if len(feed.entries) == 0:
        print("警告：這個來源一則新聞都沒抓到：", url)
```
- `feed.entries` 是這個來源的新聞清單，一則新聞就是清單裡的一筆。
- 一則都沒有，就印警告，讓你知道是哪個來源出問題。
- 為什麼不會當掉：網址打錯或沒網路時，feedparser 不會讓程式停掉，而是回傳一個空的 `entries`。我實際測過：網址不存在時回傳 0 則（狀態碼 404）；主機不存在時也是 0 則。
- 為什麼只看「是不是 0 則」：feedparser 另外有個 `bozo` 標記，代表格式有點小問題。Fed 的來源就會被標記（它宣告的編碼和實際不同），但 20 則都正常讀到。只看 `bozo` 會誤報，所以改看「有沒有抓到東西」。

```python
    news_list = []
    for entry in feed.entries:
```
- 準備一個空清單，用來裝整理好的新聞。
- 對每一則新聞做一次下面的事；每做一次，`entry` 就換成下一則。

```python
        published = entry.get("published_parsed")
```
- `entry` 是一則新聞，它像一個 dict：用名字（鍵）查值。
- `published_parsed` 是 feedparser 幫我們拆好的發布時間，裡面是年、月、日、時、分、秒等 9 個數字。
- 為什麼用 `.get(...)`，不用 `entry["published_parsed"]`：用中括號查一個不存在的名字，程式會出錯停掉（`KeyError`）；`.get` 查不到時回傳 `None`，程式繼續跑。不是每個來源都保證有日期，這樣比較安全。
- `None` 是 Python 表示「什麼都沒有」的特別值。

```python
        if published is None:
            date = "--/--"
        else:
            date = time.strftime("%m/%d", published)
```
- `is None`：檢查是不是「什麼都沒有」。
- 沒有日期，`date` 就放 `"--/--"`，簡報上會顯示 `[--/--]`。這樣寬度和 `[12/07]` 一樣，一看就知道是「這則沒有日期」，不會以為程式漏印。（2026-12-07 依 Austin 的修改，原本放空字串 `""`，會顯示成 `[]`。）
- `else`：上面的條件不成立時，改做這一塊。
- `time.strftime("%m/%d", published)`：把 9 個數字排成你指定的格式。`%m` 是兩位數的月、`%d` 是兩位數的日，中間的 `/` 照原樣放，結果像 `"12/07"`。
- 注意：這個時間是世界標準時間（UTC），台灣快 8 小時，所以 UTC 下午 4 點以後發的新聞，日期會比台灣早一天（DESIGN.md 第九節有記）。

```python
        news = {
            "title": entry.get("title", ""),
            "link": entry.get("link", ""),
            "date": date,
        }
```
- 用大括號 `{}` 建一個 dict，三組「名字: 值」，用逗號隔開。可以拆成好幾行寫，比較好讀。
- `entry.get("title", "")`：`.get` 的第二個材料是「查不到時用什麼代替」。標題查不到就用空字串，不用 `None`，之後拿來比對文字比較不會出錯。
- 最後一組後面也加逗號，Python 允許，之後要再加一組時比較不會漏。

```python
        news_list.append(news)
    return news_list
```
- 把這則整理好的新聞加到清單最後面。
- 所有新聞都處理完（`for` 結束）才 `return`，注意縮排和 `for` 對齊。

```python
def fetch_all(feeds):
    all_news = []
    for url in feeds:
        news_list = fetch_feed(url)
        all_news.extend(news_list)
    return all_news
```
- 對 `feeds` 裡的每一個網址，呼叫一次 `fetch_feed`，拿回那個來源的新聞清單。
- `.extend(...)`：把另一個清單裡的東西**一個一個**倒進來。
- 和 `.append(...)` 的差別：`append` 是把整個清單當成**一個東西**放進來，會變成「清單裡面裝清單」。這裡要的是一則一則新聞排在一起，所以用 `extend`。

```python
def main():
    keywords = read_lines("keywords.txt")
    feeds = read_lines("sources.txt")
    print("關鍵字", len(keywords), "個，新聞來源", len(feeds), "個")
```
- `main` 是主流程，照順序叫其他函式做事。看這個函式，就看得懂整支程式在做什麼。
- `keywords` 今天還沒用到，週二計分才會用；先印個數，確認有讀到。

```python
    all_news = fetch_all(feeds)
    print("一共抓到", len(all_news), "則新聞")
    for news in all_news:
        print("[" + news["date"] + "]", news["title"])
```
- 抓回所有新聞，印出總數，再一則一則印出「[日期] 標題」。
- `"[" + news["date"] + "]"`：`+` 用在文字上是「接起來」，`"[" + "12/07" + "]"` 變成 `"[12/07]"`。
- 這裡用中括號 `news["date"]` 沒問題，因為這個 dict 是我們自己做的，一定有 `"date"`。

```python
main()
```
- 上面全部都只是寫好食譜，這一行才真正開始煮：呼叫 `main`。
- 沒有縮排，所以不屬於任何函式。

### 執行結果（2026-12-07 實際跑過）

```
關鍵字 12 個，新聞來源 8 個
一共抓到 201 則新聞
[12/04] Federal Reserve Board announces approval of application by First Bancorp
[12/01] Federal Reserve Board finalizes rule that will allow U.S. banks and credit unions to use intermediaries to transfer funds through the FedNow® Service, the Federal Reserve’s instant payments infrastructure
...
[12/06] Flash floods tear through villages in Indonesia’s Aceh
```

8 個來源都有抓到，沒有出現警告。新聞每天會變，你跑出來的標題和數量會不一樣。

### 第 2 段的 3 題

1. 把 `all_news.extend(news_list)` 改成 `all_news.append(news_list)`，`len(all_news)` 會變成多少？為什麼？
2. 某則新聞沒有發布時間，`entry.get("published_parsed")` 會回傳什麼？如果改寫成 `entry["published_parsed"]`，會發生什麼事？
3. 把最後一行 `main()` 刪掉再執行，畫面上會看到什麼？為什麼？

### 2026-12-10 補充：日期搬進 `get_date`

為了讓每個函式維持 15 行以內，`fetch_feed` 裡處理日期的那 5 行搬出來，變成一個小函式 `get_date`。判斷的邏輯跟上面逐行說明的一樣，只是寫法改成直接 `return`：

```python
def get_date(entry):
    published = entry.get("published_parsed")
    if published is None:
        return "--/--"
    return time.strftime("%m/%d", published)
```
- 沒有日期：直接回傳 `"--/--"`，函式在這裡結束，下面那行不會執行。所以不需要 `else`。
- 有日期：才會走到最後一行，回傳排好的「月/日」。
- `fetch_feed` 的 dict 裡改成 `"date": get_date(entry)`：把這則新聞交給 `get_date`，拿回來的日期直接放進 dict。

`main` 開頭原本印「關鍵字 23 個，新聞來源 8 個」的那一行拿掉了，同樣是為了 15 行的限制。

### 2026-12-10 補充：抓不到的來源直接跳過

```python
    if len(feed.entries) == 0:
        print("警告：這個來源抓不到新聞，跳過：", url)
        return []
```
- 多了 `return []`：一則都沒抓到，就回傳空清單，函式在這裡結束，下面的程式都不跑。
- 為什麼要加：2026-12-10 在 `feeds.txt` 暫時加了 3 個錯的網址實測。主機不存在（`https://www.example.invalid/rss.xml`）和網址不存在（BBC 一個不存在的 feed）都只印警告，程式照常跑完；但格式不對的 `not-a-url` 會讓程式中斷，錯誤是 `IndexError: list index out of range`。原因是 `"not-a-url".split("/")` 只切出 1 段，取第 3 段 `[2]` 就取不到。加了 `return []` 之後，抓不到新聞就不會走到取網站名稱那一行，3 個錯的網址都只印一行提示，其他 8 個來源照常抓到 196 則。
- `fetch_all` 拿到空清單，`extend` 進來什麼都沒加，所以不用改。

### 2026-12-10 補充：每則新聞多記一個「來源」

簡報每一行最後要寫來源，所以 `fetch_feed` 的 dict 多一組 `"source"`。

```python
            "source": url.split("/")[2].replace("www.", ""),
```
- `url.split("/")`：用 `/` 把網址切成好幾段，放進清單。`"https://www.cnbc.com/id/123"` 會切成 `["https:", "", "www.cnbc.com", "id", "123"]`。
- `[2]`：取清單的第 3 個（Python 從 0 開始數），也就是網站名稱 `"www.cnbc.com"`。
- `.replace("www.", "")`：把 `"www."` 換成空字串，也就是刪掉，剩下 `"cnbc.com"`。
- 每則新聞都會算一次。同一個來源的結果都一樣，重複算有點浪費，但 8 個來源、約 200 則，速度感覺不出差別；直接寫在 dict 裡，`fetch_feed` 才能維持 15 行以內。
- 為什麼不用 RSS 自己寫的名稱（`feed.feed.get("title")`）：2026-12-10 實際印出來，CNBC 寫的是 `US Top News and Analysis`，Al Jazeera 是一整句長標題，兩個 BBC 來源都叫 `BBC News`，放進簡報看不出是哪家。用網址比較短也比較一致。

---

## 第 3 段：清理與計分（2026-12-10）

### 這段要解決的問題

RSS 的標題有時會夾 HTML 標籤（例如 `<b>`）或多餘的空白，要先清乾淨，簡報才好看。接著要判斷一則新聞跟主題有沒有關係：數標題裡出現幾個關鍵字，數到的個數就是分數。

比對有兩個規則：不分大小寫，而且要「整個字」對到。`"Officials said rates will rise"` 裡面有 `ai` 兩個字母（在 `said` 裡），但沒有 AI 這個字，不能算。

### 逐行說明

```python
def clean_text(text):
    result = ""
    inside_tag = False
```
- `result` 是一個空字串，等一下把要留的字一個一個接上去。
- `inside_tag` 記錄「現在是不是在標籤裡面」。`False` 是「否」，`True` 是「是」，這種只有兩種值的叫布林值（boolean）。一開始還沒遇到 `<`，所以是 `False`。

```python
    for char in text:
```
字串也可以用 `for` 跑，每次拿出一個字元，貼上名字 `char`。

```python
        if char == "<":
            inside_tag = True
        elif char == ">":
            inside_tag = False
        elif not inside_tag:
            result = result + char
```
- 遇到 `<`：標籤開始，之後的字都不要。
- `elif` 是「不然的話，如果……」。前面的條件不成立，才檢查這一個。
- 遇到 `>`：標籤結束，下一個字開始又要留。
- `not inside_tag`：`not` 把真假反過來，意思是「不在標籤裡」。這時候才把字接到 `result` 後面。
- 三個條件都不成立，就是「在標籤裡的普通字」，什麼都不做，直接丟掉。
- 例子：`"<b>Big</b> news"` 跑完，`result` 是 `"Big news"`。

```python
    return " ".join(result.split())
```
- `result.split()`：括號裡不放東西，會用「所有空白」切開，而且連續的空白當成一個，頭尾的空白也不要。`"Big   news "` 變成 `["Big", "news"]`。
- `" ".join(清單)`：用一個空格把清單裡的字接回來，變成 `"Big news"`。
- 兩個合在一起，效果就是「多餘的空白全部變成一個空格」。

2026-12-11 改成：

```python
    return " ".join(html.unescape(result).split())
```
- 起因：The Verge 有一則標題在 RSS 裡寫成 `HomeView&#8217;s`，簡報直接印出 `&#8217;`，網頁版再經過 `html.escape` 又變成 `&amp;#8217;`。
- `html.unescape(result)`：把 `&#8217;`、`&amp;` 這類 HTML 編碼換回原本的字（`’`、`&`）。它和網頁版 `make_row` 裡的 `html.escape` 方向相反：escape 把符號換成編碼，unescape 把編碼換回符號。
- 放的位置：去掉標籤之後、整理空白之前。先去標籤，標題裡真的寫著 `x &lt; y` 時，換回來的 `<` 不會被當成標籤刪掉；整理空白放最後，`&nbsp;` 換回來的空白也會一起被整理。
- 代價：來源如果連標籤都編碼成 `&lt;b&gt;`，換回來後會留下 `<b>` 這幾個字。網頁版輸出時還會 escape 一次，不會變成真的粗體。
- 寫在原本的 `return` 這一行，不另加一行，程式維持 230 行，其他函式的行號都不變（Austin 2026-12-11 選的）。

```python
def simplify(text):
    result = ""
    for char in text.lower():
```
- 這是我另外加的小幫手，你的清單裡沒有它。`count_keywords` 要把標題和關鍵字都整理成同一種樣子才能比，同樣的整理要做兩次，所以抽出來寫成一個函式。
- `text.lower()`：全部轉小寫，`"AI"` 和 `"ai"` 就一樣了。這就是「不分大小寫」。

```python
        if char.isalnum():
            result = result + char
        else:
            result = result + " "
```
- `.isalnum()`：這個字元是不是字母或數字（alphabet + number）。
- 是就留下；不是（標點、引號、連字號）就換成空格。
- 為什麼要換：`"OpenAI's"` 變成 `"openai s"`，`"AI:"` 變成 `"ai "`，`"Nvidia-backed"` 變成 `"nvidia backed"`。不換的話，這些都對不到關鍵字。

```python
    return " " + " ".join(result.split()) + " "
```
- 中間那段和 `clean_text` 一樣，把連續空白併成一個。
- 前後各加一個空格。這是整字比對的關鍵，下面說明。

```python
def count_keywords(text, keywords):
    simple_text = simplify(text)
    count = 0
```
- 先把標題整理好，存成 `simple_text`。
- `count` 從 0 開始數。

```python
    for keyword in keywords:
        if simplify(keyword) in simple_text:
            count = count + 1
    return count
```
- 每個關鍵字也整理一次：`"AI"` 變成 `" ai "`，前後有空格。
- `A in B`：檢查字串 A 有沒有出現在字串 B 裡面。
- 為什麼前後的空格能做到整字比對：`"Officials said rates will rise"` 整理後是 `" officials said rates will rise "`。要找的是 `" ai "`（前後有空格），`said` 裡的 `ai` 前面是 `s`、後面是 `d`，不是空格，所以對不到。
- 標題頭尾也加了空格，所以就算 AI 是第一個字或最後一個字，前後一樣有空格，照樣對得到。
- `count = count + 1`：對到一個，分數加 1。
- 同一個關鍵字在標題出現兩次，也只算 1 分，因為每個關鍵字只檢查一次「有沒有」。

### 第 3 段的 3 題

1. `clean_text("<i>AI</i>  boom")` 會回傳什麼？請一步一步說出 `inside_tag` 什麼時候變 `True`、什麼時候變 `False`。
2. 如果 `simplify` 最後不在前後加空格，只回傳 `" ".join(result.split())`，標題 `"AI chips sell out"` 還對得到 `AI` 嗎？`"Officials said rates will rise"` 會不會被誤判？為什麼？
3. 標題是 `"Interest rates rise again"`，關鍵字清單裡同時有 `interest rate` 和 `interest rates`，`count_keywords` 會回傳幾分？為什麼不是 2 分？

### 2026-12-10 晚上補充：`count_keywords` 已刪除

網頁版要顯示命中哪些關鍵字，所以改寫成 `find_keywords`，回傳命中的關鍵字清單。第二輪審查時 `count_keywords` 刪掉了，分數改成清單的長度。上面的逐行說明和第 3 題是改寫前的版本，比對規則（`simplify`、前後加空格、整字比對）沒變。新寫法見第 7 段。

---

## 第 4 段：篩選、去重複、排序（2026-12-10）

### 這段要解決的問題

有了分數之後：0 分的新聞跟主題無關，刪掉；同一則新聞可能同時出現在兩個來源，標題一模一樣的只留一則；最後分數高的排前面，最相關的先看到。

### 逐行說明

```python
def keep_relevant(articles, keywords):
    relevant = []
    for article in articles:
        article["score"] = count_keywords(article["title"], keywords)
```
- `relevant` 是空清單，裝要留下的新聞。
- `article["score"] = ...`：在這則新聞的 dict 裡新增一組 `"score"`，值是 `count_keywords` 算出來的分數。dict 用中括號放一個新的名字，就是新增；名字已經有了，就是改值。

```python
        if article["score"] > 0:
            relevant.append(article)
    return relevant
```
- `>` 是「大於」。分數大於 0 才放進 `relevant`。
- 0 分的不放，等於被篩掉。原本的清單沒有被刪改，我們是另外做一個新清單。

```python
def remove_duplicates(articles):
    seen_titles = []
    unique = []
```
- `seen_titles` 記錄看過哪些標題。
- `unique` 裝不重複的新聞。

```python
    for article in articles:
        if article["title"] not in seen_titles:
            seen_titles.append(article["title"])
            unique.append(article)
    return unique
```
- `not in`：「不在裡面」。這個標題還沒看過，才做下面兩件事。
- 先把標題記進 `seen_titles`，下次再遇到同樣的標題，`not in` 就不成立，那則會被跳過。
- 再把這則新聞放進 `unique`。
- 「完全相同」的意思：大小寫、標點都要一樣。`"AI boom"` 和 `"Ai boom"` 會被當成兩則。
- 因為從前面往後看，留下的永遠是第一次出現的那一則。

```python
def get_score(article):
    return article["score"]
```
- 另一個我加的小幫手。給它一則新聞，它回傳這則的分數。
- 下面排序時要告訴 Python「拿什麼來比大小」，就是靠它。

```python
def sort_by_score(articles):
    return sorted(articles, key=get_score, reverse=True)
```
- `sorted(清單)`：回傳一個排好順序的新清單。
- `key=get_score`：排序時，每則新聞先丟進 `get_score`，用拿到的分數來比。注意 `get_score` 後面沒有括號：這裡是把函式本身交給 `sorted`，讓它自己去叫；加了括號會變成「現在馬上叫」，就錯了。
- `reverse=True`：預設是小到大，`reverse=True` 反過來，大到小。
- 同分的新聞，`sorted` 會維持原本的先後順序，所以同分時，`sources.txt` 寫在前面的來源會排前面。

### 第 4 段的 3 題

1. `keep_relevant` 裡，如果把 `if article["score"] > 0:` 改成 `if article["score"] >= 0:`，結果會變成什麼？
2. 兩則新聞的標題分別是 `"Nvidia shares jump"` 和 `"Nvidia shares jump."`（多一個句點），`remove_duplicates` 會留下幾則？為什麼？
3. 把 `key=get_score` 寫成 `key=get_score()`，會發生什麼事？為什麼？

### 2026-12-10 晚上補充：計分那一行改寫

`keep_relevant` 裡的 `article["score"] = count_keywords(...)` 改成兩行：先 `article["keywords"] = find_keywords(...)` 記下命中的關鍵字，再 `article["score"] = len(article["keywords"])`。dict 新增一組資料的寫法和上面說明的一樣。見第 7 段。

---

## 第 5 段：產生與儲存簡報（2026-12-10）

### 這段要解決的問題

把排好的新聞排成一行一則的文字，存成檔案，檔名帶今天的日期，每天跑一次就會留下一份。

### 逐行說明

```python
def make_brief(articles):
    if len(articles) == 0:
        return "今天沒有符合關鍵字的新聞"
```
- 一則都沒有時，直接回傳一句說明，函式在這裡結束。
- 不加的話，會存出一個空白檔案，打開來不知道是程式壞了還是真的沒新聞。

```python
    lines = []
    for article in articles:
        line = "[" + article["date"] + "] " + article["title"]
        line = line + " - " + article["source"] + "（" + str(article["score"]) + "）"
        lines.append(line)
```
- 每則新聞做出一行文字，放進 `lines`。
- 第一行接出 `"[12/09] 標題"`。
- 第二行在後面再接 `" - 來源（分數）"`。拆成兩行寫，只是因為一行太長不好讀。
- `str(...)`：把數字變成文字。`+` 只能把文字接文字，`"（" + 2` 會出錯（`TypeError`），所以要先把 `2` 變成 `"2"`。

```python
    return "\n".join(lines)
```
- `"\n"` 是換行字元。用它把每一行接起來，變成一整段文字，每則各佔一行。

```python
def save_brief(text):
    filename = "brief_" + time.strftime("%Y-%m-%d") + ".txt"
```
- `time.strftime` 只給格式、不給時間，就用「現在」。`%Y` 是四位數的年。
- 結果像 `"brief_2026-12-10.txt"`。這是你電腦的時間，也就是台灣日期。

```python
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return filename
```
- `"w"` 是寫入（write）。檔案不存在就新建；已經存在，舊內容會被蓋掉。所以同一天跑兩次，只會留最後一次。
- `encoding="utf-8"`：標題裡有 `’`、`®` 這類字元，Windows 預設的編碼可能存不了，會出錯停掉。
- `f.write(...)`：把文字寫進檔案，最後補一個換行。
- 回傳檔名，`main` 才能印出「存成哪個檔」。

### 第 5 段的 3 題

1. `str(article["score"])` 如果拿掉 `str`，直接寫 `article["score"]`，程式會怎樣？為什麼？
2. 同一天執行程式兩次，資料夾裡會有幾個 brief 檔？內容是哪一次的？
3. `"\n".join(lines)` 改成 `" ".join(lines)`，簡報檔打開會長什麼樣子？

---

## 第 6 段：主流程（2026-12-10）

### 這段要解決的問題

把前面所有函式照順序串起來：讀設定、抓取、清理、評分篩選、去重複、排序、產生並存檔，最後在終端機印出前 10 則。每做完一步就印數量，跑的時候看得到每一步剩幾則。

### 逐行說明

```python
    articles = fetch_all(feeds)
    print("一共抓到", len(articles), "則新聞")
```
抓回所有新聞。名字從 `all_news` 改叫 `articles`，跟後面的函式一致。

```python
    for article in articles:
        article["title"] = clean_text(article["title"])
```
每則新聞的標題換成清理過的版本。這是「清理」這一步，要在計分之前做，計分和去重複才會用到乾淨的標題。

```python
    articles = keep_relevant(articles, keywords)
    print("篩選後剩", len(articles), "則")
    articles = remove_duplicates(articles)
    print("去重複後剩", len(articles), "則")
    articles = sort_by_score(articles)
```
- 每一步都用同一個名字 `articles` 接住結果。右邊先算完，再把新清單貼回 `articles`，舊的就不用了。
- 順序有講究：先篩選再去重複，去重複要比的新聞比較少。

```python
    filename = save_brief(make_brief(articles))
    print("簡報已存成 " + filename + "，前 10 則：")
    print(make_brief(articles[:10]))
```
- `save_brief(make_brief(articles))`：函式裡面再放一個函式，Python 從最裡面開始算。先用 `make_brief` 把全部新聞排成一段文字，再把這段文字交給 `save_brief` 存檔，最後拿回檔名。效果和分兩行寫 `brief = make_brief(articles)`、`filename = save_brief(brief)` 一樣，少一行，`main` 才能維持 15 行以內。
- 這裡用 `+` 接文字，不用逗號：逗號會在中間自動加空格，`brief_2026-12-10.txt` 和「，」中間會多一個空格。
- `articles[:10]`：清單切片，取前 10 個。不到 10 個就全部取，不會出錯。
- 再呼叫一次 `make_brief`，只把前 10 則排成文字印出來。同一個函式重複用，不用另外寫。

### 執行結果（2026-12-10 實際跑過）

關鍵字的數量當天改了兩次，結果跟著變：

| keywords.txt | 抓到 | 篩選後 | 去重複後 |
|---|---|---|---|
| 23 個（12/07 確認的版本） | 196 | 69 | 64 |
| 27 個（加 Fed、FOMC、ChatGPT、Anthropic） | 196 | 76 | 71 |
| 26 個（再刪掉 Federal Reserve，目前版本） | 196 | 65 | 60 |

目前版本（26 個關鍵字）的畫面：

```
一共抓到 196 則新聞
篩選後剩 65 則
去重複後剩 60 則
簡報已存成 brief_2026-12-10.txt，前 10 則：
[11/30] Anthropic delays next AI model to work on safety and security, as stock markets head for worst month since March– as it happened - theguardian.com（3）
[12/09] Federal Reserve Board and Federal Open Market Committee release economic projections from the December 8-9 FOMC meeting - federalreserve.gov（2）
...
```

8 個來源都有抓到，沒有出現警告。新聞每天會變，你跑出來的數量和標題會不一樣。

### 2026-12-10 補充：第一輪人工審核

Austin 逐則看過這份 60 則的 brief（存檔在 `brief_2026-12-10_reviewed.txt`），把報導同一件事的新聞併在一起，共 40 個事件，保留 37 個、刪掉 3 個。刪掉的 3 則都只是標題碰到 trade、tariff、markets 這些字，內容和 AI 或總體經濟無關。這一輪程式不改，細節見 DESIGN.md 第十三節。

### 第 6 段的 3 題

1. 如果把清理標題的那個 `for` 迴圈移到 `remove_duplicates` 之後，哪幾步的結果可能會不一樣？為什麼？
2. `articles[:10]` 在只剩 4 則新聞的時候會回傳什麼？程式會出錯嗎？
3. `print("簡報已存成", filename)` 和 `print("簡報已存成 " + filename)` 印出來有什麼差別？

### 2026-12-10 補充：最後一行改寫

程式最後一行原本是：

```python
main()
```

改成：

```python
if __name__ == "__main__":
    main()
```

起因：跑測試時，測試程式載入 `signal_over_noise.py`，最後一行的 `main()` 跟著執行，重新抓新聞並覆蓋了 `brief_2026-12-10.txt`。改完後程式變 151 行。

補一題：

4. 為什麼要寫 `if __name__ == "__main__"`？


### 2026-12-10 晚上補充：`main` 改寫

加網頁版時，清理標題的迴圈搬進 `clean_titles`，存檔和印前 10 則搬進 `save_all`，`main` 多記三個則數。新的 `main` 見第 7 段，上面的逐行說明是改寫前的版本。

---

## 第 7 段：網頁版簡報（2026-12-10 晚上）

### 這段要解決的問題

文字版簡報只能在記事本裡看，標題也點不到原文。這一段另外做一份網頁版 `brief_日期.html`：上面是標題、日期和三個則數，下面是排名表格，標題可以點，點了開新分頁到原文。存好之後自動用瀏覽器打開。

程式從 151 行變成 222 行；同晚第二輪審查修改後是 230 行。新函式分成四組：

| 新函式 | 做什麼 |
|---|---|
| `find_keywords` | 找出標題命中哪些關鍵字 |
| `make_row`、`make_table`、`make_html` | 由小到大組出網頁：一列、一個表格、一整頁 |
| `save_html`、`open_in_browser` | 存檔、打開瀏覽器 |
| `clean_titles`、`save_all` | 從 `main` 拆出來的兩小段，讓 `main` 維持 15 行以內 |

有兩行的作用就是第 7 段的兩題自問，所以下面只說明那兩行的寫法，作用留給你在對話裡回答。

### 逐行說明

```python
import html
import pathlib
import time
import webbrowser
```
- 多載入 3 個 Python 內建的模組，不用另外安裝。
- `html` 處理網頁文字，`pathlib` 處理檔案路徑，`webbrowser` 控制瀏覽器。
- 照字母順序排，和原本的 `time` 放在一起；`feedparser` 是另外裝的套件，仍然空一行放在下面。

```python
def find_keywords(text, keywords):
    simple_text = simplify(text)
    found = []
    for keyword in keywords:
        if simplify(keyword) in simple_text:
            found.append(keyword)
    return found
```
- 和原本的 `count_keywords` 幾乎一樣，只差一點：原本是對到一個就 `count = count + 1`，現在是把對到的關鍵字放進清單 `found`。
- 為什麼要改：網頁上要顯示「命中關鍵字」，只有數字不夠，要知道是哪幾個字。
- 放進清單的是 `keyword`（`keywords.txt` 裡原本的寫法，例如 `Fed`），不是 `simplify` 過的 ` fed `，畫面上才好看。
- 清單的順序跟著 `keywords.txt`。例如 `Fed raises interest rates` 會得到 `['interest rates', 'Fed']`，因為 `keywords.txt` 裡 `interest rates` 寫在 `Fed` 前面。

```python
        article["keywords"] = find_keywords(article["title"], keywords)
        article["score"] = len(article["keywords"])
```
- `keep_relevant` 裡計分的地方改成這兩行。
- 第一行：每則新聞的 dict 多一個 `"keywords"`，裝命中的關鍵字清單，給網頁版用。
- 第二行：「符合幾個關鍵字」就是「命中清單有多長」，`len(...)` 算清單裡有幾個東西，就是分數。
- 原本的 `count_keywords` 刪掉了（第二輪審查）：有了 `find_keywords` 之後，它只是在算同一張清單的長度，比對做了兩次。現在每個標題只比對一次，比對的規則也只寫在 `find_keywords` 一個地方。

```python
STYLE = """<style>
body { font-family: sans-serif; line-height: 1.6; max-width: 960px; }
table { border-collapse: collapse; }
th, td { text-align: left; padding: 6px 10px; border-bottom: 1px solid #ddd; }
th { background: #f2f2f2; white-space: nowrap; }
</style>
"""
```
- 寫在所有函式外面的變數，每個函式都讀得到。
- 名字全部大寫，是 Python 的習慣寫法，意思是「這個值設定好就不改」。
- 三個雙引號 `"""` 開頭、三個雙引號結尾，中間的字串可以跨好幾行，換行也算在字串裡。一般的 `"..."` 只能寫在一行。
- `<style>` 裡面是 CSS，每一行是「要套用的對象 { 設定 }」：
  - `body`：整頁。`font-family: sans-serif` 用無襯線字型，就是筆畫粗細一樣、沒有裝飾小腳的字；`line-height: 1.6` 行距是字高的 1.6 倍；`max-width: 960px` 內容最寬 960 像素，螢幕再寬也不會拉成一長條。
  - `table`：`border-collapse: collapse` 把相鄰格子的框線合併成一條，不會變成兩條線。
  - `th, td`：表頭格和一般格都套用。`text-align: left` 文字靠左；`padding: 6px 10px` 文字和格子邊緣上下留 6 像素、左右留 10 像素；`border-bottom: 1px solid #ddd` 每格底下畫一條 1 像素的淺灰實線，整列看起來就有一條底線。
  - `th`：只有表頭。`background: #f2f2f2` 淺灰底色；`white-space: nowrap` 表頭文字不換行，「名次」「分數」這種窄欄才不會被擠成上下兩行。
  - `#ddd`、`#f2f2f2` 是顏色代碼，數字越接近 `f` 越亮，`#fff` 是白色。
- 這幾行是第二輪審查加的，為了投影時表格看得清楚。

```python
def make_row(rank, article):
    words = html.escape(", ".join(article["keywords"]))
    link = html.escape(article["link"])
    title = html.escape(article["title"])
```
- `", ".join(清單)`：用「逗號加空格」把清單接成一段文字。`['Fed', 'interest rates']` 變成 `"Fed, interest rates"`。
- `html.escape(...)`：自問第 1 題。這裡只說它做了什麼：把文字裡的 `&` 換成 `&amp;`、`<` 換成 `&lt;`、`>` 換成 `&gt;`、`"` 換成 `&quot;`、`'` 換成 `&#x27;`。例如 `AT&T` 變成 `AT&amp;T`。
- 先把三樣東西處理好、各放一個變數，下面組字串時比較短。

```python
    row = "<tr><td>" + str(rank) + "</td><td>" + str(article["score"]) + "</td>"
    row = row + "<td>" + words + "</td><td>" + html.escape(article["source"]) + "</td>"
    row = row + "<td>" + html.escape(article["date"]) + "</td>"
```
- HTML 表格的寫法：`<tr>` 到 `</tr>` 是一列（table row），裡面每個 `<td>` 到 `</td>` 是一格（table data）。
- 一列有 6 格，照順序是名次、分數、命中關鍵字、來源、日期、標題。
- `rank` 和 `score` 是數字，要先 `str(...)` 變成文字才能用 `+` 接，和第 5 段一樣。
- 分三行接，寫法和 `make_brief` 一樣：每行在 `row` 後面再接一段，只是因為一行太長不好讀。

```python
    row = row + '<td><a href="' + link + '" target="_blank">' + title + "</a></td></tr>"
    return row
```
- `<a href="網址">文字</a>` 是連結：畫面上顯示「文字」，點了就去「網址」。
- `target="_blank"`：點了開一個新分頁，原本的簡報頁還在。它是 HTML 的屬性，不是 JavaScript。
- 這行開頭用單引號 `'`：字串裡面要放 `href="`，有雙引號。外面如果也用雙引號，Python 會以為字串在 `href=` 那裡就結束了。外面換成單引號，裡面的雙引號就只是普通字元。
- 最後補上 `</td></tr>`，把這一格和這一列都關起來。

```python
def make_table(articles):
    lines = ["<table>"]
    header = "<tr><th>名次</th><th>分數</th><th>命中關鍵字</th>"
    lines.append(header + "<th>來源</th><th>日期</th><th>標題</th></tr>")
```
- `<table>` 是表格的開頭。
- 第一列是欄位名稱。`<th>`（table header）和 `<td>` 一樣是一格，瀏覽器預設把它顯示成粗體、置中；`STYLE` 裡的 `text-align: left` 把它改成靠左。
- 原本這一列寫在同一行，超過 100 個字元，投影時看不完，所以先把前三格放進 `header`，下一行再接後三格。

```python
    rank = 1
    for article in articles:
        lines.append(make_row(rank, article))
        rank = rank + 1
```
- `rank` 是名次，從 1 開始，每做完一列加 1。
- 新聞在 `main` 裡已經依分數排好，所以照順序數下去就是名次。同分的新聞名次不同，誰先誰後照 `sort_by_score` 的結果。

```python
    lines.append("</table>")
    return "\n".join(lines)
```
- 加上表格的結尾，再用換行接成一整段文字，和 `make_brief` 最後一行的寫法一樣。

```python
def make_html(articles, counts):
    today = time.strftime("%Y-%m-%d")
    numbers = "抓取 " + str(counts[0]) + " 則 → 篩選後 " + str(counts[1]) + " 則"
    numbers = numbers + " → 去重後 " + str(counts[2]) + " 則"
```
- `counts` 是 `main` 傳來的清單，裡面 3 個數字：`[抓到幾則, 篩選後幾則, 去重複後幾則]`。`counts[0]` 是第一個，因為清單從 0 開始數。
- `numbers` 組出像 `抓取 197 則 → 篩選後 62 則 → 去重後 58 則` 的一句話。拆成兩行接，原因和 `make_table` 的表頭一樣，原本一行超過 100 個字元。

```python
    if len(articles) == 0:
        content = "<p>今天沒有符合關鍵字的新聞</p>"
    else:
        content = make_table(articles)
```
- 先決定頁面主體 `content` 要放什麼。
- 一則都沒有時，放一句說明，和文字版 `make_brief` 的那句一樣，不要做出只有欄位名稱的空表格。
- 有新聞才交給 `make_table` 做表格。
- `else`：上面的 `if` 不成立時才做。`if` 和 `else` 兩邊只會走一邊，所以不管哪種情況，`content` 都會有值。

```python
    page = '<!DOCTYPE html>\n<html lang="zh-Hant">\n<head>\n<meta charset="utf-8">\n'
```
- 一個網頁固定的開頭：
  - `<!DOCTYPE html>`：告訴瀏覽器這是 HTML 網頁。
  - `<html lang="zh-Hant">`：整頁的開頭，`zh-Hant` 是繁體中文。
  - `<head>`：放「關於這一頁」的設定，不會直接顯示在畫面上。
  - `<meta charset="utf-8">`：告訴瀏覽器用 UTF-8 讀這個檔，中文和 `→` 才不會變亂碼。
- 外面用單引號，原因和 `make_row` 最後一行一樣。

```python
    page = page + "<title>Signal over Noise " + today + "</title>\n" + STYLE + "</head>\n<body>\n"
    page = page + "<h1>Signal over Noise</h1>\n<p>" + today + "</p>\n<p>" + numbers + "</p>\n"
    page = page + content + "\n</body>\n</html>\n"
    return page
```
- `<title>`：瀏覽器分頁上顯示的名字。
- 接上 `STYLE`，然後 `</head>` 關掉設定區，`<body>` 開始畫面上看得到的內容。
- `<h1>` 是最大的標題，`<p>` 是一段文字（paragraph）。日期一段，三個數字一段。
- 最後放上面決定好的 `content`（表格或那句說明），再用 `</body>`、`</html>` 把整頁關起來。

```python
def save_html(page):
    filename = "brief_" + time.strftime("%Y-%m-%d") + ".html"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(page)
    return filename
```
- 和第 5 段的 `save_brief` 一樣，只差副檔名是 `.html`。
- `page` 最後已經有換行，所以這裡不用像 `save_brief` 那樣再補 `"\n"`。
- 同一天跑兩次，一樣只會留最後一次。

```python
def open_in_browser(filename):
    url = pathlib.Path(filename).resolve().as_uri()
    webbrowser.open(url)
    return url
```
- 自問第 2 題就在這裡，作用留給你回答。這裡只說寫法：
  - 第一行是一串「點」接起來的動作，從左到右做：先用 `pathlib.Path(filename)` 拿到一個東西，對它做 `.resolve()`，再對結果做 `.as_uri()`。
  - 在你電腦上實際跑出來的 `url` 長這樣：`file:///C:/Users/Austin/Desktop/Other%20Files/.../brief_2026-12-10.html`。`%20` 是空格。
- `return url`：把網址交回去。程式本身用不到，是給測試用的：測試把 `webbrowser.open` 換成一個只記下網址的假函式，再檢查網址對不對，這樣跑測試時不會真的開瀏覽器。

```python
def clean_titles(articles):
    for article in articles:
        article["title"] = clean_text(article["title"])
```
- 這三行原本寫在 `main` 裡，整段搬出來變成函式，`main` 才能多放幾行又不超過 15 行。
- 沒有 `return`，`main` 卻拿得到清理過的標題：清單裡的每個 dict，`main` 和 `clean_titles` 拿到的是同一個，不是複製一份。在這裡改了 `article["title"]`，`main` 那邊看到的就是改過的。

```python
def save_all(articles, counts):
    filename = save_brief(make_brief(articles))
    print("簡報已存成 " + filename + "，前 10 則：")
    print(make_brief(articles[:10]))
```
- 前三行原本也在 `main` 裡，原封不動搬過來，第 6 段已經說明過。

```python
    page_file = save_html(make_html(articles, counts))
    print("網頁版已存成 " + page_file + "，正在打開瀏覽器")
    open_in_browser(page_file)
```
- 先用 `make_html` 組出網頁，交給 `save_html` 存檔，拿回檔名，寫法和上面的 `save_brief(make_brief(...))` 一樣。
- 變數叫 `page_file`，不叫 `html`：程式開頭 `import html` 已經用了 `html` 這個名字。這裡如果寫 `html = ...`，在這個函式裡 `html` 就變成檔名，`html.escape` 就叫不到了。
- 最後把檔名交給 `open_in_browser`。

```python
def main():
    keywords = read_lines("keywords.txt")
    feeds = read_lines("sources.txt")
    articles = fetch_all(feeds)
    print("一共抓到", len(articles), "則新聞")
    counts = [len(articles)]
```
- 前四行和第 6 段一樣，只有檔名從 `feeds.txt` 改成 `sources.txt`。
- `counts = [len(articles)]`：做一個新清單，先放進第一個數字，抓到幾則。

```python
    clean_titles(articles)
    articles = keep_relevant(articles, keywords)
    print("篩選後剩", len(articles), "則")
    counts.append(len(articles))
    articles = remove_duplicates(articles)
    print("去重複後剩", len(articles), "則")
    counts.append(len(articles))
```
- `clean_titles(articles)`：原本的清理迴圈，現在一行。
- 每一步印完數量，就用 `append` 把同一個數字放進 `counts`。做完這段，`counts` 裡就有 3 個數字。
- 為什麼要另外存：`articles` 每一步都被換成新清單，舊的則數就不見了。網頁要同時顯示三個數字，所以當下就要記起來。

```python
    articles = sort_by_score(articles)
    save_all(articles, counts)
```
- 排序之後，把新聞和三個數字一起交給 `save_all`，存兩種簡報、印前 10 則、打開網頁。
- 整個 `main` 剛好 15 行。

### 執行結果（2026-12-10 20:15 實際跑過）

```
一共抓到 197 則新聞
篩選後剩 62 則
去重複後剩 58 則
簡報已存成 brief_2026-12-10.txt，前 10 則：
（前 10 則省略）
網頁版已存成 brief_2026-12-10.html，正在打開瀏覽器
```

網頁上的表格有 58 列，和 `brief_2026-12-10.txt` 的 58 行一樣多。

### 自問

1. 為什麼要用 `html.escape`？
2. `webbrowser` 和 `pathlib` 各做了什麼？

## 第 8 段：新聞摘要與電子報風樣式（2026-12-11）

Austin 決定：用各來源 RSS 自帶的摘要，截到 150 個字元，顯示在網頁簡報和 Streamlit 卡片上；計分仍然只看標題。樣式改成電子報風，只換 CSS，表格結構不動。

```python
def make_news(entry, url):
    return {
        "title": entry.get("title", ""),
        "summary": entry.get("summary", ""),
        ...
    }
```
- 原本這個 dict 寫在 `fetch_feed` 的迴圈裡。多存一個 `"summary"` 會讓 `fetch_feed` 變 16 行，超過 15 行的上限，所以把整理一則新聞的部分拆成 `make_news`。
- `entry.get("summary", "")`：RSS 有摘要就拿，沒有（Nature、ECB）就給空字串，後面的程式不用另外判斷有沒有這個欄位。
- `fetch_feed` 的迴圈現在只剩 `news_list.append(make_news(entry, url))`。

```python
        if char == "<":
            inside_tag = True
            result = result + " "
```
- 遇到標籤開頭時補一個空格。摘要常寫成 `<p>2040</p><p>Just</p>`，原本拿掉標籤後會黏成 `2040Just`；補了空格就變成 `2040 Just`。多出來的空格最後會被 `split` 和 `join` 併掉。標題也會受影響：`Open<b>AI</b>` 會變成 `Open AI`，就對不到 OpenAI 這個關鍵字（2026-12-11 檢查發現；Austin 決定維持每個標籤都補空格，讓摘要的字一定不會黏在一起）。

```python
def shorten(text, limit):
    if len(text) <= limit:
        return text
    cut = text[:limit]
    if " " in cut:
        cut = cut[:cut.rfind(" ")]
    return cut.rstrip(" ,.;:") + "…"
```
- 沒超過 `limit` 就原樣回傳。
- `text[:limit]`：先取前 `limit` 個字元。
- `cut.rfind(" ")`：找最後一個空格的位置，切到那裡，英文字就不會被切一半。整段都沒有空格（例如很長的網址）就不退。
- `rstrip(" ,.;:")`：去掉結尾的空格和標點，再接「…」，不會出現 `which,…`。
- IEEE Spectrum 的 RSS 摘要其實是全文，平均約 7,800 個字元，所以一定要截。

```python
def clean_articles(articles):
    for article in articles:
        article["title"] = clean_text(article["title"])
        article["summary"] = shorten(clean_text(article["summary"]), 150)
```
- 原本叫 `clean_titles`，現在連摘要一起清，所以改名。`app.py` 的 `load_articles` 也改呼叫它。
- 摘要先 `clean_text`（去標籤、換回編碼、併空白），再 `shorten`。順序反過來的話，標籤也會算進 150 個字元。

```python
    summary = html.escape(article.get("summary", ""))
    ...
    row = row + '<td><a href="' + link + '" target="_blank">' + title + "</a>"
    row = row + '<div class="summary">' + summary + "</div></td></tr>"
```
- `article.get("summary", "")`：舊測試的假新聞沒有 `"summary"`，用 `get` 才不會出錯。
- 摘要也要 `html.escape`，理由和標題一樣：摘要裡的 `<`、`&` 不能弄壞網頁。
- `<div class="summary">`：一塊放摘要的區域，`class` 讓 `STYLE` 可以替它設字級和顏色。摘要是空的時候，`STYLE` 裡的 `.summary:empty { display: none; }` 讓它不佔位置。

`STYLE`（電子報風）：
- 米白底 `#faf7f0`、置中窄欄 `max-width: 860px`、大標和新聞標題用襯線字 Georgia，名次是紅棕色 `#b5442c` 大數字，其他欄位是小灰字。
- 字型把 `"Segoe UI", Arial` 排在中文字型前面，`’` 這類英文標點才不會被中文字型畫成全形寬。
- 舊測試第 53 項檢查 `padding: 6px 10px`、`border-bottom: 1px solid #ddd`、`th { background`，這幾條基本規則保留，間距是在後面另外加規則放大。

`app.py`：
- `.streamlit/config.toml` 設定同一套配色和字型（`chartCategoricalColors` 讓長條圖變紅棕色），Streamlit 啟動時會自動讀。
- `layout="centered"`：版面改成置中窄欄。
- 卡片標題前加 `"##### "`，變成小標題，就會用設定裡的襯線字。
- 有摘要才 `st.markdown(escape_md(...))`，`escape_md` 避免摘要裡的 `*`、`$` 被當成格式。

### 自問

1. 為什麼摘要要先 `clean_text` 再 `shorten`？
2. `make_row` 為什麼用 `article.get("summary", "")`，不用 `article["summary"]`？

## 第 9 段：上台前修的五個問題（2026-12-11）

2026-12-11 總檢查找到的問題，Austin 決定上台前就修。

```python
socket.setdefaulttimeout(20)
```
- 寫在 import 下面，整支程式只執行一次。之後所有網路連線最多等 20 秒，沒回應就丟出錯誤。`app.py` import 主程式時也會執行到，所以介面一樣有逾時。

```python
    try:
        feed = feedparser.parse(url)
    except OSError as error:
        print("警告：這個來源連線逾時或失敗，跳過：", url, error)
        return []
```
- 這是整個專案唯一的 `try`（Austin 2026-12-11 決定的例外）。實測：設了逾時以後，來源卡住時 feedparser 不會自己處理，會直接丟出 `TimeoutError`，沒接住的話整支程式中斷。
- `try` 底下放「可能出錯的那一行」，`except OSError` 接住網路類的錯誤（`TimeoutError` 也算 `OSError` 的一種），印警告、回傳空清單，`fetch_all` 就接著抓下一個來源。

```python
def is_tag_start(char):
    return (char.isascii() and char.isalpha()) or char == "/" or char == "!"
```
- 判斷 `<` 後面那個字是不是標籤的開頭。HTML 標籤長得像 `<b>`、`</p>`、`<!-- -->`，所以只有英文字母、`/`、`!` 才算。
- `isascii()` 加 `isalpha()`：只算英文字母，中文字的 `isalpha()` 也是 True，要排除。

```python
    for i in range(len(text)):
        char = text[i]
        if char == "<" and is_tag_start(text[i + 1:i + 2]):
            ...
        elif char == ">" and inside_tag:
```
- 原本用 `for char in text`，看不到下一個字。改成用位置 `i` 跑，`text[i + 1:i + 2]` 就是下一個字；在最後一個字時會拿到空字串，`is_tag_start("")` 是 False，不會出錯。
- `>` 只有在標籤裡才代表標籤結束；標題寫 `inflation > 2%` 時，`>` 會留下。
- 修之前：`"Fed says rate < 3% likely, inflation > 2%"` 變成 `"Fed says rate 2%"`；修之後原樣保留。

```python
    cut = text[:limit + 1]
    if " " in cut:
        cut = cut[:cut.rfind(" ")]
    else:
        cut = text[:limit]
```
- 多看一個字：如果第 `limit + 1` 個字是空格，代表前面那個字剛好放得下，就不用退。修之前 `shorten("abcd efghi jk", 10)` 得到 `"abcd…"`，修之後是 `"abcd efghi…"`。
- 整段都沒有空格時，切在 `limit`，結果不會超過上限。

```python
        if not article["link"].startswith("http"):
            article["link"] = ""
```
- 放在 `clean_articles`，清理時就把不是 `http` 開頭的連結（例如 `javascript:`）清掉，網頁版和介面都不會出現能執行程式的連結。`make_row` 不用改。

`app.py` 的 `date_key`：
- 日期只有「月/日」，沒有年份。月份比這個月大的，例如 1 月時看到 `12/31`，算成去年，前面加 `"0"`；其他加 `"1"`。由大到小排，今年的日期就排在去年前面。沒有日期的 `--/--` 回傳空字串，排最後。

### 自問

1. 為什麼 `try` 只包 `feedparser.parse(url)` 那一行，不把整個函式包起來？
2. `text[i + 1:i + 2]` 和 `text[i + 1]` 差在哪？為什麼這裡用前者？

## 第 10 段：每六小時自動更新（2026-12-11）

Austin 決定網頁簡報檔和互動介面都要每六小時更新一次；排程跑主程式時不打開瀏覽器；介面用只用 Python 的做法。

```python
    if "--no-browser" in sys.argv:
        print("網頁版已存成 " + page_file)
    else:
        print("網頁版已存成 " + page_file + "，正在打開瀏覽器")
        open_in_browser(page_file)
```
- `sys.argv` 是一個清單，裝著執行程式時打在後面的字。`python signal_over_noise.py --no-browser` 執行時，清單裡就會有 `"--no-browser"`。
- 有這個字就只印出檔名，不打開瀏覽器；沒有就照原本的做法打開。排程用的 `run_brief.bat` 會加上這個字，所以每六小時跑一次時不會一直跳出瀏覽器。

`run_brief.bat`：
- `cd /d "%~dp0"`：先切到 bat 所在的資料夾，程式才找得到 `keywords.txt`。排程器執行時，原本所在的資料夾不一定是專案資料夾。
- 用 `.venv` 裡的 Python 執行，套件才會在。

`app.py`：

```python
REFRESH_SECONDS = 6 * 60 * 60
```
- 六小時換成秒數。快取 `@st.cache_data(ttl=REFRESH_SECONDS)` 和自動更新都用這個數字，兩邊一起改。

```python
def auto_refresh():
    if "loaded_at" not in st.session_state:
        st.session_state["loaded_at"] = time.time()
    elif time.time() - st.session_state["loaded_at"] >= REFRESH_SECONDS:
        st.session_state["loaded_at"] = time.time()
        st.rerun()
```
- `st.session_state` 是 Streamlit 幫每個瀏覽器分頁記東西的地方，介面重跑時不會清掉。第一次呼叫時記下現在的時間。
- 之後每次呼叫，看距離記下的時間過了多久；滿六小時就把時間重設，再 `st.rerun()` 讓整個介面從頭跑一次。這時快取剛好也到期，`load_articles` 會重新抓新聞。

```python
    st.fragment(auto_refresh, run_every=REFRESH_SECONDS)()
```
- `st.fragment(函式, run_every=秒數)` 會回傳一個新的函式，畫面上每隔這麼多秒就自動再呼叫一次；最後的 `()` 是第一次呼叫它。
- 這裡沒有寫成 `@` 的寫法，是直接呼叫；`st.fragment` 本身是 Streamlit 的裝飾器函式。
- 實測（把六小時改成 8 秒）：畫面上的時間每 8 秒左右更新一次，瀏覽器沒有重新載入頁面，也沒有錯誤畫面。

### 自問

1. 為什麼 `auto_refresh` 第一次被呼叫時，不能直接 `st.rerun()`？
2. 為什麼 `run_brief.bat` 要先 `cd` 到自己的資料夾？

## 第 11 段：最新的排最上面（2026-12-11）

起因：重新抓取後第一則一直是舊新聞，因為原本依分數排，3 分的舊新聞一直在最前面。Austin：「依照快訊新舊排序，最新的顯示在最上面」。

```python
def get_time(entry):
    published = entry.get("published_parsed")
    if published is None:
        return ""
    return time.strftime("%Y-%m-%d %H:%M:%S", published)
```
- 和 `get_date` 一樣取發布時間，但排成「年-月-日 時:分:秒」。原本的「月/日」只到日，同一天的新聞分不出先後，跨年也會排錯。
- 這種寫法的文字照字母順序排，剛好就是時間順序，所以排序時直接比文字就好。
- 沒有時間就回傳空字串，空字串比任何時間都「小」，由新到舊排時會在最後。

```python
def sort_newest_first(articles):
    return sorted(sort_by_score(articles), key=get_time_key, reverse=True)
```
- 先用原本的 `sort_by_score` 依分數排好，再依時間由新到舊排一次。
- `sorted` 是穩定排序：時間一樣的，會保持第一次排好的順序，也就是分數高的在前。
- `main` 和 `app.py` 的 `load_articles` 都改用它；介面選「全部」時，`sort_by_topic` 仍把 AI 整組排前面，因為它也是穩定排序，各組裡還是新到舊。

### 自問

1. 為什麼時間要排成「年-月-日 時:分:秒」，不能用原本的「月/日」排？
2. `sort_newest_first` 為什麼要先依分數排一次？
