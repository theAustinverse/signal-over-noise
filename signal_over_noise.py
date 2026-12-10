# Signal over Noise：每日 AI 與全球經濟新聞簡報

import time

import feedparser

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

# 抓一個 RSS 來源，把每則新聞的標題、連結、日期、來源放進 dict，整理成清單回傳
def fetch_feed(url):
    feed = feedparser.parse(url)
    if len(feed.entries) == 0:
        print("警告：這個來源抓不到新聞，跳過：", url)
        return []
    news_list = []
    for entry in feed.entries:
        news = {
            "title": entry.get("title", ""),
            "link": entry.get("link", ""),
            "date": get_date(entry),
            "source": url.split("/")[2].replace("www.", ""),
        }
        news_list.append(news)
    return news_list

# 依序抓每一個來源，把所有新聞合成一個清單
def fetch_all(feeds):
    all_news = []
    for url in feeds:
        news_list = fetch_feed(url)
        all_news.extend(news_list)
    return all_news

# ===== 第 3 段：清理與計分 =====
# 去掉 < > 包起來的 HTML 標籤，再把連續的空白併成一個
def clean_text(text):
    result = ""
    inside_tag = False
    for char in text:
        if char == "<":
            inside_tag = True
        elif char == ">":
            inside_tag = False
        elif not inside_tag:
            result = result + char
    return " ".join(result.split())

# 轉小寫，字母和數字以外的字元都換成空格，前後各加一個空格，方便整字比對
def simplify(text):
    result = ""
    for char in text.lower():
        if char.isalnum():
            result = result + char
        else:
            result = result + " "
    return " " + " ".join(result.split()) + " "

# 算一段文字符合幾個關鍵字（整字比對、不分大小寫）
def count_keywords(text, keywords):
    simple_text = simplify(text)
    count = 0
    for keyword in keywords:
        if simplify(keyword) in simple_text:
            count = count + 1
    return count

# ===== 第 4 段：篩選、去重複、排序 =====
# 替每則新聞算分數，只留下 1 分以上的
def keep_relevant(articles, keywords):
    relevant = []
    for article in articles:
        article["score"] = count_keywords(article["title"], keywords)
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

# ===== 第 6 段：主流程 =====
# 依序執行每一個步驟
def main():
    keywords = read_lines("keywords.txt")
    feeds = read_lines("sources.txt")
    articles = fetch_all(feeds)
    print("一共抓到", len(articles), "則新聞")
    for article in articles:
        article["title"] = clean_text(article["title"])
    articles = keep_relevant(articles, keywords)
    print("篩選後剩", len(articles), "則")
    articles = remove_duplicates(articles)
    print("去重複後剩", len(articles), "則")
    articles = sort_by_score(articles)
    filename = save_brief(make_brief(articles))
    print("簡報已存成 " + filename + "，前 10 則：")
    print(make_brief(articles[:10]))

if __name__ == "__main__":
    main()
