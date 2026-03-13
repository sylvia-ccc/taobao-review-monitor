# 淘宝差评监控 - 网页版

## 🌐 网页应用

基于 Flask 的淘宝差评监控网页应用，支持浏览器操作！

### 功能特性

- ➕ **添加商品** - 通过网页表单添加监控商品
- 📋 **商品列表** - 查看所有监控商品
- 🗑️ **删除商品** - 删除不需要的商品
- 🗑️ **清空数据** - 一键清空所有商品
- 🔍 **检查评论** - 查看商品评论（即将支持）
- 🎨 **现代化界面** - 渐变背景、卡片式布局、响应式设计

---

## 📦 安装

### 1. 克隆项目

```bash
cd /root/.openclaw/workspace/projects/review-view
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 安装 Chrome 浏览器（如需要）

```bash
# Ubuntu/Debian
sudo apt-get install -y chromium-browser
```

---

## 🚀 本地运行

### 启动应用

```bash
cd /root/.openclaw/workspace/projects/review-view
python3 app.py
```

### 访问网页

打开浏览器访问：

```
http://localhost:5000
```

---

## 🌍 部署到公网

### 方案 1：Render（推荐🌟）

Render 是一个免费的平台，支持 Python Web 应用！

#### 步骤：

1. **注册 Render 账号**
   - 访问：https://render.com
   - 使用 GitHub 账号登录

2. **创建新 Web Service**
   - 点击 "New +"
   - 选择 "Web Service"
   - 连接你的 GitHub 仓库

3. **配置部署**
   - **Build Command**: `pip install -r requirements.txt && python app.py`
   - **Start Command**: `python app.py`
   - **Runtime**: Python 3
   - **Branch**: main

4. **点击 "Deploy"**

5. **等待部署完成**
   - 通常需要 2-3 分钟
   - 部署成功后会获得一个公网 URL

#### 访问应用

部署成功后，你会得到一个类似这样的 URL：
```
https://your-app-name.onrender.com
```

---

### 方案 2：Railway

Railway 也是一个免费的部署平台！

#### 步骤：

1. **注册 Railway 账号**
   - 访问：https://railway.app
   - 使用 GitHub 账号登录

2. **新建项目**
   - 点击 "New Project"
   - 选择 "Deploy from GitHub repo"

3. **选择仓库**
   - 选择包含代码的 GitHub 仓库

4. **配置环境变量**
   - Railway 会自动检测 Python 项目
   - 确认使用 Python 3 运行时

5. **点击 "Deploy"**

6. **等待部署完成**
   - 通常需要 1-2 分钟
   - 部署成功后会获得一个公网 URL

#### 访问应用

部署成功后，你会得到一个类似这样的 URL：
```
https://your-app-name.up.railway.app
```

---

### 方案 3：Vercel（使用 Python）

Vercel 也支持 Python 部署！

#### 步骤：

1. **安装 Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **登录 Vercel**
   ```bash
   vercel login
   ```

3. **部署应用**
   ```bash
   cd /root/.openclaw/workspace/projects/review-view
   vercel
   ```

4. **按照提示配置**
   - 框架：Other
   - 构建命令：留空
   - 输出目录：留空
   - 安装命令：`pip install -r requirements.txt`
   - 启动命令：`python app.py`

5. **等待部署完成**
   - 通常需要 1-2 分钟

#### 访问应用

部署成功后，Vercel 会显示公网 URL：
```
https://your-app-name.vercel.app
```

---

## 📝 使用说明

### 1. 添加商品

在网页上填写：
- **商品名称**：例如 "iPhone 15 Pro"
- **商品 URL**：例如 "https://detail.tmall.com/item.htm?id=123456789"

点击"添加商品"按钮

### 2. 查看商品列表

页面会自动显示所有监控商品，包括：
- 商品名称
- 商品 URL
- 评论数量
- 最后检查时间

### 3. 删除商品

在商品卡片上点击"删除"按钮，确认后删除

### 4. 清空数据

点击"清空"按钮，确认后清空所有商品

### 5. 刷新列表

点击"刷新"按钮，重新加载商品列表

---

## 🔌 API 文档

### 1. 获取所有商品

**请求：**
```
GET /api/products
```

**响应：**
```json
{
  "success": true,
  "data": [
    {
      "name": "iPhone 15",
      "url": "https://detail.tmall.com/item.htm?id=123456789",
      "reviews_count": 0,
      "last_check": null
    }
  ]
}
```

### 2. 添加商品

**请求：**
```
POST /api/products
Content-Type: application/json

