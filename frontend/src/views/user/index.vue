<template>
  <div class="page-container">

    <el-card>

      <template #header>
        <div class="card-header">
          <span>用户管理</span>
        </div>
      </template>

      <el-table
        v-loading="loading"
        :data="users"
        border
      >

        <el-table-column
          prop="id"
          label="ID"
          width="80"
        />

        <el-table-column
          prop="username"
          label="用户名"
        />

        <el-table-column
          label="状态"
          width="100"
        >
          <template #default="{ row }">
            <el-tag
              :type="row.is_active ? 'success' : 'danger'"
            >
              {{ row.is_active ? '启用' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>

        <el-table-column
          label="角色"
        >
          <template #default="{ row }">
            {{
               row.roles?.join('、') || '暂无角色'
            }}
          </template>
        </el-table-column>

        <el-table-column
          label="操作"
          width="120"
        >
          <template #default="{ row }">

            <el-button
              type="primary"
              link
              @click="assignRole(row)"
            >
              分配角色
            </el-button>

          </template>
        </el-table-column>

      </el-table>

    </el-card>

    <!-- 分配角色 -->
    <el-dialog
      v-model="dialogVisible"
      title="分配角色"
      width="400px"
    >

      <el-form label-width="80px">

        <el-form-item label="用户">
          <span>
            {{ selectedUser?.username }}
          </span>
        </el-form-item>

        <el-form-item label="角色">

          <el-select
            v-model="selectedRole"
            placeholder="请选择角色"
            style="width: 100%"
          >

            <el-option
              v-for="role in roles"
              :key="role.id"
              :label="role.name"
              :value="role.id"
            />

          </el-select>

        </el-form-item>

      </el-form>

      <template #footer>

        <el-button
          @click="dialogVisible = false"
        >
          取消
        </el-button>

        <el-button
          type="primary"
          :loading="roleLoading"
          @click="submitRole"
        >
          确定
        </el-button>

      </template>

    </el-dialog>

  </div>
</template>


<script setup lang="ts">

import {
  ref,
  onMounted
} from 'vue'

import {
  ElMessage
} from 'element-plus'

import {
  getUsers,
  assignRole as assignRoleApi
} from '@/api/user'

import {
  getRoles
} from '@/api/role'


// ================================
// 用户
// ================================

const users = ref<any[]>([])

const loading = ref(false)


// ================================
// 角色
// ================================

const roles = ref<any[]>([])


// ================================
// 分配角色
// ================================

const dialogVisible = ref(false)

const roleLoading = ref(false)

const selectedUser = ref<any>(null)

const selectedRole = ref<number | null>(null)


// ================================
// 获取用户
// ================================

async function loadUsers() {

  loading.value = true

  try {

    const res: any = await getUsers()

    users.value = Array.isArray(res)
      ? res
      : res?.data || []

  } catch (error) {

    console.error(
      '获取用户列表失败',
      error
    )

    ElMessage.error(
      '获取用户列表失败'
    )

  } finally {

    loading.value = false

  }
}


// ================================
// 获取角色
// ================================

async function loadRoles() {

  try {

    const res: any = await getRoles()

    roles.value = Array.isArray(res)
      ? res
      : res?.data || []

  } catch (error) {

    console.error(
      '获取角色列表失败',
      error
    )

    ElMessage.error(
      '获取角色列表失败'
    )

  }
}


// ================================
// 打开分配角色
// ================================

function assignRole(row: any) {

  selectedUser.value = row

  selectedRole.value = null

  dialogVisible.value = true

}


// ================================
// 提交角色
// ================================

async function submitRole() {

  if (
    !selectedUser.value ||
    selectedRole.value === null
  ) {

    ElMessage.warning(
      '请选择角色'
    )

    return

  }

  roleLoading.value = true

  try {

    await assignRoleApi(
      selectedUser.value.id,
      selectedRole.value
    )

    ElMessage.success(
      '角色分配成功'
    )

    dialogVisible.value = false

    await loadUsers()

  } catch (error: any) {

    console.error(
      '角色分配失败',
      error
    )

    ElMessage.error(
      error?.response?.data?.detail ||
      '角色分配失败'
    )

  } finally {

    roleLoading.value = false

  }

}


// ================================
// 初始化
// ================================

onMounted(async () => {

  await Promise.all([
    loadUsers(),
    loadRoles()
  ])

})

</script>


<style scoped>

.page-container {
  width: 100%;
}

.card-header {
  display: flex;
  justify-content: space-between;
}

</style>