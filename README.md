# 高一（1）部排课系统

Django + DRF 后端与 Vue 3 前端组成的排课系统。系统负责班级/教师/模板/实际课程记录管理；绩效系数不参与排课，只在“教师个人课表”导出中计算。

## 本地启动

### 后端

```bash
cd backend
uv sync
./.venv/bin/python manage.py migrate
./.venv/bin/python manage.py runserver 127.0.0.1:8001
```

也可以直接使用已有的 `.venv`：

```bash
cd backend
./.venv/bin/python manage.py migrate
./.venv/bin/python manage.py runserver 127.0.0.1:8001
```

API 文档：<http://127.0.0.1:8001/api/docs/>

### 前端

```bash
cd frontend
npm install
npm run dev
```

开发地址：<http://localhost:5273>，`/api` 会代理到后端 8001。

## 验证

```bash
cd backend && ./.venv/bin/python manage.py test timetable
cd frontend && npm run build
```

## 文档

- [`docs/设计文档.md`](docs/设计文档.md)：业务规则、模型、接口与导出设计
- [`docs/运行说明.md`](docs/运行说明.md)：本地运行、页面说明、服务器部署
- [`docs/交接说明.md`](docs/交接说明.md)：当前代码/服务器/数据库状态与最近变更
- [`AGENTS.md`](AGENTS.md)：给 AI 助手的仓库级规则
- [`backend/AGENTS.md`](backend/AGENTS.md)、[`frontend/AGENTS.md`](frontend/AGENTS.md)：前后端专项约定

## 部署

服务器部署使用根目录 `deploy.sh`：

```bash
cd /opt/zhangyahan/school-timetable
./deploy.sh
```

部署前请确认已备份数据库，并阅读 `docs/运行说明.md` 和 `docs/交接说明.md`。
