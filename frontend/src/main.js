import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import router from './router'
import envPlugin from './plugins/env'

const app = createApp(App)
app.use(router)
app.use(envPlugin)
app.mount('#app')