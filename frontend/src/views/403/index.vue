<template>
  <div class="forbidden-page">
    <div class="forbidden-content">
      <div class="code">403</div>

      <h1>无权限访问</h1>

      <p>
        抱歉，当前账号没有访问该页面的权限。
      </p>

      <el-button
        type="primary"
        @click="goDashboard"
      >
        返回工作台
      </el-button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'

const router = useRouter()

function goDashboard() {
  router.push('/dashboard')
}
</script>

<style scoped>
.forbidden-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f5f7fa;
}

.forbidden-content {
  text-align: center;
}

.code {
  font-size: 96px;
  font-weight: 700;
  color: #f56c6c;
  line-height: 1;
  margin-bottom: 20px;
}

h1 {
  margin: 0 0 12px;
  font-size: 28px;
  color: #303133;
}

p {
  margin: 0 0 24px;
  color: #909399;
}
</style>