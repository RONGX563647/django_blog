<template>
  <div class="carousel-view">
    <el-card>
      <template #header>
        <span>轮播项目管理</span>
      </template>

      <el-table :data="carousel" stripe v-loading="loading">
        <el-table-column prop="title" label="项目名称" min-width="120" />
        <el-table-column prop="description" label="描述" min-width="150" />
        <el-table-column label="颜色" width="100">
          <template #default="{ row }">
            <div style="display: flex; align-items: center; gap: 6px;">
              <span class="color-dot" :style="{ backgroundColor: row.color }"></span>
              {{ row.color }}
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="target_progress" label="目标进度" width="100" align="center" />
        <el-table-column prop="order" label="排序" width="70" align="center" />
      </el-table>

      <el-empty v-if="!loading && carousel.length === 0" description="暂无轮播项目" />
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getCarousel } from '../api'

const carousel = ref([])
const loading = ref(false)

const loadCarousel = async () => {
  loading.value = true
  try {
    const { data } = await getCarousel()
    if (data.code === 200) {
      carousel.value = data.data
    }
  } finally {
    loading.value = false
  }
}

onMounted(loadCarousel)
</script>

<style scoped>
.color-dot {
  width: 14px;
  height: 14px;
  border-radius: 3px;
  display: inline-block;
}
</style>
