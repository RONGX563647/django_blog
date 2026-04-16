<template>
  <div class="site-config-view">
    <el-card v-loading="loading">
      <template #header>
        <div class="card-header">
          <span>网站配置</span>
        </div>
      </template>

      <template v-if="config">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="网站名称">{{ config.name }}</el-descriptions-item>
          <el-descriptions-item label="网站标题">{{ config.title }}</el-descriptions-item>
          <el-descriptions-item label="网站URL" :span="2">
            <a :href="config.url" target="_blank">{{ config.url }}</a>
          </el-descriptions-item>
          <el-descriptions-item label="网站描述" :span="2">{{ config.description }}</el-descriptions-item>
          <el-descriptions-item label="语言区域">{{ config.locale }}</el-descriptions-item>
          <el-descriptions-item label="图标路径">{{ config.favicon }}</el-descriptions-item>
          <el-descriptions-item label="OG图片">{{ config.og_image }}</el-descriptions-item>
          <el-descriptions-item label="头像路径">{{ config.avatar }}</el-descriptions-item>
          <el-descriptions-item label="博客背景图" :span="2">{{ config.blog_bg_image || '-' }}</el-descriptions-item>
          <el-descriptions-item label="页脚版权">{{ config.footer_copyright }}</el-descriptions-item>
          <el-descriptions-item label="页脚标语">{{ config.footer_slogan }}</el-descriptions-item>
        </el-descriptions>

        <el-divider content-position="left">导航链接</el-divider>
        <el-table :data="config.nav_links" stripe size="small" v-if="config.nav_links?.length">
          <el-table-column prop="name" label="名称" />
          <el-table-column prop="url" label="地址" />
        </el-table>
        <el-empty v-else description="暂无导航链接" :image-size="40" />

        <el-divider content-position="left">Giscus 配置</el-divider>
        <el-descriptions :column="2" border size="small" v-if="Object.keys(config.giscus_config || {}).length">
          <el-descriptions-item v-for="(val, key) in config.giscus_config" :key="key" :label="key">
            {{ typeof val === 'object' ? JSON.stringify(val) : val }}
          </el-descriptions-item>
        </el-descriptions>
        <el-empty v-else description="暂无 Giscus 配置" :image-size="40" />

        <el-divider content-position="left">分类视频配置</el-divider>
        <el-descriptions :column="1" border size="small" v-if="Object.keys(config.category_videos || {}).length">
          <el-descriptions-item v-for="(val, key) in config.category_videos" :key="key" :label="key">
            {{ typeof val === 'object' ? JSON.stringify(val) : val }}
          </el-descriptions-item>
        </el-descriptions>
        <el-empty v-else description="暂无分类视频配置" :image-size="40" />
      </template>

      <el-empty v-else-if="!loading" description="暂无网站配置，请先在 Django Admin 中创建" />
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getSiteConfig } from '../api'

const config = ref(null)
const loading = ref(false)

const loadConfig = async () => {
  loading.value = true
  try {
    const { data } = await getSiteConfig()
    if (data.code === 200) {
      // 有 id 表示是真实数据，否则显示空状态
      config.value = data.data?.id ? data.data : null
    }
  } catch (e) {
    console.error('加载网站配置失败', e)
  } finally {
    loading.value = false
  }
}

onMounted(loadConfig)
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