{
  "name": "iPhone 15",
  "url": "https://detail.tmall.com/item.htm?id=123456789"
}
```

**响应：**
```json
{
  "success": true,
  "message": "商品已添加: iPhone 15"
}
```

### 3. 删除商品

**请求：**
```
DELETE /api/products
Content-Type: application/json

{
  "url": "https://detail.tmall.com/item.htm?id=123456789"
}
```

**响应：**
```json
{
  "success": true,
  "message": "商品已删除"
}
```

### 4. 清空所有商品

**请求：**
```
POST /api/products/clear
```

**响应：**
```json
{
  "success": true,
  "message": "所有数据已清空"
}
```

### 5. 获取商品评论

**请求：**
```
GET /api/products/https://detail.tmall.com/item.htm?id=123456789/reviews
```

**响应：**
```json
{
  "success": true,
  "data": [
    {
      "id": "unique_id",
      "user": "用户名",
      "rating": 1,
      "content": "评论内容",
      "date": "2026-03-13",
      "is_negative": true,
      "notified": false
    }
  ]
}
```

### 6. 健康检查

**请求：**
```
GET /api/health
```

**响应：**
```json
{
  "status": "ok",
  "version": "2.0",
  "message": "淘宝差评监控 API 运行正常"
}
```

---

## 🎨 界面特性

### 设计亮点

- 🌈 **渐变背景** - 现代感十足的紫蓝色渐变
- 💎 **卡片式布局** - 清晰的商品卡片设计
- 🎨 **圆角阴影** - 柔和的现代风格
- 📱 **响应式设计** - 支持手机、平板、桌面
- 🎭 **交互反馈** - 按钮悬停效果、加载动画
- ✅ **成功提示** - 绿色成功消息提示
- � ❌ **错误提示** - 红色错误消息提示
- 🔄 **刷新按钮** - 重新加载商品列表

### 颜色方案

- **主色调**：#667eea（紫蓝色）
- **次色调**：#764ba2（深紫色）
- **成功色**：#155724（绿色）
- **错误色**：#721c24（红色）
- **背景色**：渐变（紫蓝色到深紫色）
- **文字色**：#333333（深灰色）

---

## 📊 数据存储

### 存储位置

所有数据保存在 `reviews.json` 文件中。

### 数据结构

```json
{
  "https://detail.tmall.com/item.htm?id=123456789": {
    "product_name": "iPhone 15",
    "product_url": "https://detail.tmall.com/item.htm?id=123456789",
    "reviews": [],
    "last_check": null
  }
}
```

---

## ⚙️ 配置

### 修改端口

编辑 `app.py` 最后一行：
```python
app.run(host='0.0.0.0', port=5000, debug=True)  # 修改端口号
```

### 修改数据文件

编辑 `data_manager.py`：
```python
DATA_FILE = "reviews.json"  # 修改文件名或路径
```

---

## 🚧 故障排除

### 问题 1：Flask 无法启动

**错误：**
```
ModuleNotFoundError: No module named 'flask'
```

**解决：**
```bash
pip install flask
```

### 问题 2：模板未找到

**错误：**
```
jinja2.exceptions.TemplateNotFound: index.html
```

**解决：**
确保 `templates` 目录在正确位置：
```
view-view/
├── app.py
├── requirements.txt
└── templates/
    └── index.html
```

### 问题 3：端口被占用

**错误：**
```
Address already in use
```

**解决：**
修改 `app.py` 中的端口号：
```python
app.run(host='0.0.0.0', port=5001, debug=True)  # 改为其他端口
```

### 问题 4：部署后无法访问

**可能原因：**
- 配置错误
- 依赖未安装
- 运行命令错误

**解决：**
查看部署平台的日志，检查错误信息

---

## 📈 未来计划

### v3.0（规划中）

- [ ] 评论检查功能（集成爬虫）
- [ ] 自动定时检查
- [ ] QQ 消息通知
- [ ] 用户认证系统
- [ ] 多平台支持
- [ ] 数据可视化
- [ ] 导出功能
- [ ] 搜索商品功能

---

## 📝 许可

MIT License

---

## 🤝 联系方式

- **GitHub**: https://github.com/sylvia-ccc
- **Email**: sylvia@example.com

---

## 🎉 总结

### 网页版特性

✅ **现代化界面** - 漂亮的渐变背景和卡片设计
✅ **完整 API** - RESTful API 接口
✅ **数据管理** - 添加、删除、清空功能
✅ **响应式设计** - 支持各种设备
✅ **易于部署** - 一键部署到公网

### 部署建议

🌟 **推荐使用 Render** - 免费、稳定、支持 Python

**立即部署到公网，让任何人都可访问你的应用！** 🚀
