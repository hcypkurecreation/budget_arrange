@echo off
chcp 65001 >nul
title 预算计算器诊断工具

echo ================================================
echo 🔧 预算计算器诊断工具
echo Diagnostic Tool for Budget Calculator
echo ================================================
echo.

echo 📋 系统信息:
echo 操作系统: %OS%
echo 用户: %USERNAME%
echo 当前目录: %CD%
echo.

echo 🐍 Python环境检查:
python --version
if %errorlevel% neq 0 (
    echo ❌ Python未安装或未添加到PATH
    echo 解决方案: 安装Python并添加到系统PATH
    goto :end
) else (
    echo ✅ Python环境正常
)

echo.
echo 📦 依赖包检查:
python -c "import streamlit; print('✅ Streamlit:', streamlit.__version__)" 2>nul
if %errorlevel% neq 0 (
    echo ❌ Streamlit未安装
    echo 解决方案: pip install streamlit
) else (
    echo ✅ Streamlit已安装
)

python -c "import pandas; print('✅ Pandas:', pandas.__version__)" 2>nul
if %errorlevel% neq 0 (
    echo ❌ Pandas未安装
    echo 解决方案: pip install pandas
) else (
    echo ✅ Pandas已安装
)

python -c "import numpy; print('✅ NumPy:', numpy.__version__)" 2>nul
if %errorlevel% neq 0 (
    echo ❌ NumPy未安装
    echo 解决方案: pip install numpy
) else (
    echo ✅ NumPy已安装
)

echo.
echo 📁 文件检查:
if exist "budget_calculator_app.py" (
    echo ✅ budget_calculator_app.py 存在
) else (
    echo ❌ budget_calculator_app.py 不存在
)

if exist "material_fee_calculate.py" (
    echo ✅ material_fee_calculate.py 存在
) else (
    echo ❌ material_fee_calculate.py 不存在
)

if exist "labor_budget_calculate.py" (
    echo ✅ labor_budget_calculate.py 存在
) else (
    echo ❌ labor_budget_calculate.py 不存在
)

if exist "expert_budget_calculate.py" (
    echo ✅ expert_budget_calculate.py 存在
) else (
    echo ❌ expert_budget_calculate.py 不存在
)

if exist "publication_budget_calculate.py" (
    echo ✅ publication_budget_calculate.py 存在
) else (
    echo ❌ publication_budget_calculate.py 不存在
)

if exist "fuel_budget_calculate.py" (
    echo ✅ fuel_budget_calculate.py 存在
) else (
    echo ❌ fuel_budget_calculate.py 不存在
)

if exist "administrative_fee_calculate.py" (
    echo ✅ administrative_fee_calculate.py 存在
) else (
    echo ❌ administrative_fee_calculate.py 不存在
)

echo.
echo 🌐 网络端口检查:
netstat -an | findstr :8501
if %errorlevel% neq 0 (
    echo ✅ 端口8501可用
) else (
    echo ⚠️  端口8501可能被占用
)

echo.
echo 🔧 修复建议:
echo 1. 如果Python未安装: 访问 https://www.python.org/downloads/
echo 2. 如果依赖缺失: 运行 pip install -r requirements.txt
echo 3. 如果文件缺失: 确保所有.py文件在同一目录
echo 4. 如果端口被占用: 重启电脑或使用其他端口
echo.

:end
echo 诊断完成
pause
