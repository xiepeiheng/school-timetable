# 后端说明（Django）

## 技术栈与结构

- Django 5 + DRF + SimpleJWT + SQLite
- `config/`：settings、urls、wsgi
- `authentication/`：JWT 登录/刷新/用户
- `common/`：统一响应、异常、分页、枚举
- `timetable/`：
  - `models.py`：核心模型
  - `services.py`：跨表/批量业务
  - `serializers.py`：按 action 分离
  - `views.py`：ViewSet/action
  - `exporting.py`：教师个人课表 + 绩效汇总 xlsx
  - `tests.py`：后端测试
  - `migrations/`：数据库迁移

## 编码约定

- 跨多表的写操作放在 `services.py`，ViewSet 显式调用，不用信号。
- 查询优化（`select_related` / `prefetch_related`）优先放在 `get_queryset` 或服务层。
- 统一响应格式为 `{success, code, message, data}`，错误抛 `BusinessException` / `NotFound`。
- 不直接改已应用过的迁移；模型变更一律新增迁移。
- 当前迁移基线：`0008_timeslot_coefficient`；迁移编号会变化，以 `docs/交接说明.md` 为准。

## 当前模型要点

- `ReportGroup`：只有 `正课 / 自习` 两类。
- `TimeSlot.coefficient`：节次固有系数（0.5 / 1.0 / 1.2）。
- `Subject.is_main`：区分正科/副科。
- `SchoolClass.is_key_class`：2601/2602 为凌云班。
- `SchoolClass.is_active=False` 后为只读：日常排课工具不再生成、修改或删除该班课程；历史记录保留。
- `Teacher.is_cross_grade`：跨年级教师 1.2。
- `Teacher.full_load_score`：每周满课系数 12 或 14，允许 0（全部课时按超额计算）。
- 已无 `TimeSlot.weight` 和 `CourseSession.weight`。

## 导出约定

- 只保留 `GET /api/export/teacher-sheets/?start=YYYY-MM-DD&end=YYYY-MM-DD&weeks=<正整数>`。
- `weeks` 必填，阈值 = `weeks × teacher.full_load_score`。
- 教师页签：每日课表、任课统计、系数明细（节次×班级×学科×类别×日类型）、绩效结果。
- 第一个页签为 `教师绩效汇总`，列为前四列系数绩效、超代绩效、总绩效；超代绩效 = 总绩效 - 前四列，总绩效引用教师页签最终绩效，不是前几列相加。
- 第二个页签为 `领导用绩效`：列同主表，周一至周五正课绩效封顶为 `周数 × teacher.full_load_score`，超出部分计入超代绩效，总绩效引用主表。
- 没有按周工作量表，也没有月度课时导出。

## 常用命令

```bash
cd backend
./.venv/bin/python manage.py migrate
./.venv/bin/python manage.py test timetable
./.venv/bin/python manage.py makemigrations --check --dry-run
```

## 修改后

- 跑后端测试；若改了导出，检查实际生成的 xlsx。
- 模型/迁移/导出结构变化后，**主动提醒用户更新 `docs/设计文档.md`、`docs/运行说明.md`、`docs/交接说明.md`、根 `AGENTS.md`**。
- 部署前备份数据库，不要读取或输出 `.env.production` / `school-timetable.env` 的真实值。
