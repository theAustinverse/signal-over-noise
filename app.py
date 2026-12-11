# Signal over Noise 本機互動介面：用 Streamlit 篩選、統計、瀏覽每日新聞
# 執行：streamlit run app.py

import time

import streamlit as st

import signal_over_noise as son

FOOTER = "個人學習專案，只列標題、RSS 摘要前 150 個字元與原文連結，不轉載全文"
EMPTY = "沒有符合條件的新聞，試著多勾幾個來源或降低分數"
MD_SPECIAL = "\\`*_{}[]()#+-.!|<>$~"
REFRESH_SECONDS = 6 * 60 * 60


# ===== 不依賴 streamlit 的普通函式（可以直接測試） =====
# 依來源、關鍵字、最低分數、日期篩選；關鍵字沒選代表全部，日期「全部」代表不限
def filter_articles(articles, sources, keywords, min_score, date):
    result = []
    for article in articles:
        if article["source"] not in sources:
            continue
        if article["score"] < min_score:
            continue
        if date != "全部" and article["date"] != date:
            continue
        if len(keywords) > 0 and not has_any(article["keywords"], keywords):
            continue
        result.append(article)
    return result


# 第一個清單裡有沒有任何一項出現在第二個清單
def has_any(items, wanted):
    for item in items:
        if item in wanted:
            return True
    return False


# 命中任何一個 AI 關鍵字就是「AI」，否則是「總經」
def get_topic(article, ai_keywords):
    if has_any(article["keywords"], ai_keywords):
        return "AI"
    return "總經"


# 替每則新聞記下主題
def add_topics(articles, ai_keywords):
    for article in articles:
        article["topic"] = get_topic(article, ai_keywords)


# 只留某個主題的新聞；「全部」代表不限
def filter_topic(articles, topic):
    if topic == "全部":
        return articles
    result = []
    for article in articles:
        if article["topic"] == topic:
            result.append(article)
    return result


# AI 新聞排在前面，總經在後面，同主題內維持原本的順序（也就是分數排序）
def sort_by_topic(articles):
    ai_list = []
    macro_list = []
    for article in articles:
        if article["topic"] == "AI":
            ai_list.append(article)
        else:
            macro_list.append(article)
    return ai_list + macro_list


# 數每個來源有幾則，回傳 dict：{來源: 則數}，依第一次出現的順序
def count_by_source(articles):
    counts = {}
    for article in articles:
        source = article["source"]
        counts[source] = counts.get(source, 0) + 1
    return counts


# 數每個關鍵字被命中幾次，回傳次數最多的前 n 個 (關鍵字, 次數)，同次數維持原順序
def count_keywords_top(articles, n):
    counts = {}
    for article in articles:
        for keyword in article["keywords"]:
            counts[keyword] = counts.get(keyword, 0) + 1
    pairs = sorted(counts.items(), key=get_count, reverse=True)
    return pairs[:n]


# 取出 (名稱, 次數) 裡的次數，給排序用
def get_count(pair):
    return pair[1]


# 取出某個欄位出現過的值，不重複，依第一次出現的順序
def unique_values(articles, field):
    values = []
    for article in articles:
        if article[field] not in values:
            values.append(article[field])
    return values


# 在 Markdown 的特殊符號前加反斜線，標題裡的 * [ ] $ 這類符號才不會被當成格式
def escape_md(text):
    result = ""
    for char in text:
        if char in MD_SPECIAL:
            result = result + "\\"
        result = result + char
    return result


# 標題做成 Markdown 連結；連結不是 http 開頭就只顯示標題
def md_link(article):
    title = escape_md(article["title"])
    if not article["link"].startswith("http"):
        return title
    return "[" + title + "](<" + article["link"] + ">)"


# 把新聞排成 Markdown 表格：名次、主題、分數、命中關鍵字、來源、日期、標題連結
def make_markdown_table(articles):
    lines = ["| 名次 | 主題 | 分數 | 命中關鍵字 | 來源 | 日期 | 標題 |", "|---|---|---|---|---|---|---|"]
    rank = 1
    for article in articles:
        cells = [str(rank), article["topic"], str(article["score"])]
        cells = cells + [escape_md(", ".join(article["keywords"]))]
        cells = cells + [escape_md(article["source"]), escape_md(article["date"]), md_link(article)]
        lines.append("| " + " | ".join(cells) + " |")
        rank = rank + 1
    return "\n".join(lines)


# 把 (名稱, 數字) 清單轉成圖表要的兩欄資料
def to_chart_data(pairs, name_label, value_label):
    names = []
    values = []
    for pair in pairs:
        names.append(pair[0])
        values.append(pair[1])
    return {name_label: names, value_label: values}


