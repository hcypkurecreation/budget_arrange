#!/usr/bin/env python3
"""
预算计算器网页应用启动脚本
Budget Calculator Web Application Launcher

使用方法：
1. 双击运行此文件
2. 或在命令行中运行：python start_app.py

功能：
- 自动检查依赖
- 启动Streamlit网页应用
- 自动打开浏览器
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def check_dependencies():
    """检查必要的依赖是否已安装"""
    required_packages = ['streamlit', 'pandas', 'numpy']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ 缺少以下依赖包: {', '.join(missing_packages)}")
        print("正在自动安装...")
        
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install"] + missing_packages)
            print("✅ 依赖安装完成")
        except subprocess.CalledProcessError:
            print("❌ 依赖安装失败，请手动运行：pip install -r requirements.txt")
            return False
    
    return True

def check_app_files():
    """检查应用文件是否存在"""
    app_file = Path("budget_calculator_app.py")
    if not app_file.exists():
        print("❌ 找不到 budget_calculator_app.py 文件")
        return False
    
    # 检查其他必要的计算模块
    required_modules = [
        "material_fee_calculate.py",
        "labor_budget_calculate.py", 
        "expert_budget_calculate.py",
        "publication_budget_calculate.py",
        "fuel_budget_calculate.py",
        "administrative_fee_calculate.py"
    ]
    
    missing_modules = []
    for module in required_modules:
        if not Path(module).exists():
            missing_modules.append(module)
    
    if missing_modules:
        print(f"⚠️  缺少以下模块文件: {', '.join(missing_modules)}")
        print("应用可能无法正常运行")
    
    return True

def start_streamlit_app():
    """启动Streamlit应用"""
    print("🚀 正在启动预算计算器网页应用...")
    
    # 设置环境变量
    env = os.environ.copy()
    env['PYTHONIOENCODING'] = 'utf-8'
    
    try:
        # 直接调用streamlit命令，不使用subprocess
        print("📱 应用启动后请访问: http://localhost:8501")
        print("🛑 按 Ctrl+C 停止应用")
        print("=" * 50)
        
        # 使用os.system直接运行命令
        cmd = f'"{sys.executable}" -m streamlit run budget_calculator_app.py --server.headless=false --browser.gatherUsageStats=false --server.runOnSave=true --server.enableCORS=true --server.enableXsrfProtection=false'
        
        # 自动打开浏览器
        try:
            webbrowser.open("http://localhost:8501")
            print("🌐 已自动打开浏览器")
        except Exception:
            print("⚠️  无法自动打开浏览器，请手动访问: http://localhost:8501")
        
        # 运行命令
        result = os.system(cmd)
        
        if result == 0:
            print("✅ 应用正常退出")
        else:
            print(f"⚠️  应用退出，代码: {result}")
            
    except Exception as e:
        print(f"❌ 启动失败: {str(e)}")
        return False
    
    return True

def main():
    """主函数"""
    print("=" * 50)
    print("💰 预算计算器网页应用")
    print("Budget Calculator Web Application")
    print("=" * 50)
    
    try:
        # 检查依赖
        print("🔍 检查依赖包...")
        if not check_dependencies():
            print("❌ 依赖检查失败")
            input("按回车键退出...")
            return False
        
        # 检查应用文件
        print("📁 检查应用文件...")
        if not check_app_files():
            print("❌ 文件检查失败")
            input("按回车键退出...")
            return False
        
        # 启动应用
        print("🚀 准备启动应用...")
        if not start_streamlit_app():
            print("❌ 应用启动失败")
            input("按回车键退出...")
            return False
            
        return True
        
    except Exception as e:
        print(f"❌ 发生未预期的错误: {str(e)}")
        print("请检查Python环境和文件权限")
        input("按回车键退出...")
        return False

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 再见！")
    except Exception as e:
        print(f"❌ 发生错误: {str(e)}")
        input("按回车键退出...")
