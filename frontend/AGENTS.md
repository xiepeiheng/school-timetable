# 前端说明（Vue 3）

## 技术栈与结构

- Vue 3 + TypeScript + Vite + Naive UI
- `src/api/`：axios 实例、基础资料/课表 API、统一响应类型
- `src/page/`：页面（排课、模板、班级课表、教师课表、导出、基础资料）
- `src/components/`：周网格、学科/教师选择器等
- `src/router/`、`src/store/`：路由与登录状态
- `vite.config.ts`：开发端口 5273，代理 `/api` 到后端 8001

## 常用命令

```bash
cd frontend
npm install
npm run dev      # http://localhost:5273
npm run build    # vue-tsc --noEmit + vite build
```

## 约定

- 接口返回值已经由 axios 拦截器解包，页面里通常直接使用 `res.data`。
- 新页面/组件沿用现有 Naive UI 表单、表格和模态框风格。
- 类型定义放在 `src/api/base/type.ts` 或 `src/api/timetable/type.ts`，不要使用 `any` 绕过类型检查。
- 当前没有 `TimeSlot.weight` / `CourseSession.weight` 字段；节次系数是 `TimeSlot.coefficient`。
- 排课页的班级范围只显示启用班级；停用班级为只读，日常排课工具不生成、修改或删除其课程。
- 排课页顶部使用说明在 `src/page/schedule/ScheduleHelp.vue`，默认折叠。
- 导出页面是 `src/page/export/MonthlyExport.vue`，导出参数为：
  - `weeks`：必填正整数
  - `start` / `end`：起止日期
- 教师绩效汇总的前四列是不含超额的系数绩效，超代绩效 = 总绩效 - 前四列，前四列 + 超代绩效 = 总绩效。
- 第二个页签 `领导用绩效` 将周一至周五正课绩效封顶为“周数 × 每周满课系数”，超出部分计入超代绩效。

## 修改后

- 必须运行 `npm run build`。
- 如果改了导出字段、页面操作或接口参数，**主动提醒用户更新 `docs/运行说明.md`、`docs/交接说明.md` 和根 `AGENTS.md`**。
- 不要把真实密钥写进前端环境文件或提交记录。
