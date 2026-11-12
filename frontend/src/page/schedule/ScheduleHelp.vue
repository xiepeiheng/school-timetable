<template>
  <n-collapse class="schedule-help">
    <n-collapse-item title="排课工具使用说明（点击展开）" name="help">
      <n-space vertical :size="14">
        <n-alert type="info" :bordered="false">
          先记住三件事：① 周从周一开始，顶部选的是一整周；②「覆盖」是先删除目标范围再写入，「仅补空」是只填没有课的格子；③ 时段勾选都是「勾上的才会被操作」。
        </n-alert>

        <div class="help-table-wrap">
          <table class="help-table">
            <thead>
              <tr>
                <th>工具</th>
                <th>做什么</th>
                <th>会删除吗</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>一键排课</td>
                <td>按模板生成当前周</td>
                <td>覆盖模式会清空本周所有启用班级</td>
              </tr>
              <tr>
                <td>存为模板</td>
                <td>把当前周保存成模板</td>
                <td>不会</td>
              </tr>
              <tr>
                <td>交换两节课</td>
                <td>交换两格的学科 + 教师</td>
                <td>不会</td>
              </tr>
              <tr>
                <td>套用某天的课</td>
                <td>把源日期的课复制到目标日期</td>
                <td>会先清空目标日期勾选时段</td>
              </tr>
              <tr>
                <td>挖空 / 清空</td>
                <td>删除所选范围的课程</td>
                <td>会，不能撤销</td>
              </tr>
              <tr>
                <td>批量填充同节次</td>
                <td>按模板或学科填同一节次</td>
                <td>默认不删；覆盖会更新</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div>
          <h4>例：周六上周五的课，课七之后放假</h4>
          <ol>
            <li>打开「套用某天的课」。</li>
            <li>从 = 周五，到 = 周六。</li>
            <li>只勾选早读、一至七，点「套用」。</li>
            <li>
              周五的课不会被清空；周六只更新这 8 个时段，八和晚自习保持原样。
            </li>
            <li>
              如果周六的八/晚自习也要空着，再用「挖空 / 清空」选周六、勾选八和晚自习删除；周五课七之后放假，同理清周五的八和晚自习。
            </li>
          </ol>
        </div>

        <div>
          <h4>学期末清理</h4>
          <p>
            用「挖空 / 清空」：班级范围选「全体启用班级」→ 日期范围选学期起止 →
            时段点「全选」→ 清空。停用班级为只读，不会出现在日常工具里；如果以后需要连停用班级的历史一起清理，再做单独的「清理历史数据」功能。
          </p>
        </div>

        <div>
          <h4>班级停用</h4>
          <p>
            停用后的班级为只读：不再排课、不改课、不删课；历史课表保留，可查询和导出。日常排课工具只显示启用班级。
          </p>
        </div>

        <div>
          <h4>最容易混的三件事</h4>
          <ul>
            <li>「套用」是复制，源日期不清空；要换天，套用后再清空源日期。</li>
            <li>
              勾选 = 操作：套用里是复制这些时段，清空里是删除这些时段；默认状态不同（套用全选、清空不选）。
            </li>
            <li>
              「覆盖」= 先删目标再写入；「仅补空」= 只填空格，不动已有课程。
            </li>
            <li>
              一键排课的覆盖会清空本周所有启用班级，模板中没有的班级会空着。
            </li>
          </ul>
        </div>
      </n-space>
    </n-collapse-item>
  </n-collapse>
</template>

<style scoped>
.schedule-help {
  margin-bottom: 12px;
}
.help-table-wrap {
  overflow-x: auto;
}
.help-table {
  width: 100%;
  min-width: 520px;
  border-collapse: collapse;
  font-size: 13px;
}
.help-table th,
.help-table td {
  border: 1px solid #e0e0e6;
  padding: 6px 8px;
  text-align: left;
  vertical-align: top;
}
.help-table th {
  background: #fafafc;
  font-weight: 600;
}
h4 {
  margin: 0 0 6px;
  font-size: 14px;
}
ol,
ul {
  margin: 0;
  padding-left: 20px;
  line-height: 1.8;
}
p {
  margin: 0;
  line-height: 1.8;
}
</style>
