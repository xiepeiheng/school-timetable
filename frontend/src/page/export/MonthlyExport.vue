<script setup lang="ts">
import { ref } from "vue"
import { useMessage } from "naive-ui"
import { reqExportTeacherSheets } from "@/api/timetable"
import { fmt } from "@/utils/dates"

const message = useMessage()

const weeks = ref<number | null>(4)
const teacherRange = ref<[string, string]>(currentMonthRange())
const exportingTeachers = ref(false)

function currentMonthRange(): [string, string] {
  const now = new Date()
  const first = new Date(now.getFullYear(), now.getMonth(), 1)
  const last = new Date(now.getFullYear(), now.getMonth() + 1, 0)
  return [fmt(first), fmt(last)]
}

function download(blob: Blob, filename: string) {
  const url = URL.createObjectURL(blob)
  const link = document.createElement("a")
  link.href = url
  link.download = filename
  document.body.appendChild(link)
  link.click()
  link.remove()
  URL.revokeObjectURL(url)
}

async function exportTeachers() {
  if (!weeks.value || weeks.value < 1 || !Number.isInteger(weeks.value))
    return message.warning("请填写正整数周数")
  if (!teacherRange.value || !teacherRange.value[0] || !teacherRange.value[1])
    return message.warning("请选择起止日期")
  exportingTeachers.value = true
  try {
    const blob = await reqExportTeacherSheets({
      start: teacherRange.value[0],
      end: teacherRange.value[1],
      weeks: weeks.value,
    })
    download(
      blob,
      `教师个人课表_${teacherRange.value[0]}_${teacherRange.value[1]}_${weeks.value}周.xlsx`,
    )
    message.success("已导出")
  } finally {
    exportingTeachers.value = false
  }
}
</script>

<template>
  <div>
    <h3 class="page-title">导出</h3>

    <n-card title="教师个人课表" style="max-width: 640px">
      <n-form>
        <n-form-item label="周数">
          <n-input-number
            v-model:value="weeks"
            :min="1"
            :precision="0"
            placeholder="请输入正整数"
            style="width: 160px"
          />
        </n-form-item>
        <n-form-item label="起止日期">
          <n-date-picker
            v-model:formatted-value="teacherRange"
            type="daterange"
            value-format="yyyy-MM-dd"
            clearable
          />
        </n-form-item>
        <n-alert type="info" :bordered="false">
          周数用于计算满课阈值（周数 × 教师每周满课系数），与日期范围长度无关；
          第一个页签为教师绩效汇总，每个老师一个页签（学科-老师），包含每日课表、任课统计和绩效系数计算；
          最后为每个启用班级的课表。系数可在导出后的表格中修改，公式会自动重算。
        </n-alert>
      </n-form>
      <template #action>
        <n-button type="primary" :loading="exportingTeachers" @click="exportTeachers">
          导出 Excel
        </n-button>
      </template>
    </n-card>
  </div>
</template>
