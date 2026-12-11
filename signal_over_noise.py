# Signal over Noise：每日 AI 與全球經濟新聞簡報

import html
import pathlib
import socket
import sys
import time
import webbrowser

import feedparser

# 每個來源最多等 20 秒；超過就讓連線失敗，由 fetch_feed 跳過這個來源
socket.setdefaulttimeout(20)

# ===== 第 1 段：讀設定檔 =====
# 讀一個文字檔，把每一行放進清單回傳；空白行和 # 開頭的註解行跳過
def read_lines(filename):
    lines = []
    with open(filename, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line == "" or line.startswith("#"):
                continue
            lines.append(line)
    return lines

# ===== 第 2 段：抓 RSS =====
# 取出一則新聞的發布日期，排成「月/日」；沒有日期就回傳 --/--
def get_date(entry):
    published = entry.get("published_parsed")
    if published is None:
        return "--/--"
    return time.strftime("%m/%d", published)

# 取出一則新聞的完整發布時間（年-月-日 時:分:秒），給排序用；沒有時間就回傳空字串
def get_time(entry):
    published = entry.get("published_parsed")
    if published is None:
        return ""
    return time.strftime("%Y-%m-%d %H:%M:%S", published)

# 把一則 RSS 新聞的標題、摘要、連結、日期、發布時間、來源放進 dict 回傳
def make_news(entry, url):
    return {
        "title": entry.get("title", ""),
        "summary": entry.get("summary", ""),
        "link": entry.get("link", ""),
        "date": get_date(entry),
        "time": get_time(entry),
        "source": url.split("/")[2].replace("www.", ""),
    }

# 抓一個 RSS 來源，每則新聞交給 make_news 整理，放進清單回傳；連線逾時或失敗就跳過
def fetch_feed(url):
    try:
        feed = feedparser.parse(url)
    except OSError as error:
        print("警告：這個來源連線逾時或失敗，跳過：", url, error)
        return []
    if len(feed.entries) == 0:
        print("警告：這個來源抓不到新聞，跳過：", url)
        return []
    news_list = []
    for entry in feed.entries:
        news_list.append(make_news(entry, url))
    return news_list

# 依序抓每一個來源，把所有新聞合成一個清單
def fetch_all(feeds):
    all_news = []
    for url in feeds:
        news_list = fetch_feed(url)
        all_news.extend(news_list)
    return all_news

# ===== 第 3 段：清理與計分 =====
# 判斷 < 後面那個字是不是 HTML 標籤的開頭：英文字母、/ 或 !
def is_tag_start(char):
    return (char.isascii() and char.isalpha()) or char == "/" or char == "!"

# 把 HTML 標籤換成空格、&#8217; 這類編碼換回原字，再把連續的空白併成一個；「rate < 3%」的 < 會留著
def clean_text(text):
    result = ""
    inside_tag = False
    for i in range(len(text)):
        char = text[i]
        if char == "<" and is_tag_start(text[i + 1:i + 2]):
            inside_tag = True
            result = result + " "
        elif char == ">" and inside_tag:
            inside_tag = False
        elif not inside_tag:
            result = result + char
    return " ".join(html.unescape(result).split())

# 文字超過 limit 個字元就截短：退到最後一個空格，不把字切一半，結尾加「…」
def shorten(text, limit):
    if len(text) <= limit:
        return text
    cut = text[:limit + 1]
    if " " in cut:
        cut = cut[:cut.rfind(" ")]
    else:
        cut = text[:limit]
    return cut.rstrip(" ,.;:") + "…"

# 轉小寫，字母和數字以外的字元都換成空格，前後各加一個空格，方便整字比對
def simplify(text):
    result = ""
    for char in text.lower():
        if char.isalnum():
            result = result + char
        else:
            result = result + " "
    return " " + " ".join(result.split()) + " "

# 找出一段文字符合哪些關鍵字（整字比對、不分大小寫），放進清單回傳
def find_keywords(text, keywords):
    simple_text = simplify(text)
    found = []
    for keyword in keywords:
        if simplify(keyword) in simple_text:
            found.append(keyword)
    return found

# ===== 第 4 段：篩選、去重複、排序 =====
# 替每則新聞記下命中的關鍵字、算分數，只留下 1 分以上的
def keep_relevant(articles, keywords):
    relevant = []
    for article in articles:
        article["keywords"] = find_keywords(article["title"], keywords)
        article["score"] = len(article["keywords"])
        if article["score"] > 0:
            relevant.append(article)
    return relevant

# 標題完全相同的新聞只留第一則
def remove_duplicates(articles):
    seen_titles = []
    unique = []
    for article in articles:
        if article["title"] not in seen_titles:
            seen_titles.append(article["title"])
            unique.append(article)
    return unique

# 取出一則新聞的分數，給排序用
def get_score(article):
    return article["score"]

# 依分數由高到低排序，同分的維持原本順序
def sort_by_score(articles):
    return sorted(articles, key=get_score, reverse=True)

# 取出一則新聞的發布時間，給 sort_newest_first 排序用
def get_time_key(article):
    return article.get("time", "")

# 最新的排最上面：先依分數排，再依發布時間由新到舊排；同一個時間的，分數高的在前，沒有時間的排最後
def sort_newest_first(articles):
    return sorted(sort_by_score(articles), key=get_time_key, reverse=True)

# ===== 第 5 段：產生與儲存簡報 =====
# 每則新聞排成一行：[月/日] 標題 - 來源（分數）
def make_brief(articles):
    if len(articles) == 0:
        return "今天沒有符合關鍵字的新聞"
    lines = []
    for article in articles:
        line = "[" + article["date"] + "] " + article["title"]
        line = line + " - " + article["source"] + "（" + str(article["score"]) + "）"
        lines.append(line)
    return "\n".join(lines)

# 把簡報存成 brief_今天日期.txt，回傳檔名
def save_brief(text):
    filename = "brief_" + time.strftime("%Y-%m-%d") + ".txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return filename

# ===== 第 6 段：產生網頁版簡報 =====
# 網頁的樣式（電子報風）：米白底、置中窄欄、襯線大標，表格只留細分隔線，標題連結不加底線
STYLE = """<style>
body { margin: 0 auto; padding: 48px 24px; max-width: 860px; line-height: 1.6;
  background: #faf7f0; color: #1f1d1a;
  font-family: "Segoe UI", Arial, "Microsoft JhengHei", "PingFang TC", sans-serif; }
h1 { margin: 0; font-family: Georgia, "Noto Serif TC", serif; font-size: 44px; }
h1 + p { margin: 4px 0 0; color: #8a8378; }
h1 + p + p { margin: 0 0 24px; padding-bottom: 16px; color: #8a8378;
  border-bottom: 3px double #1f1d1a; }
table { border-collapse: collapse; width: 100%; }
th, td { text-align: left; padding: 6px 10px; border-bottom: 1px solid #ddd; }
th { background: transparent; white-space: nowrap; font-weight: normal; }
th, td { vertical-align: top; color: #8a8378; font-size: 13px; }
td { padding-top: 14px; padding-bottom: 14px; }
td:first-child { color: #b5442c; font-family: Georgia, serif; font-size: 20px; }
td:last-child { color: #1f1d1a; font-family: Georgia, "Noto Serif TC", serif; font-size: 18px; }
a { color: inherit; text-decoration: none; }
a:hover { color: #b5442c; text-decoration: underline; }
.summary { margin-top: 6px; color: #5f594f; font-size: 14px; line-height: 1.5;
  font-family: "Segoe UI", Arial, "Microsoft JhengHei", sans-serif; }
.summary:empty { display: none; }
</style>
"""

# 把一則新聞排成表格的一列：名次、分數、命中關鍵字、來源、日期、標題連結，標題下面放摘要
def make_row(rank, article):
    words = html.escape(", ".join(article["keywords"]))
    link = html.escape(article["link"])
    title = html.escape(article["title"])
    summary = html.escape(article.get("summary", ""))
    row = "<tr><td>" + str(rank) + "</td><td>" + str(article["score"]) + "</td>"
    row = row + "<td>" + words + "</td><td>" + html.escape(article["source"]) + "</td>"
    row = row + "<td>" + html.escape(article["date"]) + "</td>"
    row = row + '<td><a href="' + link + '" target="_blank">' + title + "</a>"
    row = row + '<div class="summary">' + summary + "</div></td></tr>"
    return row

# 把所有新聞排成一個表格，名次從 1 開始
def make_table(articles):
    lines = ["<table>"]
    header = "<tr><th>名次</th><th>分數</th><th>命中關鍵字</th>"
    lines.append(header + "<th>來源</th><th>日期</th><th>標題</th></tr>")
    rank = 1
    for article in articles:
        lines.append(make_row(rank, article))
        rank = rank + 1
    lines.append("</table>")
    return "\n".join(lines)

# 組出完整的網頁：標題、日期、三個數字、排名表格；沒有新聞時改成一句說明
def make_html(articles, counts):
    today = time.strftime("%Y-%m-%d")
    numbers = "抓取 " + str(counts[0]) + " 則 → 篩選後 " + str(counts[1]) + " 則"
    numbers = numbers + " → 去重後 " + str(counts[2]) + " 則"
    if len(articles) == 0:
        content = "<p>今天沒有符合關鍵字的新聞</p>"
    else:
        content = make_table(articles)
    page = '<!DOCTYPE html>\n<html lang="zh-Hant">\n<head>\n<meta charset="utf-8">\n'
    page = page + "<title>Signal over Noise " + today + "</title>\n" + STYLE + "</head>\n<body>\n"
    page = page + "<h1>Signal over Noise</h1>\n<p>" + today + "</p>\n<p>" + numbers + "</p>\n"
    page = page + content + "\n</body>\n</html>\n"
    return page

# 把網頁存成 brief_今天日期.html，回傳檔名
def save_html(page):
    filename = "brief_" + time.strftime("%Y-%m-%d") + ".html"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(page)
    return filename

# 把檔名轉成絕對路徑的 file:// 網址，用預設瀏覽器打開，回傳這個網址
def open_in_browser(filename):
    url = pathlib.Path(filename).resolve().as_uri()
    webbrowser.open(url)
    return url

# ===== 第 7 段：主流程 =====
# 清理每則新聞的標題和摘要（摘要截到 150 個字元）；不是 http 開頭的連結清掉
def clean_articles(articles):
    for article in articles:
        article["title"] = clean_text(article["title"])
        article["summary"] = shorten(clean_text(article["summary"]), 150)
        if not article["link"].startswith("http"):
            article["link"] = ""

# 存文字版和網頁版簡報，印出前 10 則，再打開網頁版；執行時加上 --no-browser（排程用）就不打開
def save_all(articles, counts):
    filename = save_brief(make_brief(articles))
    print("簡報已存成 " + filename + "，前 10 則：")
    print(make_brief(articles[:10]))
    page_file = save_html(make_html(articles, counts))
    if "--no-browser" in sys.argv:
        print("網頁版已存成 " + page_file)
    else:
        print("網頁版已存成 " + page_file + "，正在打開瀏覽器")
        open_in_browser(page_file)

# 依序執行每一個步驟，記下三個階段的則數
def main():
    keywords = read_lines("keywords.txt")
    feeds = read_lines("sources.txt")
    articles = fetch_all(feeds)
    print("一共抓到", len(articles), "則新聞")
    counts = [len(articles)]
    clean_articles(articles)
    articles = keep_relevant(articles, keywords)
    print("篩選後剩", len(articles), "則")
    counts.append(len(articles))
    articles = remove_duplicates(articles)
    print("去重複後剩", len(articles), "則")
    counts.append(len(articles))
    articles = sort_newest_first(articles)
    save_all(articles, counts)

if __name__ == "__main__":
    main()
