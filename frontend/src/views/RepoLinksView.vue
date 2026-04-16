<template>
  <div class="repo-view">
    <el-card>
      <template #header>
        <span>仓库链接管理</span>
      </template>

      <el-descriptions :column="1" border v-loading="loading">
        <el-descriptions-item v-for="(url, key) in links" :key="key" :label="key">
          <a :href="url" target="_blank" rel="noopener">{{ url }}</a>
        </el-descriptions-item>
      </el-descriptions>

      <el-empty v-if="!loading && Object.keys(links).length === 0" description="暂无仓库链接" />
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getRepoLinks } from '../api'

const links = ref({})
const loading = ref(false)

const loadLinks = async () => {
  loading.value = true
  try {
    const { data } = await getRepoLinks()
    if (data.code === 200) {
      links.value = data.data
    }
  } finally {
    loading.value = false
  }
}

onMounted(loadLinks)
</script>
