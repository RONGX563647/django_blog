<template>
  <div class="skills-view">
    <el-card>
      <template #header>
        <span>技能雷达管理</span>
      </template>

      <el-table :data="skills" stripe v-loading="loading">
        <el-table-column prop="title" label="技能标题" min-width="120" />
        <el-table-column label="技能标签" min-width="200">
          <template #default="{ row }">
            <el-tag v-for="(label, i) in row.labels" :key="i" size="small" style="margin: 2px;">
              {{ label }}: {{ row.values?.[i] }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="填充颜色" width="120">
          <template #default="{ row }">
            <div style="display: flex; align-items: center; gap: 6px;">
              <span class="color-dot" :style="{ backgroundColor: row.fill_color }"></span>
              <span style="font-size: 12px;">{{ row.fill_color }}</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column label="描边颜色" width="100">
          <template #default="{ row }">
            <div style="display: flex; align-items: center; gap: 6px;">
              <span class="color-dot" :style="{ backgroundColor: row.stroke_color }"></span>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="order" label="排序" width="70" align="center" />
      </el-table>

      <el-empty v-if="!loading && skills.length === 0" description="暂无技能数据" />
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getSkills } from '../api'

const skills = ref([])
const loading = ref(false)

const loadSkills = async () => {
  loading.value = true
  try {
    const { data } = await getSkills()
    if (data.code === 200) {
      skills.value = data.data
    }
  } finally {
    loading.value = false
  }
}

onMounted(loadSkills)
</script>

<style scoped>
.color-dot {
  width: 14px;
  height: 14px;
  border-radius: 3px;
  display: inline-block;
}
</style>
