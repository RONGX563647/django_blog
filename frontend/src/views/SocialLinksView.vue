<template>
  <div class="social-view">
    <el-card>
      <template #header>
        <span>社交链接管理</span>
      </template>

      <el-table :data="links" stripe v-loading="loading">
        <el-table-column prop="name" label="平台名称" min-width="120" />
        <el-table-column prop="url" label="链接地址" min-width="200" />
        <el-table-column prop="icon" label="图标" width="120" />
        <el-table-column prop="variant" label="样式变体" width="100" />
        <el-table-column prop="order" label="排序" width="70" align="center" />
      </el-table>

      <el-empty v-if="!loading && links.length === 0" description="暂无社交链接" />
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getSocialLinks } from '../api'

const links = ref([])
const loading = ref(false)

const loadLinks = async () => {
  loading.value = true
  try {
    const { data } = await getSocialLinks()
    if (data.code === 200) {
      links.value = data.data
    }
  } finally {
    loading.value = false
  }
}

onMounted(loadLinks)
</script>
