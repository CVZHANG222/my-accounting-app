💰 简易全栈个人记账系统 (Accounting App)
这是一个从零到一开发的个人记账应用，包含完整的 FastAPI 后端、微信小程序前端 以及 Web 版演示页面。支持账单的增、删、改、查核心功能。

🌟 项目亮点
多端支持：一套后端接口，同时适配微信小程序和网页端。

轻量灵活：后端采用 FastAPI + SQLite，无需复杂配置，开箱即用。

真实联调：支持通过 Cpolar 内网穿透实现真机远程调试。

🛠️ 技术栈
后端 (Backend): Python, FastAPI, SQLAlchemy (ORM), SQLite

小程序 (Mini-program): 微信原生开发 (WXML, WXSS, JS)

网页 (Web): HTML5, CSS3, JavaScript (Fetch API)

部署/调试: Cpolar (内网穿透), Uvicorn

📂 项目结构
text
├── backend/                # 后端代码文件夹
│   ├── main.py             # FastAPI 主程序
│   └── requirements.txt    # Python 依赖清单
├── miniprogram/            # 微信小程序代码文件夹
│   ├── pages/              # 页面文件 (index)
│   ├── utils/              # 工具函数
│   ├── app.js              # 小程序入口文件
│   ├── app.json            # 小程序全局配置
│   └── app.wxss            # 小程序全局样式
│   └── ...
│    
└── README.md               # 项目说明文档
🚀 快速开始
1. 后端部署
进入 backend 目录：

bash
cd backend
安装依赖：

bash
pip install -r requirements.txt
启动服务：

bash
python main.py
服务默认运行在：http://127.0.0.1:8000

2. 小程序运行
使用 微信开发者工具 导入 miniprogram 文件夹。

在 pages/index/index.js 中修改 API_URL 为你的后端地址。

重要设置：在开发者工具右上角点击 详情 -> 本地设置 -> 勾选 不校验合法域名、web-view（业务域名）、TLS版本以及HTTPS证书。

3. Web 版预览
直接在浏览器中打开 web/index.html 即可通过网页进行记账管理。

📱 真机演示 (内网穿透)
若需让朋友在其他地方通过手机访问：

启动 Cpolar：

bash
cpolar http 8000
获取 HTTPS 地址：复制生成的 https://xxxx.cpolar.io 地址。

更新代码：将小程序代码中的 API_URL 替换为该 HTTPS 地址并上传为体验版。

手机端开启调试：在手机小程序中点击 ... -> 开发调试 -> 打开调试，即可绕过域名校验进行访问。

📸 功能截图

| 账单列表 | 新增记录 |
| :---: | :---: |
| ![界面展示](./screenshots/list.png) | ![编辑页](./screenshots/界面展示.png) |

| ![删除操作](./screenshots/delete.png) | ![编辑页](./screenshots/删除操作.png) |

| ![修改操作](./screenshots/update.png) | ![编辑页](./screenshots/修改操作.png) |


📄 开源协议
本项目采用 MIT License 协议。