# ===== 畫面 =====
# 抓取、清理、篩選、去重、排序、標主題，回傳新聞、三個則數和來源清單；一小時內再呼叫直接用快取
@st.cache_data(ttl=REFRESH_SECONDS, show_spinner=False)
def load_articles():
    keywords = son.read_lines("keywords.txt")
    articles = son.fetch_all(son.read_lines("sources.txt"))
    sources = unique_values(articles, "source")
    counts = [len(articles)]
    son.clean_articles(articles)
    articles = son.keep_relevant(articles, keywords)
    counts.append(len(articles))
    articles = son.remove_duplicates(articles)
    counts.append(len(articles))
    add_topics(articles, son.read_lines("keywords_ai.txt"))
    return son.sort_newest_first(articles), counts, sources


# 日期排序用的鍵：月份比這個月大的算去年（例如 1 月時的 12/31），排在後面；沒有日期的排最後
def date_key(date):
    if not date[:2].isdigit():
        return ""
    if int(date[:2]) > int(time.strftime("%m")):
        return "0" + date
    return "1" + date


# 側欄的篩選控制項，回傳 [勾選的來源, 選的關鍵字, 最低分數, 日期, 主題]
def sidebar_controls(articles, sources):
    st.sidebar.header("篩選")
    topic = st.sidebar.selectbox("主題", ["全部", "AI", "總經"])
    picked = pick_sources(sources)
    keywords = st.sidebar.multiselect("關鍵字（不選＝全部）", son.read_lines("keywords.txt"))
    min_score = st.sidebar.slider("最低分數", 1, 3, 1)
    dates = sorted(unique_values(articles, "date"), key=date_key, reverse=True)
    date = st.sidebar.selectbox("日期", ["全部"] + dates)
    if st.sidebar.button("重新抓取"):
        load_articles.clear()
        st.rerun()
    return [picked, keywords, min_score, date, topic]


# 側欄的來源勾選框，每個來源一個，預設全勾；回傳勾選的來源
def pick_sources(sources):
    st.sidebar.write("來源")
    picked = []
    for source in sources:
        if st.sidebar.checkbox(source, value=True):
            picked.append(source)
    return picked


# 三張數字卡：抓取、篩選後、去重後
def show_metrics(counts):
    col1, col2, col3 = st.columns(3)
    col1.metric("抓取", counts[0])
    col2.metric("篩選後", counts[1])
    col3.metric("去重後", counts[2])


# 兩張長條圖：各來源新聞數、關鍵字命中次數前 10 名，都依照目前篩選結果
def show_charts(articles):
    left, right = st.columns(2)
    sources = to_chart_data(list(count_by_source(articles).items()), "來源", "則數")
    top = to_chart_data(count_keywords_top(articles, 10), "關鍵字", "次數")
    left.subheader("各來源新聞數")
    left.bar_chart(sources, x="來源", y="則數", sort="-則數")
    right.subheader("關鍵字命中次數前 10 名")
    right.bar_chart(top, x="關鍵字", y="次數", sort="-次數")


# 一則新聞的卡片：標題連結、摘要（有的話），下面是主題｜來源｜日期｜分數，再下面是命中的關鍵字
def show_card(article):
    with st.container(border=True):
        st.markdown("##### " + md_link(article))
        if article.get("summary", "") != "":
            st.markdown(escape_md(article["summary"]))
        info = article["topic"] + "｜" + article["source"] + "｜" + article["date"]
        st.caption(info + "｜" + str(article["score"]) + " 分")
        st.caption("命中關鍵字：" + ", ".join(article["keywords"]))


# 顯示則數；有結果就畫兩張長條圖，再分成「卡片」「表格」兩個分頁；沒結果就顯示提示
def show_results(articles):
    st.write("目前顯示 " + str(len(articles)) + " 則")
    if len(articles) == 0:
        st.info(EMPTY)
        return
    show_charts(articles)
    cards, table = st.tabs(["卡片", "表格"])
    with cards:
        for article in articles:
            show_card(article)
    with table:
        st.markdown(make_markdown_table(articles))


# 介面開著超過六小時就重跑整個介面；快取也剛好到期，所以會重新抓新聞
def auto_refresh():
    if "loaded_at" not in st.session_state:
        st.session_state["loaded_at"] = time.time()
    elif time.time() - st.session_state["loaded_at"] >= REFRESH_SECONDS:
        st.session_state["loaded_at"] = time.time()
        st.rerun()


# 依序畫出標題、數字卡、側欄、圖表與結果、頁尾；最後讓 Streamlit 每六小時呼叫一次 auto_refresh
def main():
    st.set_page_config(page_title="Signal over Noise", layout="centered")
    st.title("Signal over Noise")
    st.write("從 AI 與總體經濟新聞裡，依關鍵字挑出值得看的")
    with st.spinner("正在抓取新聞…"):
        articles, counts, sources = load_articles()
    show_metrics(counts)
    chosen = sidebar_controls(articles, sources)
    shown = filter_articles(articles, chosen[0], chosen[1], chosen[2], chosen[3])
    shown = sort_by_topic(filter_topic(shown, chosen[4]))
    show_results(shown)
    st.divider()
    st.caption(FOOTER)
    st.fragment(auto_refresh, run_every=REFRESH_SECONDS)()


if __name__ == "__main__":
    main()
