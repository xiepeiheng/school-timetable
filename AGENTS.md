# school_timetable 项目说明

## 开始前

- 先读 `docs/设计文档.md`、`docs/运行说明.md`、`docs/交接说明.md`。
- 后端细节读 `backend/AGENTS.md`，前端细节读 `frontend/AGENTS.md`。
- 需求、数据口径、导出结构有疑问时先问，不要直接改模型、迁移或导出结构。

## 技术栈

- 后端：Django 5 + Django REST Framework + SimpleJWT + SQLite
- 前端：Vue 3 + TypeScript + Vite + Naive UI
- 项目结构：
  - `backend/` Django API
  - `frontend/` Vue 前端
  - `docs/` 设计、运行、交接文档
  - `deploy/` systemd 服务文件
  - `deploy.sh` 服务器部署脚本

## 不可破坏的业务边界

1. 系统只负责排课；绩效系数只体现在“教师个人课表”导出中。
2. 课时核算/月度导出已取消，只保留教师个人课表导出。
3. 已删除 `TimeSlot.weight` 和 `CourseSession.weight`，不保留权重历史。
4. `ReportGroup` 只保留“正课/自习”两类，不再有 `coefficient` 字段。
5. 节次固有系数存放在 `TimeSlot.coefficient`：
   - 早读、晚一、晚二、晚三：0.5
   - 一、二、三、五、六、七：1.0
   - 四、八：1.2
6. `Subject.is_main`：语数英政史地物化生为正科；音乐、体育、美术、舞蹈为副科。
7. `SchoolClass.is_key_class`：2601、2602 为凌云班；凌云班的正科无论早读、正课、自习都乘 1.1。
8. `Teacher.is_cross_grade`：跨年级教师所有课时乘 1.2；当前为陈海燕。
9. `Teacher.full_load_score`：每周满课阈值；普通学科 12，音体美舞 14。
10. 导出必须输入正整数“周数”，再选起止日期：
    - 满课阈值 = 周数 × 教师每周满课系数
    - 最终绩效 = min(总系数, 总阈值) + max(0, 总系数 - 总阈值) × 1.5
    - 日期范围与周数不匹配由用户自行负责，不做校验。
11. `教师绩效汇总` 的列为：
    任教科目、姓名、周一至周五正课绩效、周一至周五自习绩效、周六日正课绩效、周六日自习绩效、总绩效。
    - 第 3～6 列是含全部系数但不含超额的系数绩效；
    - 第 7 列是区间最终绩效，包含超额，不是第 3～6 列相加。
12. 教师页签包含每日课表、任课统计、系数明细、绩效结果、标注说明；
    系数明细按“节次 × 班级 × 学科 × 类别 × 日类型”汇总；
    已删除按周工作量表和系数明细中的周次列。
13. 每个启用班级最后有一个“班级-xxx”页签，格子为“学科 - 教师”。
14. 系数显示保留三位小数。
15. `SchoolClass.is_active=False` 后为只读：日常排课工具不再生成、修改或删除该班课程；历史记录保留，可查询/导出。日常排课和清空工具只含启用班级。

## 常用命令

```bash
# 后端测试
cd backend && ./.venv/bin/python manage.py test timetable

# 前端类型检查 + 构建
cd frontend && npm run build

# 服务器部署（在服务器上执行）
cd /opt/zhangyahan/school-timetable && ./deploy.sh
```

## 修改流程

1. 先探查代码和文档，说明方案；涉及模型/迁移/导出结构时先确认。
2. 修改后必须运行后端测试和前端构建。
3. 新增或修改模型字段时：
   - 新增迁移，不修改已应用的迁移；
   - 运行 `manage.py makemigrations --check --dry-run`；
   - 部署前备份数据库。
4. 生产部署只在用户明确要求时执行；部署前停服务、备份数据库，部署后检查 systemd、HTTP 和迁移状态。

## 文档同步（强制）

**每次完成代码、模型、迁移、导出结构、部署或服务器状态变更后，必须主动提醒用户更新相关文档，并检查以下内容是否过时：**

- `docs/交接说明.md`：最新提交、迁移编号、服务器状态、数据量、待办事项
- `docs/设计文档.md`：模型字段、业务规则、导出结构
- `docs/运行说明.md`：操作步骤、部署说明、页面行为
- `AGENTS.md` / `backend/AGENTS.md` / `frontend/AGENTS.md`：命令、约定、不可破坏的规则

尤其是迁移编号（如 `0008`）、字段名、导出列、服务器路径和最新提交，不能长期停留在旧版本。若用户未更新文档，不要声称文档已经同步。

## 安全

- 不要读取或输出 `school-timetable.env`、`.env.production` 等文件中的真实密钥。
- 不要将 API Key、JWT 密钥、数据库密码写入代码、文档或提交记录。
- 服务器数据库备份放在 `/opt/zhangyahan/backups`。
