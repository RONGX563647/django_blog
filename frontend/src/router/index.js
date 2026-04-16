import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    redirect: '/profile',
  },
  {
    path: '/profile',
    name: 'Profile',
    component: () => import('../views/ProfileView.vue'),
    meta: { title: '用户资料' },
  },
  {
    path: '/projects',
    name: 'Projects',
    component: () => import('../views/ProjectsView.vue'),
    meta: { title: '项目管理' },
  },
  {
    path: '/carousel',
    name: 'Carousel',
    component: () => import('../views/CarouselView.vue'),
    meta: { title: '轮播项目' },
  },
  {
    path: '/quicklinks',
    name: 'QuickLinks',
    component: () => import('../views/QuickLinksView.vue'),
    meta: { title: '快捷链接' },
  },
  {
    path: '/skills',
    name: 'Skills',
    component: () => import('../views/SkillsView.vue'),
    meta: { title: '技能雷达' },
  },
  {
    path: '/social',
    name: 'SocialLinks',
    component: () => import('../views/SocialLinksView.vue'),
    meta: { title: '社交链接' },
  },
  {
    path: '/repo',
    name: 'RepoLinks',
    component: () => import('../views/RepoLinksView.vue'),
    meta: { title: '仓库链接' },
  },
  {
    path: '/timeline',
    name: 'Timeline',
    component: () => import('../views/TimelineView.vue'),
    meta: { title: '时间轴' },
  },
  {
    path: '/site',
    name: 'SiteConfig',
    component: () => import('../views/SiteConfigView.vue'),
    meta: { title: '网站配置' },
  },
  {
    path: '/lightrag',
    name: 'LightRAG',
    component: () => import('../views/LightRAGView.vue'),
    meta: { title: 'LightRAG' },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.afterEach((to) => {
  document.title = `${to.meta.title || '后台管理'} - 博客管理系统`
})

export default router
