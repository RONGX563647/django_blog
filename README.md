# Django Vue3 Blog

一个基于 Django + Vue3 的现代化个人博客系统。

## 项目结构

```
django-vue3-blog/
├── backend/          # Django 后端
│   ├── api/          # API 应用
│   ├── blog/         # 项目配置
│   ├── manage.py     # Django 管理脚本
│   └── requirements.txt
├── frontend/         # Vue3 前端
│   ├── src/
│   │   ├── api/      # API 请求
│   │   ├── views/    # 页面组件
│   │   ├── router/   # 路由配置
│   │   ├── utils/    # 工具函数
│   │   └── plugins/  # 插件
│   └── package.json
└── docs/             # 项目文档
```

## 快速开始

### 后端启动

```bash
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### 前端启动

```bash
cd frontend
npm install
npm run dev
```

### 访问地址

- 前端: http://localhost:3000
- 后端: http://localhost:8000

## 技术栈

- **前端**: Vue3 + Vite + Vue Router + Axios
- **后端**: Django + Django REST Framework
- **数据库**: SQLite (开发环境)
- **API**: RESTful API

## 文档

详细文档请查看 [docs](./docs/) 目录。