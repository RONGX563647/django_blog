import axios from 'axios'
import { ElMessage } from 'element-plus'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
})

api.interceptors.response.use(
  (response) => response,
  (error) => {
    let msg = '请求失败'
    const data = error.response?.data
    if (data?.error) {
      msg = data.error
    } else if (data?.message) {
      msg = data.message
    } else if (data?.errors) {
      // 处理验证错误，显示第一个字段的错误
      const firstError = Object.values(data.errors)[0]
      if (Array.isArray(firstError)) {
        msg = firstError[0]
      } else {
        msg = String(firstError)
      }
    }
    ElMessage.error(msg)
    return Promise.reject(error)
  }
)

// === LightRAG ===
export const lightragInsert = (text) => api.post('/lightrag/insert/', { text })
export const lightragQuery = (query, mode = 'hybrid') => api.post('/lightrag/query/', { query, mode })
export const lightragClear = () => api.post('/lightrag/clear/')
export const lightragStatus = () => api.get('/lightrag/status/')

// === Profile ===
export const getProfile = () => api.get('/profile/')
export const updateProfile = (data) => api.put('/profile/', data)

// === Projects ===
export const getProjects = () => api.get('/projects/')
export const getProject = (id) => api.get(`/projects/${id}/`)

// === Carousel ===
export const getCarousel = () => api.get('/carousel/')

// === QuickLinks ===
export const getQuickLinks = () => api.get('/quicklinks/')

// === Skills ===
export const getSkills = () => api.get('/skills/')

// === Social Links ===
export const getSocialLinks = () => api.get('/social/')

// === Repo Links ===
export const getRepoLinks = () => api.get('/repo/')

// === Timeline ===
export const getTimeline = () => api.get('/timeline/')

// === Site Config ===
export const getSiteConfig = () => api.get('/site/')
export const updateSiteConfig = (data) => api.put('/site/', data)

// === Config (all-in-one) ===
export const getConfig = () => api.get('/config/')

export default api
