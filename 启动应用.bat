@echo off
chcp 65001 >nul
title 预算计算器网页应用

echo ================================================
echo 💰 预算计算器网页应用
echo Budget Calculator Web Application  
echo ================================================
echo.

echo 🚀 正在启动应用...
python start_app.py

if %errorlevel% neq 0 (
    echo.
    echo ❌ 启动失败，请检查错误信息
    echo.
    pause
    exit /b 1
)

echo.
echo 按任意键退出...
pause >nul
