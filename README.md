# Django Blog Backend

一个基于 Django + Django REST Framework 的现代化个人博客系统后端API。

## 项目结构

```
django-vue3-blog/
├── backend/          # Django 后端
│   ├── api/          # API 应用
│   ├── blog/         # 项目配置
│   ├── manage.py     # Django 管理脚本
│   └── requirements.txt
└── docs/             # 项目文档
```

## 前端项目

前端项目独立仓库：[rongx-blog](https://github.com/yourusername/rongx-blog)

## 快速开始

### 后端启动

```bash
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### 访问地址

- 后端 API: http://localhost:8000
- Django Admin: http://localhost:8000/admin

## 技术栈

- **后端**: Django + Django REST Framework
- **数据库**: SQLite (开发环境)
- **API**: RESTful API

## 文档

详细文档请查看 [docs](./docs/) 目录。