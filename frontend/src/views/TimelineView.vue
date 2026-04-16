<template>
  <div class="timeline-view">
    <el-card>
      <template #header>
        <span>时间轴管理</span>
      </template>

      <el-tabs v-model="activeTab">
        <el-tab-pane label="主时间轴" name="main">
          <el-table :data="timeline.main" stripe>
            <el-table-column prop="period" label="时间段" width="120" />
            <el-table-column prop="title" label="标题" min-width="150" />
            <el-table-column prop="role" label="角色" width="100" />
            <el-table-column prop="description" label="描述" min-width="200" />
            <el-table-column prop="order" label="排序" width="70" align="center" />
          </el-table>
          <el-empty v-if="timeline.main.length === 0" description="暂无主时间轴事件" />
        </el-tab-pane>

        <el-tab-pane label="技术发展时间轴" name="tech">
          <el-table :data="timeline.tech" stripe>
            <el-table-column prop="period" label="时间段" width="120" />
            <el-table-column prop="title" label="标题" min-width="150" />
            <el-table-column prop="role" label="角色" width="100" />
            <el-table-column prop="description" label="描述" min-width="200" />
            <el-table-column prop="order" label="排序" width="70" align="center" />
          </el-table>
          <el-empty v-if="timeline.tech.length === 0" description="暂无技术发展时间轴事件" />
        </el-tab-pane>
      </el-tabs>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { getTimeline } from '../api'

const activeTab = ref('main')
const timeline = reactive({ main: [], tech: [] })

const loadTimeline = async () => {
  try {
    const { data } = await getTimeline()
    if (data.code === 200) {
      timeline.main = data.data.main
      timeline.tech = data.data.tech
    }
  } catch (e) {
    // ignore
  }
}

onMounted(loadTimeline)
</script>
