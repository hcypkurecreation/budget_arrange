import sys
import os
import subprocess
from pathlib import Path

# 确保我们在正确的目录下
base_dir = Path(__file__).parent
os.chdir(base_dir)

# 先安装PyInstaller和依赖
print("正在安装必要的依赖...")
subprocess.run([
    sys.executable, "-m", "pip", "install", 
    "pyinstaller>=5.0.0",
    "streamlit>=1.0.0",
    "numpy>=1.20.0"
], check=True)

# 创建临时的Streamlit启动脚本
start_script = base_dir / "run_streamlit.py"
with open(start_script, "w", encoding="utf-8") as f:
    f.write("""
import sys
import os
import importlib
import importlib.util
import importlib.metadata
import streamlit.web.bootstrap

# 解决importlib.metadata的问题
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    # 设置Streamlit配置
    os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
    os.environ["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"
    
    # 找到主应用文件
    app_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "budget_calculator_app.py")
    
    # 启动Streamlit应用 - 使用subprocess方式，避免版本兼容性问题
    import subprocess
    import sys
    
    # 使用subprocess运行Streamlit命令
    # 设置环境变量确保中文正常显示
    env = os.environ.copy()
    env['PYTHONIOENCODING'] = 'utf-8'
    env['LC_ALL'] = 'zh_CN.UTF-8'
    
    # 启动Streamlit服务，确保界面能够正确显示
    # 移除headless参数，添加浏览器参数
    process = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", app_path, 
         "--server.headless=false", 
         "--browser.gatherUsageStats=false",
         "--server.runOnSave=false","--server.enableCORS=true", "--server.enableXsrfProtection=false", 
        "--global.developmentMode=false", "--client.toolbarMode=minimal"],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        creationflags=subprocess.CREATE_NEW_CONSOLE  # 创建新控制台窗口
    )
    
    # 输出Streamlit的日志
    while True:
        output = process.stdout.readline()
        if output == '' and process.poll() is not None:
            break
        if output:
            print(output.strip())
    
    # 获取退出码
    rc = process.poll()
    sys.exit(rc)
""")

# 准备打包命令
print("正在准备打包应用...")

# 创建一个更简单可靠的打包命令，专注于使用collect-data和hidden-import
cmd = [
    sys.executable,
    "-m", "PyInstaller",
    "--name", "预算计算器",
    "--windowed",  # 不显示控制台窗口
    "--onefile",    # 打包成单个文件
    "--noupx",  # 禁用UPX压缩，解决内存分配问题
    "--add-data", f"{base_dir / 'budget_calculator_app.py'};.",
    "--add-data", f"{base_dir / 'material_fee_calculate.py'};.",
    "--add-data", f"{base_dir / 'labor_budget_calculate.py'};.",
    "--add-data", f"{base_dir / 'expert_budget_calculate.py'};.",
    "--add-data", f"{base_dir / 'publication_budget_calculate.py'};.",
    "--add-data", f"{base_dir / 'fuel_budget_calculate.py'};.",
    "--add-data", f"{base_dir / 'administrative_fee_calculate.py'};.",
    "--add-data", f"{base_dir / 'example_materials_config.json'};.",
    "--hidden-import", "streamlit",
    "--hidden-import", "numpy",
    "--hidden-import", "pandas",
    "--hidden-import", "json",
    "--hidden-import", "importlib.metadata",
    "--hidden-import", "streamlit.web",
    "--hidden-import", "streamlit.runtime",
    "--hidden-import", "streamlit.elements",
    "--hidden-import", "asyncio",  # 显式导入asyncio模块
    "--hidden-import", "tornado",  # 显式导入tornado模块
    "--hidden-import", "jinja2",  # 显式导入jinja2模块
    "--collect-all", "streamlit",  # 收集streamlit的所有数据和模块
    "--collect-data", "numpy",
    "--collect-data", "pandas",
    "--icon", "NONE",  # 如果有图标文件，可以替换为图标路径
    str(start_script)
]

# 执行打包命令
print("正在打包应用，请稍候...")
subprocess.run(cmd, check=True)

# 清理临时文件
if start_script.exists():
    os.remove(start_script)

print("\n打包完成！")
print(f"可执行文件位于: {base_dir / 'dist' / '预算计算器.exe'}")
print("注意：第一次运行可能会较慢，因为需要解压资源。")