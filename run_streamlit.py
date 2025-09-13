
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
