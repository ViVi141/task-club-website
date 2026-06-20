# TASK 军事模拟俱乐部官网

Arma3 军事模拟俱乐部官网，基于 Django + django-machina。

## 功能模块

- **首页** — 俱乐部介绍、数据概览、近期活动
- **人员管理** — 成员花名册、军衔体系、分队管理、活动战报
- **论坛** — 基于 django-machina 的完整论坛系统
- **管理后台** — Django Admin，完善的 RBAC 权限体系

## 快速启动（开发）

```bash
# 1. 创建虚拟环境
python -m venv venv
source venv/bin/activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置环境变量（复制示例文件）
cp .env.example .env
# 编辑 .env 中的数据库配置

# 4. 初始化
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## 部署（Docker）

```bash
# 1. 配置环境变量
cp .env.example .env
# 编辑 .env 中的 DJANGO_SECRET_KEY 和数据库密码

# 2. 启动
docker compose up -d

# 3. 创建管理员
docker compose exec web python manage.py createsuperuser
```

## 技术栈

- **后端**: Django 5.0 + django-machina 1.3
- **数据库**: PostgreSQL 15
- **前端**: Bootstrap 5 + FontAwesome 6
- **部署**: Docker Compose + Nginx + Gunicorn
