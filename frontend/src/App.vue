<template>
  <el-container class="layout-container">
    <el-aside :width="isCollapse ? '64px' : '220px'" class="aside">
      <div class="logo">
        <el-icon :size="24"><Monitor /></el-icon>
        <span v-show="!isCollapse">博客后台</span>
      </div>
      <el-menu
        :default-active="route.path"
        :collapse="isCollapse"
        router
        background-color="#1d1e1f"
        text-color="#bfcbd9"
        active-text-color="#409eff"
      >
        <el-menu-item index="/profile">
          <el-icon><User /></el-icon>
          <template #title>用户资料</template>
        </el-menu-item>
        <el-menu-item index="/projects">
          <el-icon><Folder /></el-icon>
          <template #title>项目管理</template>
        </el-menu-item>
        <el-menu-item index="/carousel">
          <el-icon><Picture /></el-icon>
          <template #title>轮播项目</template>
        </el-menu-item>
        <el-menu-item index="/quicklinks">
          <el-icon><Link /></el-icon>
          <template #title>快捷链接</template>
        </el-menu-item>
        <el-menu-item index="/skills">
          <el-icon><TrendCharts /></el-icon>
          <template #title>技能雷达</template>
        </el-menu-item>
        <el-menu-item index="/social">
          <el-icon><ChatDotRound /></el-icon>
          <template #title>社交链接</template>
        </el-menu-item>
        <el-menu-item index="/repo">
          <el-icon><Connection /></el-icon>
          <template #title>仓库链接</template>
        </el-menu-item>
        <el-menu-item index="/timeline">
          <el-icon><Clock /></el-icon>
          <template #title>时间轴</template>
        </el-menu-item>
        <el-menu-item index="/site">
          <el-icon><Setting /></el-icon>
          <template #title>网站配置</template>
        </el-menu-item>
        <el-menu-item index="/lightrag">
          <el-icon><MagicStick /></el-icon>
          <template #title>LightRAG</template>
        </el-menu-item>
      </el-menu>
    </el-aside>

    <el-container>
      <el-header class="header">
        <el-icon
          class="collapse-btn"
          @click="isCollapse = !isCollapse"
          :size="20"
        >
          <Fold v-if="!isCollapse" />
          <Expand v-else />
        </el-icon>
        <span class="page-title">{{ route.meta.title }}</span>
      </el-header>
      <el-main class="main">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { ref } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const isCollapse = ref(false)
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html, body, #app {
  height: 100%;
  font-family: 'Helvetica Neue', Helvetica, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', Arial, sans-serif;
}

.layout-container {
  height: 100vh;
}

.aside {
  background-color: #1d1e1f;
  transition: width 0.3s;
  overflow: hidden;
}

.logo {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  color: #fff;
  font-size: 18px;
  font-weight: bold;
  border-bottom: 1px solid #333;
}

.el-menu {
  border-right: none;
}

.header {
  display: flex;
  align-items: center;
  gap: 12px;
  border-bottom: 1px solid #e6e6e6;
  background: #fff;
}

.collapse-btn {
  cursor: pointer;
  color: #333;
}

.collapse-btn:hover {
  color: #409eff;
}

.page-title {
  font-size: 16px;
  font-weight: 500;
  color: #333;
}

.main {
  background: #f5f5f5;
  padding: 20px;
  overflow-y: auto;
}
</style>
