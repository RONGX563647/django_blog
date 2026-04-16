<template>
  <div class="profile-view">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>用户资料管理</span>
          <el-button type="primary" @click="handleSave" :loading="saving">保存修改</el-button>
        </div>
      </template>

      <el-form v-if="form" :model="form" label-width="100px" class="profile-form">
        <el-alert v-if="!profile" type="info" :closable="false" style="margin-bottom: 16px">
          请填写用户资料信息，点击"保存修改"创建新资料
        </el-alert>
        <el-divider content-position="left">基本信息</el-divider>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="昵称">
              <el-input v-model="form.nickname" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="职位标题">
              <el-input v-model="form.title" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="问候语">
              <el-input v-model="form.greeting" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="头像">
              <el-input v-model="form.avatar" placeholder="头像URL" />
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="个人简介">
              <el-input v-model="form.bio" type="textarea" :rows="3" />
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="副简介">
              <el-input v-model="form.sub_bio" type="textarea" :rows="2" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-divider content-position="left">联系方式</el-divider>
        <el-row :gutter="20">
          <el-col :span="8">
            <el-form-item label="所在地">
              <el-input v-model="form.location" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="邮箱">
              <el-input v-model="form.email" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="电话">
              <el-input v-model="form.phone" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-divider content-position="left">教育背景</el-divider>
        <el-row :gutter="20">
          <el-col :span="8">
            <el-form-item label="学校">
              <el-input v-model="form.school" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="专业">
              <el-input v-model="form.major" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="教育时间">
              <el-input v-model="form.education_period" />
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="课程">
              <el-input v-model="form.courses" type="textarea" :rows="2" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-divider content-position="left">荣誉奖项</el-divider>
        <div v-for="(honor, idx) in form.honors" :key="idx" class="sub-item">
          <el-row :gutter="10">
            <el-col :span="8">
              <el-input v-model="honor.title" placeholder="荣誉名称" />
            </el-col>
            <el-col :span="12">
              <el-input v-model="honor.description" placeholder="荣誉描述" />
            </el-col>
            <el-col :span="2">
              <el-input-number v-model="honor.order" :min="0" size="small" />
            </el-col>
            <el-col :span="2">
              <el-button type="danger" circle size="small" @click="form.honors.splice(idx, 1)">
                <el-icon><Delete /></el-icon>
              </el-button>
            </el-col>
          </el-row>
        </div>
        <el-button type="primary" link @click="form.honors.push({ title: '', description: '', order: form.honors.length })">
          + 添加荣誉
        </el-button>

        <el-divider content-position="left">核心优势</el-divider>
        <div v-for="(s, idx) in form.strengths" :key="idx" class="sub-item">
          <el-row :gutter="10">
            <el-col :span="8">
              <el-input v-model="s.title" placeholder="优势名称" />
            </el-col>
            <el-col :span="12">
              <el-input v-model="s.description" placeholder="优势描述" />
            </el-col>
            <el-col :span="2">
              <el-input-number v-model="s.order" :min="0" size="small" />
            </el-col>
            <el-col :span="2">
              <el-button type="danger" circle size="small" @click="form.strengths.splice(idx, 1)">
                <el-icon><Delete /></el-icon>
              </el-button>
            </el-col>
          </el-row>
        </div>
        <el-button type="primary" link @click="form.strengths.push({ title: '', description: '', order: form.strengths.length })">
          + 添加优势
        </el-button>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getProfile, updateProfile } from '../api'
import { ElMessage } from 'element-plus'

const profile = ref(null)
const form = ref({})
const saving = ref(false)

const loadProfile = async () => {
  try {
    const { data } = await getProfile()
    if (data.code === 200) {
      profile.value = data.data.id ? data.data : null  // 有 id 表示是真实数据
      form.value = JSON.parse(JSON.stringify(data.data))
    }
  } catch (e) {
    console.error('加载用户资料失败', e)
  }
}

const handleSave = async () => {
  saving.value = true
  try {
    const { data } = await updateProfile(form.value)
    if (data.code === 200) {
      ElMessage.success('保存成功')
      profile.value = data.data
      form.value = JSON.parse(JSON.stringify(data.data))
    }
  } finally {
    saving.value = false
  }
}

onMounted(loadProfile)
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.sub-item {
  margin-bottom: 8px;
}
</style>
