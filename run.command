#!/bin/bash
# Signal over Noise 一鍵啟動（Mac）：檢查 Python 和版本、第一次自動安裝套件，再打開互動介面
cd "$(dirname "$0")" || exit 1

wait_enter() {
    read -r -p "按 Enter 關閉視窗……" _
}

if ! python3 --version >/dev/null 2>&1; then
    echo "找不到 Python。"
    echo "請到 https://www.python.org/downloads/ 下載 macOS 版安裝，裝好後再打開一次 run.command。"
    wait_enter
    exit 1
fi

if ! python3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)"; then
    python3 --version
    echo "這個 Python 版本太舊，需要 3.11 以上，建議 3.13 或 3.14。"
    echo "請到 https://www.python.org/downloads/ 安裝新版，裝好後再打開一次 run.command。"
    wait_enter
    exit 1
fi

if .venv/bin/python -c "import streamlit, feedparser" >/dev/null 2>&1; then
    echo "已經安裝過套件，直接啟動。"
else
    echo "第一次使用（或資料夾搬過位置）：正在建立虛擬環境並安裝套件，大約需要幾分鐘，請不要關掉視窗。"
    if ! python3 -m venv --clear .venv || ! .venv/bin/python -m pip install -r requirements.txt; then
        echo ""
        echo "安裝時發生錯誤，請把上面的訊息截圖給作者。"
        wait_enter
        exit 1
    fi
fi

echo ""
echo "第一次啟動大約要等 20 秒，瀏覽器會自動打開介面（網址在下面的 Local URL，通常是 http://localhost:8501）"
echo "如果視窗裡問 Email，直接按 Enter 跳過。"
echo "要關閉介面時，在這個視窗按 Control+C。"
echo ""
.venv/bin/python -m streamlit run app.py
echo ""
echo "介面已經停止。如果上面有錯誤訊息，請截圖給作者。"
wait_enter
