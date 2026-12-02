<template>
  <div class="page-container">
    <el-row :gutter="20">
      <el-col :span="8">
        <el-card>
          <div class="user-card">
            <el-avatar
              :size="80"
              :icon="UserFilled"
            />
            <h2>{{ userStore.userInfo?.username || '用户' }}</h2>
            <p>{{ userStore.userInfo?.email || '未设置邮箱' }}</p>
            <el-tag
              :type="userStore.userInfo?.is_active ? 'success' : 'danger'"
              size="small"
            >
              {{ userStore.userInfo?.is_active ? '正常' : '已禁用' }}
            </el-tag>
          </div>
        </el-card>
      </el-col>

      <el-col :span="16">
        <el-card>
          <template #header>
            <span>基本信息</span>
          </template>

          <el-descriptions
            :column="2"
            border
          >
            <el-descriptions-item label="用户ID">
              {{ userStore.userInfo?.id || '-' }}
            </el-descriptions-item>
            <el-descriptions-item label="用户名">
              {{ userStore.userInfo?.username || '-' }}
            </el-descriptions-item>
            <el-descriptions-item label="邮箱">
              {{ userStore.userInfo?.email || '-' }}
            </el-descriptions-item>
            <el-descriptions-item label="状态">
              <el-tag
                :type="userStore.userInfo?.is_active ? 'success' : 'danger'"
                size="small"
              >
                {{ userStore.userInfo?.is_active ? '正常' : '已禁用' }}
              </el-tag>
            </el-descriptions-item>
          </el-descriptions>
        </el-card>

        <el-card style="margin-top: 20px">
          <template #header>
            <span>角色与权限</span>
          </template>

          <div class="roles-section">
            <h4>角色列表</h4>
            <div
              v-if="roles.length"
              class="tag-list"
            >
              <el-tag
                v-for="role in roles"
                :key="role.code || role"
                type="primary"
                style="margin: 4px"
              >
                {{ role.name || role }}
              </el-tag>
            </div>
            <el-empty
              v-else
              description="暂无角色"
              :image-size="60"
            />
          </div>

          <el-divider />

          <div class="permissions-section">
            <h4>权限列表</h4>
            <div
              v-if="permissions.length"
              class="tag-list"
            >
              <el-tag
                v-for="perm in permissions"
                :key="perm"
                type="info"
                style="margin: 4px"
              >
                {{ perm }}
              </el-tag>
            </div>
            <el-empty
              v-else
              description="暂无权限"
              :image-size="60"
            />
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { UserFilled } from '@element-plus/icons-vue'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()

const roles = computed(() => {
  const r = userStore.userInfo?.roles
  if (!r) return []
  return Array.isArray(r) ? r : []
})

const permissions = computed(() => {
  const p = userStore.userInfo?.permissions
  if (!p) return []
  return Array.isArray(p) ? p : []
})
</script>

<style lang="scss" scoped>
.user-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  padding: 20px 0;

  h2 {
    margin: 0;
    font-size: 20px;
    color: var(--text-primary);
  }

  p {
    margin: 0;
    color: var(--text-secondary);
    font-size: 14px;
  }
}

.roles-section,
.permissions-section {
  h4 {
    margin: 0 0 12px;
    font-size: 14px;
    color: var(--text-primary);
  }
}

.tag-list {
  display: flex;
  flex-wrap: wrap;
}
</style>
