<template>
  <div class="lightrag-view">
    <el-row :gutter="20">
      <el-col :span="8">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>服务状态</span>
              <el-button type="primary" size="small" @click="checkStatus" :loading="statusLoading">刷新</el-button>
            </div>
          </template>

          <template v-if="status">
            <el-descriptions :column="1" border size="small">
              <el-descriptions-item label="状态">
                <el-tag :type="status.status === 'ready' ? 'success' : 'danger'">
                  {{ status.status === 'ready' ? '就绪' : '异常' }}
                </el-tag>
              </el-descriptions-item>
              <el-descriptions-item label="工作目录">{{ status.working_dir }}</el-descriptions-item>
              <el-descriptions-item label="LLM 模型">{{ status.llm_model }}</el-descriptions-item>
            </el-descriptions>
          </template>
          <el-empty v-else description="点击刷新查看状态" :image-size="60" />
        </el-card>
      </el-col>

      <el-col :span="16">
        <el-card>
          <template #header>
            <span>文档插入</span>
          </template>
          <el-input
            v-model="insertText"
            type="textarea"
            :rows="4"
            placeholder="输入要插入的文档文本..."
          />
          <div style="margin-top: 12px; text-align: right;">
            <el-button type="primary" @click="handleInsert" :loading="insertLoading" :disabled="!insertText.trim()">
              插入文档
            </el-button>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-card style="margin-top: 20px;">
      <template #header>
        <div class="card-header">
          <span>文档查询</span>
          <el-button type="danger" size="small" @click="handleClear" :loading="clearLoading">清空数据</el-button>
        </div>
      </template>

      <el-row :gutter="12" style="margin-bottom: 12px;">
        <el-col :span="16">
          <el-input v-model="queryText" placeholder="输入查询内容..." />
        </el-col>
        <el-col :span="4">
          <el-select v-model="queryMode" style="width: 100%;">
            <el-option label="混合" value="hybrid" />
            <el-option label="本地" value="local" />
            <el-option label="全局" value="global" />
            <el-option label="朴素" value="naive" />
          </el-select>
        </el-col>
        <el-col :span="4">
          <el-button type="primary" @click="handleQuery" :loading="queryLoading" :disabled="!queryText.trim()" style="width: 100%;">
            查询
          </el-button>
        </el-col>
      </el-row>

      <div v-if="queryResult" class="query-result">
        <el-divider content-position="left">查询结果</el-divider>
        <div class="result-content">{{ queryResult }}</div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { lightragInsert, lightragQuery, lightragClear, lightragStatus } from '../api'
import { ElMessage, ElMessageBox } from 'element-plus'

const status = ref(null)
const statusLoading = ref(false)
const insertText = ref('')
const insertLoading = ref(false)
const queryText = ref('')
const queryMode = ref('hybrid')
const queryLoading = ref(false)
const queryResult = ref('')
const clearLoading = ref(false)

const checkStatus = async () => {
  statusLoading.value = true
  try {
    const { data } = await lightragStatus()
    status.value = data
  } catch (e) {
    status.value = { status: 'error', message: e.response?.data?.message || '连接失败' }
  } finally {
    statusLoading.value = false
  }
}

const handleInsert = async () => {
  insertLoading.value = true
  try {
    const { data } = await lightragInsert(insertText.value)
    if (data.status === 'success') {
      ElMessage.success('文档插入成功')
      insertText.value = ''
    }
  } finally {
    insertLoading.value = false
  }
}

const handleQuery = async () => {
  queryLoading.value = true
  queryResult.value = ''
  try {
    const { data } = await lightragQuery(queryText.value, queryMode.value)
    if (data.status === 'success') {
      queryResult.value = data.result
    }
  } finally {
    queryLoading.value = false
  }
}

const handleClear = async () => {
  try {
    await ElMessageBox.confirm('确定要清空所有 LightRAG 数据吗？此操作不可恢复！', '警告', {
      type: 'warning',
      confirmButtonText: '确定清空',
      cancelButtonText: '取消',
    })
    clearLoading.value = true
    const { data } = await lightragClear()
    if (data.status === 'success') {
      ElMessage.success('数据已清空')
      status.value = null
    }
  } catch {
    // cancelled
  } finally {
    clearLoading.value = false
  }
}

onMounted(checkStatus)
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.result-content {
  background: #f5f7fa;
  padding: 16px;
  border-radius: 4px;
  white-space: pre-wrap;
  line-height: 1.6;
  max-height: 400px;
  overflow-y: auto;
}
</style>
