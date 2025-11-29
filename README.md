# 📋 試験監督バイト職位取得ツール

一个基于 Streamlit 的 Web 应用程序，用于自动获取和展示"試験監督 バイト"（考试监督兼职）职位信息。

## 📖 项目简介

本工具使用 **SerpApi Google Jobs API** 自动搜索并获取东京地区的"試験監督 バイト"职位信息，并通过友好的 Web 界面展示结果。你可以：

- 🔍 自动搜索最新的职位信息
- 📊 查看职位列表和详细信息
- 🔗 直接访问职位链接
- 📥 将数据导出为 CSV 文件

## ✨ 主要功能

1. **自动获取职位信息**：通过 SerpApi API 实时获取最新职位数据
2. **数据去重处理**：自动去除重复的职位信息
3. **友好的界面展示**：使用 Streamlit 构建的现代化 Web 界面
4. **数据导出**：支持将职位信息导出为 CSV 文件

## 🛠️ 技术栈

- **Python 3.x**：主要编程语言
- **Streamlit**：Web 应用框架
- **Pandas**：数据处理库
- **Requests**：HTTP 请求库
- **SerpApi**：职位搜索 API

## 📦 安装步骤

### 1. 克隆或下载项目

```bash
# 如果你使用 Git
git clone <项目地址>
cd test
```

### 2. 安装依赖

首先确保你已经安装了 Python 3.x，然后安装项目所需的依赖包：

```bash
pip install -r requirements.txt
```

这会安装以下依赖：
- `requests`：用于发送 HTTP 请求
- `pandas`：用于数据处理
- `streamlit`：用于构建 Web 界面

### 3. 配置 API 密钥（可选）

项目已经内置了一个默认的 API 密钥。如果你想使用自己的 SerpApi 密钥：

1. 在 SerpApi 官网注册并获取 API 密钥
2. 设置环境变量：

```bash
# macOS/Linux
export SERPAPI_KEY="你的API密钥"

# Windows
set SERPAPI_KEY=你的API密钥
```

或者直接修改 `app.py` 文件中的 `SERPAPI_KEY` 变量。

## 🚀 使用方法

### 启动应用

在项目目录下运行以下命令：

```bash
streamlit run app.py
```

应用会自动在浏览器中打开（通常是 `http://localhost:8501`）。

### 使用界面

1. **点击"取得开始"按钮**：开始获取职位信息
2. **等待数据加载**：系统会自动从 SerpApi 获取数据
3. **查看职位列表**：数据加载完成后，你可以看到：
   - 职位标题
   - 发布日期
   - 职位链接（可点击访问）
4. **下载数据**：点击"CSV ファイルとしてダウンロード"按钮，将数据保存为 CSV 文件

## 📁 项目结构

```
test/
├── app.py              # 主应用程序文件（Streamlit 界面）
├── utils.py            # 工具函数（API 调用、数据处理）
├── requirements.txt    # Python 依赖包列表
└── README.md          # 项目说明文档
```

### 文件说明

- **app.py**：包含 Streamlit Web 应用的主要逻辑，负责界面展示和用户交互
- **utils.py**：包含核心功能函数：
  - `fetch_jobs()`：从 SerpApi 获取职位数据
  - `normalize_jobs()`：标准化和去重处理职位数据
  - `extract_link()`：从职位数据中提取链接
- **requirements.txt**：列出项目所需的所有 Python 包及其版本

## 🔧 工作原理

1. **数据获取**：`utils.py` 中的 `fetch_jobs()` 函数向 SerpApi 发送请求，获取职位数据
2. **数据处理**：`normalize_jobs()` 函数对原始数据进行标准化处理，并去除重复项
3. **界面展示**：`app.py` 使用 Streamlit 创建 Web 界面，展示处理后的数据
4. **数据导出**：用户可以将数据导出为 CSV 格式

## 📝 注意事项

- 确保网络连接正常，以便访问 SerpApi API
- API 调用可能需要一些时间，请耐心等待
- 如果遇到错误，请检查 API 密钥是否正确设置

## 🤝 贡献

欢迎提交 Issue 或 Pull Request 来改进这个项目！

## 📄 许可证

本项目仅供学习和个人使用。

---

**祝你使用愉快！** 🎉

