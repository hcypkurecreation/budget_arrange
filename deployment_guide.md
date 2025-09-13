# 预算计算器网页部署指南

## 方案1：Streamlit Cloud 免费部署（推荐）

### 步骤1：准备代码仓库
1. 将代码上传到GitHub仓库
2. 确保仓库是公开的（免费版要求）

### 步骤2：部署到Streamlit Cloud
1. 访问 [share.streamlit.io](https://share.streamlit.io)
2. 使用GitHub账号登录
3. 点击"New app"
4. 填写以下信息：
   - **Repository**: 你的GitHub仓库地址
   - **Branch**: main 或 master
   - **Main file path**: budget_calculator_app.py
   - **App URL**: 自定义你的应用URL（如：budget-calculator-app）

### 步骤3：配置环境
在仓库根目录创建 `.streamlit/config.toml` 文件：

```toml
[server]
headless = true
port = 8501
enableCORS = false
enableXsrfProtection = false

[browser]
gatherUsageStats = false
```

### 步骤4：部署
点击"Deploy!"按钮，等待部署完成。

## 方案2：本地部署

### 步骤1：安装依赖
```bash
pip install -r requirements.txt
```

### 步骤2：运行应用
```bash
streamlit run budget_calculator_app.py
```

### 步骤3：访问应用
打开浏览器访问：http://localhost:8501

## 方案3：Docker部署

### 步骤1：创建Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "budget_calculator_app.py", "--server.address", "0.0.0.0"]
```

### 步骤2：构建和运行
```bash
docker build -t budget-calculator .
docker run -p 8501:8501 budget-calculator
```

## 方案4：云服务器部署

### 使用阿里云/腾讯云/华为云等
1. 购买云服务器（最低配置即可）
2. 安装Python和依赖
3. 使用nginx反向代理
4. 配置SSL证书（可选）

## 功能特性

你的应用已经包含以下完整功能：

### 🏠 首页
- 美观的卡片式界面
- 功能导航
- 使用说明

### 📦 材料费计算
- 智能优化材料分配
- 支持导入导出材料配置
- 手动调整功能
- 实时预算计算

### 💼 劳务费计算
- 多目标优化（最大化预算使用、人数、博士后数量）
- 工作时间分配
- 外聘人员设置

### 👥 专家费计算
- 四场会议专家分配
- 平均分配算法

### 📄 出版费计算
- 反推计算页数和册数
- 单价区间枚举

### ⚡ 燃料/电费计算
- 服务器功耗计算
- 年度电费预算分配

### 🧳 行政/差旅费计算
- 会议费优化
- 差旅费智能分配
- 多城市差旅规划

## 使用建议

1. **推荐使用Streamlit Cloud**：免费、简单、稳定
2. **本地测试**：先本地运行确保功能正常
3. **数据安全**：敏感数据建议本地部署
4. **性能优化**：大量计算时可考虑添加缓存

## 注意事项

- 确保所有依赖模块文件都在同一目录
- 检查Python版本兼容性
- 测试所有功能模块
- 准备示例数据文件
