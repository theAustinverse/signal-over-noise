@echo off
chcp 65001 >nul
rem 排程用：在專案資料夾執行主程式，更新 brief_日期.txt 和 .html，不打開瀏覽器
cd /d "%~dp0"
".venv\Scripts\python.exe" signal_over_noise.py --no-browser
