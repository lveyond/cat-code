@echo off
chcp 65001 >nul
title 代码猫 - AI代码助手

echo ============================================================
echo 🐱 代码猫 - AI代码助手
echo ============================================================
echo.
echo 正在启动应用...
echo 浏览器将自动打开 http://localhost:8502
echo.
echo 提示：关闭此窗口将停止应用
echo ============================================================
echo.

python -m streamlit run cat-code.py --server.headless true --server.port 8502

pause
