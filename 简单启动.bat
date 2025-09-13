@echo off
chcp 65001 >nul
title 预算计算器网页应用 - 简单启动

echo ================================================
echo 💰 预算计算器网页应用
echo Budget Calculator Web Application  
echo ================================================
echo.

echo 🔍 检查Python环境...
python --version
if %errorlevel% neq 0 (
    echo ❌ Python未安装或未添加到PATH
    echo 请先安装Python: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo.
echo 🔍 检查依赖包...
python -c "import streamlit, pandas, numpy" 2>nul
if %errorlevel% neq 0 (
    echo ⚠️  缺少依赖包，正在安装...
    pip install streamlit pandas numpy
    if %errorlevel% neq 0 (
        echo ❌ 依赖安装失败
        pause
        exit /b 1
    )
)

echo.
echo 🚀 正在启动应用...
echo 📱 应用启动后请访问: http://localhost:8501
echo 🛑 按 Ctrl+C 停止应用
echo.

python -m streamlit run budget_calculator_app.py --server.headless=false --browser.gatherUsageStats=false

echo.
echo 应用已停止
pause
