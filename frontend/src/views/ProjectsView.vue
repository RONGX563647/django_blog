<template>
  <div class="projects-view">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>项目管理</span>
        </div>
      </template>

      <el-table :data="projects" stripe v-loading="loading">
        <el-table-column prop="name" label="项目名称" min-width="120" />
        <el-table-column prop="period" label="周期" width="100" />
        <el-table-column prop="role" label="角色" width="100" />
        <el-table-column prop="tech_stack" label="技术栈" min-width="150" />
        <el-table-column label="可见" width="80" align="center">
          <template #default="{ row }">
            <el-tag :type="row.is_visible ? 'success' : 'info'" size="small">
              {{ row.is_visible ? '是' : '否' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="order" label="排序" width="70" align="center" />
        <el-table-column label="操作" width="100" align="center">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="viewDetail(row)">详情</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="detailVisible" :title="currentProject?.name" width="700px">
      <template v-if="currentProject">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="项目名称">{{ currentProject.name }}</el-descriptions-item>
          <el-descriptions-item label="周期">{{ currentProject.period }}</el-descriptions-item>
          <el-descriptions-item label="角色">{{ currentProject.role }}</el-descriptions-item>
          <el-descriptions-item label="技术栈">{{ currentProject.tech_stack }}</el-descriptions-item>
          <el-descriptions-item label="演示地址">{{ currentProject.demo_url || '-' }}</el-descriptions-item>
          <el-descriptions-item label="源码地址">{{ currentProject.source_url || '-' }}</el-descriptions-item>
          <el-descriptions-item label="项目背景" :span="2">{{ currentProject.background }}</el-descriptions-item>
          <el-descriptions-item label="技术架构" :span="2">{{ currentProject.architecture || '-' }}</el-descriptions-item>
        </el-descriptions>

        <el-divider content-position="left">核心功能</el-divider>
        <ul class="detail-list">
          <li v-for="(f, i) in currentProject.features" :key="i">{{ f }}</li>
        </ul>

        <el-divider content-position="left">工作职责</el-divider>
        <ul class="detail-list">
          <li v-for="(r, i) in currentProject.responsibilities" :key="i">{{ r }}</li>
        </ul>

        <el-divider content-position="left">技术难点</el-divider>
        <ul class="detail-list">
          <li v-for="(c, i) in currentProject.challenges" :key="i">{{ c }}</li>
        </ul>

        <el-divider content-position="left">项目成果</el-divider>
        <ul class="detail-list">
          <li v-for="(a, i) in currentProject.achievements" :key="i">{{ a }}</li>
        </ul>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getProjects } from '../api'

const projects = ref([])
const loading = ref(false)
const detailVisible = ref(false)
const currentProject = ref(null)

const loadProjects = async () => {
  loading.value = true
  try {
    const { data } = await getProjects()
    if (data.code === 200) {
      projects.value = data.data
    }
  } finally {
    loading.value = false
  }
}

const viewDetail = (row) => {
  currentProject.value = row
  detailVisible.value = true
}

onMounted(loadProjects)
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.detail-list {
  padding-left: 20px;
  line-height: 1.8;
}
</style>
