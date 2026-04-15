export default {
  install(app) {
    app.config.globalProperties.$env = {
      VITE_API_BASE_URL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api',
    }
  },
}