# 智慧党建系统 (Smart Party Building System)

[![Python Version](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask Version](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Test Coverage](https://img.shields.io/badge/Coverage-100%25-brightgreen.svg)](tests/)

> 河套学院数学与计算机科学系智慧党建管理平台

## 目录

- [项目概述](#项目概述)
- [功能特性](#功能特性)
- [技术架构](#技术架构)
- [系统要求](#系统要求)
- [快速开始](#快速开始)
- [安装部署](#安装部署)
- [使用指南](#使用指南)
- [API文档](#api文档)
- [测试说明](#测试说明)
- [项目结构](#项目结构)
- [配置说明](#配置说明)
- [常见问题](#常见问题)
- [贡献指南](#贡献指南)
- [版本历史](#版本历史)
- [许可证](#许可证)

## 项目概述

智慧党建系统是为河套学院数学与计算机科学系量身打造的现代化党建管理平台。系统采用先进的Web技术，提供党员管理、组织生活、学习教育、党费管理等核心功能，助力基层党组织实现数字化、智能化管理。

### 设计理念

- **简洁高效**: 直观的用户界面，减少操作复杂度
- **数据驱动**: 可视化统计分析，辅助科学决策
- **安全可靠**: 完善的权限控制，保障数据安全
- **响应式设计**: 适配各种终端设备

## 功能特性

### 核心功能模块

#### 1. 党员管理 👥
- 党员信息登记与维护
- 党员档案管理
- 党员分类统计（正式党员/预备党员/入党积极分子）
- 党员转正提醒
- 批量导入导出

#### 2. 党支部管理 🏛️
- 支部信息管理
- 组织架构维护
- 支部成员分配
- 支部活动统计

#### 3. 党费管理 💰
- 党费缴纳记录
- 缴费状态追踪
- 欠费提醒功能
- 年度统计报表

#### 4. 学习教育 📚
- 学习资料管理
- 在线学习记录
- 学习进度追踪
- 学习积分统计

#### 5. 组织生活 📅
- 三会一课管理
- 会议记录归档
- 活动组织安排
- 参与情况统计

#### 6. 新闻公告 📢
- 新闻发布管理
- 公告通知推送
- 内容分类管理
- 置顶与排序

#### 7. 数据统计 📊
- 党员结构分析
- 党费缴纳统计
- 学习情况分析
- 活动参与统计
- 可视化图表展示

### 系统特性

- ✅ 响应式设计，支持PC和移动端
- ✅ 中文本地化界面
- ✅ 角色权限管理
- ✅ 操作日志记录
- ✅ 数据导出功能
- ✅ 现代化UI设计

## 技术架构

### 后端技术栈

| 技术 | 版本 | 说明 |
|------|------|------|
| Python | 3.8+ | 编程语言 |
| Flask | 3.0.0 | Web框架 |
| Flask-SQLAlchemy | 3.1.1 | ORM框架 |
| Flask-Login | 0.6.3 | 用户认证 |
| Flask-WTF | 1.2.1 | 表单处理 |
| SQLite | 3.x | 数据库 |

### 前端技术栈

| 技术 | 说明 |
|------|------|
| HTML5 | 页面结构 |
| CSS3 | 样式设计（含动画） |
| JavaScript | 交互逻辑 |
| Chart.js | 图表可视化 |
| Font Awesome | 图标库 |

### 架构图

```
┌─────────────────────────────────────────────────────────────┐
│                        客户端层                              │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   PC浏览器   │  │  移动端浏览器 │  │   平板设备   │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                        表示层                                │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              Jinja2 模板引擎                          │   │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐   │   │
│  │  │  HTML   │ │   CSS   │ │   JS    │ │  图标   │    │   │
│  │  └─────────┘ └─────────┘ └─────────┘ └─────────┘   │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                        业务层                                │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                 Flask 应用核心                         │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐     │  │
│  │  │   路由控制   │  │  业务逻辑   │  │  工具函数   │     │  │
│  │  └────────────┘  └────────────┘  └────────────┘     │  │
│  │  ┌────────────┐  ┌────────────┐                     │  │
│  │  │  用户认证   │  │  权限管理   │                     │  │
│  │  └────────────┘  └────────────┘                     │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                        数据层                                │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              SQLAlchemy ORM                           │  │
│  │  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐   │  │
│  │  │User │ │Party│ │Party│ │Party│ │News │ │Learn│   │  │
│  │  │     │ │Memb.│ │Bran.│ │Fee  │ │     │ │Mat. │   │  │
│  │  └─────┘ └─────┘ └─────┘ └─────┘ └─────┘ └─────┘   │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                   SQLite 数据库                       │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## 系统要求

### 运行环境

- **操作系统**: Windows 10+, macOS 10.14+, Linux (Ubuntu 18.04+)
- **Python**: 3.8 或更高版本
- **内存**: 最低 512MB，推荐 1GB+
- **存储**: 最低 100MB 可用空间

### 浏览器支持

| 浏览器 | 最低版本 |
|--------|----------|
| Chrome | 80+ |
| Firefox | 75+ |
| Safari | 13+ |
| Edge | 80+ |

## 快速开始

### 一键启动（推荐）

```bash
# 克隆项目
git clone https://github.com/your-repo/Smart-Party-Building.git
cd Smart-Party-Building

# 创建虚拟环境并安装依赖
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 初始化数据库并启动
python app.py
```

启动后访问 http://localhost:5000 即可使用系统。

### 默认管理员账户

- **用户名**: admin
- **密码**: admin123

> ⚠️ 首次登录后请立即修改默认密码！

## 安装部署

### 开发环境部署

#### 1. 环境准备

```bash
# 检查 Python 版本
python --version  # 需要 3.8+

# 创建项目目录
mkdir smart-party-building && cd smart-party-building
```

#### 2. 获取源码

```bash
# 使用 Git 克隆
git clone https://github.com/your-repo/Smart-Party-Building.git .

# 或下载 ZIP 包解压
```

#### 3. 创建虚拟环境

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Linux/macOS:
source venv/bin/activate

# Windows:
venv\Scripts\activate
```

#### 4. 安装依赖

```bash
pip install -r requirements.txt
```

#### 5. 配置环境变量（可选）

创建 `.env` 文件：

```env
SECRET_KEY=your-super-secret-key-change-this
DATABASE_URL=sqlite:///party_building.db
FLASK_DEBUG=true
```

#### 6. 初始化数据库

```bash
python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"
```

#### 7. 启动应用

```bash
python app.py
```

### 生产环境部署

#### 使用 Gunicorn + Nginx

##### 1. 安装生产依赖

```bash
pip install gunicorn
```

##### 2. 创建 Gunicorn 配置

创建 `gunicorn.conf.py`:

```python
bind = "127.0.0.1:8000"
workers = 4
worker_class = "sync"
timeout = 120
keepalive = 5
errorlog = "/var/log/gunicorn/error.log"
accesslog = "/var/log/gunicorn/access.log"
loglevel = "info"
```

##### 3. 配置 Nginx

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

    location /static {
        alias /path/to/Smart-Party-Building/static;
        expires 30d;
    }
}
```

##### 4. 创建 Systemd 服务

创建 `/etc/systemd/system/party-building.service`:

```ini
[Unit]
Description=Smart Party Building Application
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/Smart-Party-Building
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/gunicorn -c gunicorn.conf.py "app:create_app()"
Restart=always

[Install]
WantedBy=multi-user.target
```

##### 5. 启动服务

```bash
sudo systemctl daemon-reload
sudo systemctl start party-building
sudo systemctl enable party-building
```

#### 使用 Docker 部署

创建 `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLASK_APP=app.py
ENV FLASK_ENV=production

EXPOSE 5000

CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:create_app()"]
```

构建并运行:

```bash
docker build -t smart-party-building .
docker run -d -p 5000:5000 smart-party-building
```

## 使用指南

### 首次使用

1. **登录系统**: 使用默认管理员账户登录
2. **修改密码**: 首次登录后立即修改默认密码
3. **创建支部**: 在"支部管理"中创建党支部
4. **添加党员**: 在"党员管理"中录入党员信息
5. **开始使用**: 探索各功能模块

### 功能导航

#### 仪表盘
- 系统首页，展示关键统计数据
- 快速入口，便捷访问常用功能
- 最新动态，实时掌握组织动向

#### 党员管理
```
路径: 侧边栏 → 党员管理

功能:
├── 党员列表 - 查看所有党员
├── 添加党员 - 新增党员信息
├── 编辑党员 - 修改党员资料
├── 删除党员 - 移除党员记录
└── 搜索筛选 - 按条件查找
```

#### 支部管理
```
路径: 侧边栏 → 支部管理

功能:
├── 支部列表 - 查看所有支部
├── 创建支部 - 新建党支部
├── 支部详情 - 查看支部信息
└── 成员管理 - 管理支部党员
```

#### 党费管理
```
路径: 侧边栏 → 党费管理

功能:
├── 缴费记录 - 查看缴费历史
├── 添加记录 - 录入缴费信息
├── 缴费统计 - 查看统计报表
└── 欠费提醒 - 查看欠费名单
```

#### 学习教育
```
路径: 侧边栏 → 学习中心

功能:
├── 学习资料 - 浏览学习内容
├── 上传资料 - 添加学习材料
├── 学习记录 - 查看学习进度
└── 学习统计 - 分析学习情况
```

#### 会议活动
```
路径: 侧边栏 → 会议管理 / 活动管理

功能:
├── 会议列表 - 查看会议安排
├── 创建会议 - 安排新会议
├── 活动列表 - 查看活动安排
├── 创建活动 - 发布新活动
└── 参与管理 - 管理参与情况
```

### 操作技巧

1. **快捷搜索**: 使用搜索框快速定位信息
2. **批量操作**: 勾选多项进行批量处理
3. **数据导出**: 点击导出按钮下载数据
4. **响应式**: 支持在移动设备上使用

## API文档

### 认证

所有 API 请求需要先登录获取会话。

### 接口列表

#### 统计数据 API

##### 获取仪表盘数据
```http
GET /api/dashboard
```

**响应示例:**
```json
{
  "members": {
    "total": 150,
    "formal": 120,
    "probationary": 20,
    "activist": 10
  },
  "branches": 5,
  "activities": 25,
  "news": 100
}
```

##### 获取党员统计
```http
GET /api/statistics/members
```

**响应示例:**
```json
{
  "by_type": {
    "正式党员": 120,
    "预备党员": 20,
    "入党积极分子": 10
  },
  "by_branch": {
    "第一支部": 50,
    "第二支部": 45,
    "第三支部": 55
  }
}
```

##### 获取党费统计
```http
GET /api/statistics/fees
```

**响应示例:**
```json
{
  "total_collected": 15000.00,
  "this_month": 1200.00,
  "paid_count": 145,
  "unpaid_count": 5
}
```

#### 数据管理 API

##### 获取党员列表
```http
GET /members
```

**参数:**
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 |
| per_page | int | 每页数量 |
| branch_id | int | 支部ID筛选 |

##### 创建党员
```http
POST /members/add
```

**请求体:**
```json
{
  "name": "张三",
  "member_type": "正式党员",
  "join_date": "2020-07-01",
  "branch_id": 1,
  "phone": "13800138000",
  "email": "zhangsan@example.com"
}
```

##### 更新党员
```http
POST /members/<id>/edit
```

##### 删除党员
```http
POST /members/<id>/delete
```

### 错误码

| 状态码 | 说明 |
|--------|------|
| 200 | 成功 |
| 400 | 请求参数错误 |
| 401 | 未授权，需要登录 |
| 403 | 禁止访问，权限不足 |
| 404 | 资源不存在 |
| 500 | 服务器内部错误 |

## 测试说明

### 运行测试

```bash
# 运行所有测试
pytest

# 运行测试并显示覆盖率
pytest --cov=app --cov-report=html

# 运行特定测试文件
pytest tests/test_models.py

# 运行特定测试类
pytest tests/test_models.py::TestUserModel

# 运行特定测试方法
pytest tests/test_models.py::TestUserModel::test_password_hashing
```

### 测试结构

```
tests/
├── conftest.py          # 测试配置和fixtures
├── test_app.py          # 应用初始化测试
├── test_models.py       # 数据模型测试
└── test_routes.py       # 路由和视图测试
```

### 测试覆盖

| 模块 | 覆盖率 |
|------|--------|
| app/__init__.py | 100% |
| app/models.py | 100% |
| app/routes.py | 100% |
| app/utils.py | 100% |
| **总计** | **100%** |

### 代码质量检查

```bash
# 运行 flake8 检查
flake8 app/

# 运行完整的质量检查
flake8 app/ tests/
```

## 项目结构

```
Smart-Party-Building/
├── app/                          # 应用主目录
│   ├── __init__.py              # 应用工厂
│   ├── models.py                # 数据模型
│   ├── routes.py                # 路由定义
│   └── utils.py                 # 工具函数
├── static/                       # 静态资源
│   ├── css/
│   │   └── style.css            # 样式文件
│   └── js/
│       └── main.js              # JavaScript
├── templates/                    # HTML模板
│   ├── base.html                # 基础模板
│   ├── index.html               # 首页
│   ├── login.html               # 登录页
│   ├── dashboard.html           # 仪表盘
│   ├── members/                 # 党员相关模板
│   ├── branches/                # 支部相关模板
│   ├── fees/                    # 党费相关模板
│   ├── news/                    # 新闻相关模板
│   ├── learning/                # 学习相关模板
│   ├── meetings/                # 会议相关模板
│   └── activities/              # 活动相关模板
├── tests/                        # 测试目录
│   ├── conftest.py              # 测试配置
│   ├── test_app.py              # 应用测试
│   ├── test_models.py           # 模型测试
│   └── test_routes.py           # 路由测试
├── app.py                        # 入口文件
├── config.py                     # 配置文件
├── requirements.txt              # 依赖清单
├── pytest.ini                    # pytest配置
├── setup.cfg                     # 项目配置
└── README.md                     # 项目文档
```

## 配置说明

### 配置文件 (config.py)

```python
class Config:
    # 应用名称
    APP_NAME = '智慧党建'

    # 部门名称
    DEPARTMENT_NAME = '河套学院数学与计算机科学系'

    # 安全密钥（生产环境请修改）
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key'

    # 数据库配置
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///party_building.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

### 环境变量

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| SECRET_KEY | 应用密钥 | 随机生成 |
| DATABASE_URL | 数据库连接 | sqlite:///party_building.db |
| FLASK_DEBUG | 调试模式 | False |

## 常见问题

### Q: 无法启动应用？

**A:** 请检查以下项目：
1. Python 版本是否 >= 3.8
2. 是否已激活虚拟环境
3. 是否已安装所有依赖
4. 端口 5000 是否被占用

```bash
# 检查端口占用
lsof -i :5000  # Linux/macOS
netstat -ano | findstr :5000  # Windows
```

### Q: 数据库初始化失败？

**A:** 尝试以下步骤：
1. 删除现有数据库文件
2. 重新运行初始化命令

```bash
rm -f party_building.db
python app.py
```

### Q: 忘记管理员密码？

**A:** 使用以下脚本重置：

```python
from app import create_app, db
from app.models import User

app = create_app()
with app.app_context():
    admin = User.query.filter_by(username='admin').first()
    if admin:
        admin.set_password('new_password')
        db.session.commit()
        print("密码已重置")
```

### Q: 如何备份数据？

**A:** SQLite 数据库备份：

```bash
# 备份
cp party_building.db party_building_backup_$(date +%Y%m%d).db

# 恢复
cp party_building_backup_20240101.db party_building.db
```

### Q: 如何升级系统？

**A:**
1. 备份数据库
2. 拉取最新代码
3. 更新依赖
4. 运行数据库迁移（如有）

```bash
# 备份
cp party_building.db backup.db

# 更新
git pull origin main
pip install -r requirements.txt

# 重启服务
sudo systemctl restart party-building
```

## 贡献指南

### 如何贡献

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

### 代码规范

- 遵循 PEP 8 编码规范
- 使用有意义的变量和函数名
- 添加必要的注释和文档
- 编写单元测试

### 提交信息规范

```
类型: 简短描述

详细描述（可选）

关联Issue（可选）
```

类型包括：
- `feat`: 新功能
- `fix`: 修复Bug
- `docs`: 文档更新
- `style`: 代码格式
- `refactor`: 重构
- `test`: 测试相关
- `chore`: 构建/工具

## 版本历史

### v1.0.0 (2024-01)
- 初始版本发布
- 实现核心功能模块
- 完成基础UI设计
- 100%测试覆盖率

## 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 联系方式

- **项目维护**: 河套学院数学与计算机科学系
- **问题反馈**: 请在 GitHub Issues 中提交

---

<p align="center">
  <strong>智慧党建系统</strong><br>
  河套学院数学与计算机科学系<br>
  © 2024 All Rights Reserved
</p>
