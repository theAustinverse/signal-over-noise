@echo off
chcp 65001 >nul
rem Signal over Noise 一鍵啟動（Windows）：檢查 Python 和版本、第一次自動安裝套件，再打開互動介面
cd /d "%~dp0"

python --version >nul 2>&1
if errorlevel 1 goto no_python
python -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)"
if errorlevel 1 goto old_python

".venv\Scripts\python.exe" -c "import streamlit, feedparser" >nul 2>&1
if not errorlevel 1 goto start
echo 第一次使用（或資料夾搬過位置）：正在建立虛擬環境並安裝套件，大約需要幾分鐘，請不要關掉視窗。
python -m venv --clear .venv
if errorlevel 1 goto fail
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto fail
goto launch

:start
echo 已經安裝過套件，直接啟動。

:launch
echo.
echo 第一次啟動大約要等 20 秒，瀏覽器會自動打開介面（網址在下面的 Local URL，通常是 http://localhost:8501）
echo 如果視窗裡問 Email，直接按 Enter 跳過。
echo 要關閉介面時，在這個視窗按 Ctrl+C。
echo.
".venv\Scripts\python.exe" -m streamlit run app.py
echo.
echo 介面已經停止。如果上面有錯誤訊息，請截圖給作者。
pause
exit /b 0

:no_python
echo 找不到 Python。
echo 請到 https://www.python.org/downloads/ 下載安裝。
echo 安裝畫面最下面要勾選「Add python.exe to PATH」，裝好後再雙擊一次 run.bat。
pause
exit /b 1

:old_python
python --version
echo 這個 Python 版本太舊，需要 3.11 以上，建議 3.13 或 3.14。
echo 請到 https://www.python.org/downloads/ 安裝新版，安裝時勾選「Add python.exe to PATH」，裝好後再雙擊一次 run.bat。
pause
exit /b 1

:fail
echo.
echo 安裝時發生錯誤，請把上面的訊息截圖給作者。
pause
exit /b 1
