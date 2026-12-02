<template>
  <div class="page-container">

    <!-- 页面头部 -->
    <div class="page-header">
      <div>
        <h2>角色管理</h2>
        <p>管理系统角色及角色权限</p>
      </div>

      <el-button
        type="primary"
        @click="openCreateDialog"
      >
        + 新增角色
      </el-button>
    </div>

    <!-- 角色列表 -->
    <div
      v-loading="loading"
      class="role-grid"
    >
      <el-card
        v-for="role in roles"
        :key="role.id"
        class="role-card"
        shadow="hover"
      >

        <!-- 角色顶部 -->
        <div class="role-top">

          <div class="role-icon">
            {{ role.name?.charAt(0) || '?' }}
          </div>

          <div class="role-info">
            <div class="role-name">
              {{ role.name }}
            </div>

            <div class="role-code">
              {{ role.code }}
            </div>
          </div>

          <el-tag
            :type="role.is_active ? 'success' : 'danger'"
            size="small"
          >
            {{ role.is_active ? '启用' : '禁用' }}
          </el-tag>

        </div>

        <!-- 描述 -->
        <div class="role-description">
          {{ role.description || '暂无角色描述' }}
        </div>

        <!-- ID -->
        <div class="role-id">
          角色 ID：{{ role.id }}
        </div>

        <!-- 操作 -->
        <div class="role-actions">

          <el-button
            type="primary"
            link
            @click="handleEditRole(role)"
          >
            编辑
          </el-button>

          <el-button
            type="primary"
            link
            @click="handlePermission(role)"
          >
            权限
          </el-button>

          <el-button
            type="danger"
            link
            @click="handleDeleteRole(role)"
          >
            删除
          </el-button>

        </div>

      </el-card>
    </div>

    <!-- 无角色 -->
    <el-empty
      v-if="!loading && roles.length === 0"
      description="暂无角色"
    />

    <!-- ======================== -->
    <!-- 新增角色 -->
    <!-- ======================== -->

    <el-dialog
      v-model="createDialogVisible"
      title="新增角色"
      width="500px"
    >

      <el-form
        :model="createForm"
        label-width="90px"
      >

        <el-form-item label="角色名称">
          <el-input
            v-model="createForm.name"
            placeholder="请输入角色名称"
            clearable
          />
        </el-form-item>

        <el-form-item label="角色编码">
          <el-input
            v-model="createForm.code"
            placeholder="请输入角色编码，例如 finance"
            clearable
          />
        </el-form-item>

        <el-form-item label="描述">
          <el-input
            v-model="createForm.description"
            type="textarea"
            :rows="3"
            placeholder="请输入角色描述"
          />
        </el-form-item>

      </el-form>

      <template #footer>

        <el-button
          @click="createDialogVisible = false"
        >
          取消
        </el-button>

        <el-button
          type="primary"
          :loading="createLoading"
          @click="handleCreateRole"
        >
          创建
        </el-button>

      </template>

    </el-dialog>

    <!-- ======================== -->
    <!-- 编辑角色 -->
    <!-- ======================== -->

    <el-dialog
      v-model="editDialogVisible"
      title="编辑角色"
      width="500px"
    >

      <el-form
        :model="editForm"
        label-width="90px"
      >

        <el-form-item label="角色名称">
          <el-input
            v-model="editForm.name"
            placeholder="请输入角色名称"
            clearable
          />
        </el-form-item>

        <el-form-item label="角色编码">
          <el-input
            v-model="editForm.code"
            placeholder="请输入角色编码"
            clearable
          />
        </el-form-item>

        <el-form-item label="描述">
          <el-input
            v-model="editForm.description"
            type="textarea"
            :rows="3"
            placeholder="请输入角色描述"
          />
        </el-form-item>

        <el-form-item label="状态">
          <el-switch
            v-model="editForm.is_active"
            active-text="启用"
            inactive-text="禁用"
          />
        </el-form-item>

      </el-form>

      <template #footer>

        <el-button
          @click="editDialogVisible = false"
        >
          取消
        </el-button>

        <el-button
          type="primary"
          :loading="editLoading"
          @click="handleUpdateRole"
        >
          保存
        </el-button>

      </template>

    </el-dialog>

    <!-- ======================== -->
    <!-- 角色权限 -->
    <!-- ======================== -->

    <el-dialog
      v-model="permissionDialogVisible"
      title="角色权限"
      width="700px"
    >

      <div
        v-loading="permissionLoading"
        class="permission-container"
      >

        <!-- 当前角色 -->
        <div class="current-role">

          <span>当前角色：</span>

          <el-tag type="primary">
            {{ currentRole?.name }}
          </el-tag>

          <span class="current-role-code">
            {{ currentRole?.code }}
          </span>

        </div>

        <!-- 权限列表 -->
        <el-checkbox-group
          v-model="selectedPermissionIds"
          class="permission-list"
        >

          <div
            v-for="permission in allPermissions"
            :key="permission.id"
            class="permission-item"
          >

            <el-checkbox
              :value="permission.id"
            >
              <span class="permission-name">
                {{ permission.name }}
              </span>

              <span class="permission-code">
                {{ permission.code }}
              </span>
            </el-checkbox>

          </div>

        </el-checkbox-group>

        <!-- 无权限 -->
        <el-empty
          v-if="
            !permissionLoading &&
            allPermissions.length === 0
          "
          description="暂无权限"
        />

      </div>

      <template #footer>

        <el-button
          @click="permissionDialogVisible = false"
        >
          取消
        </el-button>

        <el-button
          type="primary"
          :loading="permissionSaving"
          @click="handleSavePermissions"
        >
          保存权限
        </el-button>

      </template>

    </el-dialog>

  </div>
</template>


<script setup lang="ts">

import {
  onMounted,
  ref,
} from 'vue'

import {
  ElMessage,
  ElMessageBox,
} from 'element-plus'

import {
  getRoles,
  createRole,
  updateRole,
  deleteRole,
  getRolePermissions,
  getPermissions,
  assignPermission,
  removePermission,
} from '@/api/role'


// ========================================
// 角色列表
// ========================================

const roles = ref<any[]>([])

const loading = ref(false)


// ========================================
// 新增角色
// ========================================

const createDialogVisible = ref(false)

const createLoading = ref(false)

const createForm = ref({
  name: '',
  code: '',
  description: '',
})


// ========================================
// 编辑角色
// ========================================

const editDialogVisible = ref(false)

const editLoading = ref(false)

const editForm = ref({
  id: 0,
  name: '',
  code: '',
  description: '',
  is_active: true,
})


// ========================================
// 角色权限
// ========================================

const permissionDialogVisible = ref(false)

const permissionLoading = ref(false)

const permissionSaving = ref(false)

const currentRole = ref<any>(null)

const allPermissions = ref<any[]>([])

const selectedPermissionIds = ref<number[]>([])


// ========================================
// 获取角色列表
// ========================================

async function loadRoles() {

  loading.value = true

  try {

    const response: any = await getRoles()

    roles.value = Array.isArray(response)
      ? response
      : []

  } catch (error: any) {

    console.error(
      '获取角色列表失败',
      error
    )

    ElMessage.error(
      error?.response?.data?.detail ||
      '获取角色列表失败'
    )

  } finally {

    loading.value = false

  }
}


// ========================================
// 打开新增角色
// ========================================

function openCreateDialog() {

  createForm.value = {
    name: '',
    code: '',
    description: '',
  }

  createDialogVisible.value = true
}


// ========================================
// 创建角色
// ========================================

async function handleCreateRole() {

  const name =
    createForm.value.name.trim()

  const code =
    createForm.value.code.trim()

  const description =
    createForm.value.description.trim()

  if (!name) {

    ElMessage.warning(
      '请输入角色名称'
    )

    return
  }

  if (!code) {

    ElMessage.warning(
      '请输入角色编码'
    )

    return
  }

  createLoading.value = true

  try {

    await createRole({

      name,

      code,

      description,

    })

    ElMessage.success(
      '角色创建成功'
    )

    createDialogVisible.value = false

    await loadRoles()

  } catch (error: any) {

    console.error(
      '创建角色失败',
      error
    )

    ElMessage.error(
      error?.response?.data?.detail ||
      error?.message ||
      '角色创建失败'
    )

  } finally {

    createLoading.value = false

  }
}


// ========================================
// 编辑角色
// ========================================

function handleEditRole(row: any) {

  editForm.value = {

    id: row.id,

    name: row.name || '',

    code: row.code || '',

    description:
      row.description || '',

    is_active:
      row.is_active !== false,

  }

  editDialogVisible.value = true
}


// ========================================
// 修改角色
// ========================================

async function handleUpdateRole() {

  const name =
    editForm.value.name.trim()

  const code =
    editForm.value.code.trim()

  const description =
    editForm.value.description.trim()

  if (!name) {

    ElMessage.warning(
      '请输入角色名称'
    )

    return
  }

  if (!code) {

    ElMessage.warning(
      '请输入角色编码'
    )

    return
  }

  editLoading.value = true

  try {

    await updateRole(

      editForm.value.id,

      {
        name,

        code,

        description,

        is_active:
          editForm.value.is_active,
      }

    )

    ElMessage.success(
      '角色修改成功'
    )

    editDialogVisible.value = false

    await loadRoles()

  } catch (error: any) {

    console.error(
      '角色修改失败',
      error
    )

    ElMessage.error(
      error?.response?.data?.detail ||
      error?.message ||
      '角色修改失败'
    )

  } finally {

    editLoading.value = false

  }
}


// ========================================
// 删除角色
// ========================================

async function handleDeleteRole(
  row: any
) {

  try {

    await ElMessageBox.confirm(

      `确定要删除角色「${row.name}」吗？`,

      '删除角色',

      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning',
      }

    )

    await deleteRole(row.id)

    ElMessage.success(
      '角色删除成功'
    )

    await loadRoles()

  } catch (error: any) {

    if (
      error === 'cancel' ||
      error === 'close'
    ) {

      return
    }

    console.error(
      '删除角色失败',
      error
    )

    ElMessage.error(
      error?.response?.data?.detail ||
      error?.message ||
      '角色删除失败'
    )

  }
}


// ========================================
// 打开角色权限
// ========================================

async function handlePermission(
  row: any
) {

  currentRole.value = row

  allPermissions.value = []

  selectedPermissionIds.value = []

  permissionDialogVisible.value = true

  permissionLoading.value = true

  try {

    const [
      permissionsResponse,
      rolePermissionsResponse,
    ] = await Promise.all([

      getPermissions(),

      getRolePermissions(
        row.id
      ),

    ])

    allPermissions.value =
      Array.isArray(permissionsResponse)
        ? permissionsResponse
        : []

    const rolePermissions =
      Array.isArray(rolePermissionsResponse)
        ? rolePermissionsResponse
        : []

    selectedPermissionIds.value =
      rolePermissions
        .map(
          (item: any) =>
            Number(item.permission_id)
        )
        .filter(
          (id: number) =>
            !Number.isNaN(id)
        )

  } catch (error: any) {

    console.error(
      '获取角色权限失败',
      error
    )

    ElMessage.error(
      error?.response?.data?.detail ||
      error?.message ||
      '获取角色权限失败'
    )

  } finally {

    permissionLoading.value = false

  }
}


// ========================================
// 保存角色权限
// ========================================

async function handleSavePermissions() {

  if (!currentRole.value) {

    return
  }

  permissionSaving.value = true

  try {

    const roleId =
      currentRole.value.id

    // 获取当前数据库权限
    const oldPermissions: any =
  await getRolePermissions(roleId)

const oldPermissionList = Array.isArray(oldPermissions)
  ? oldPermissions
  : []

    const oldIds =
  oldPermissionList.map(
    (item: any) =>
      Number(item.permission_id)
  )

    const newIds =
      selectedPermissionIds.value.map(
        (id) => Number(id)
      )

    // 新增权限
    const addIds =
      newIds.filter(
        (id) =>
          !oldIds.includes(id)
      )

    // 删除权限
    const removeIds =
      oldIds.filter(
        (id) =>
          !newIds.includes(id)
      )

    // 添加权限
    for (
      const permissionId
      of addIds
    ) {

      await assignPermission(
        roleId,
        permissionId
      )

    }

    // 删除权限
    for (
      const permissionId
      of removeIds
    ) {

      await removePermission(
        roleId,
        permissionId
      )

    }

    ElMessage.success(
      '权限保存成功'
    )

    permissionDialogVisible.value =
      false

  } catch (error: any) {

    console.error(
      '保存角色权限失败',
      error
    )

    ElMessage.error(
      error?.response?.data?.detail ||
      error?.message ||
      '保存角色权限失败'
    )

  } finally {

    permissionSaving.value = false

  }
}


// ========================================
// 页面初始化
// ========================================

onMounted(() => {

  loadRoles()

})

</script>


<style lang="scss" scoped>

.page-container {
  padding: 24px;
}


/* 页面头部 */

.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
}

.page-header h2 {
  margin: 0;
  font-size: 22px;
  font-weight: 600;
}

.page-header p {
  margin: 6px 0 0;
  color: #909399;
  font-size: 14px;
}


/* 角色卡片 */

.role-grid {
  display: grid;

  grid-template-columns:
    repeat(
      auto-fill,
      minmax(320px, 1fr)
    );

  gap: 18px;
}

.role-card {
  min-height: 190px;
}

.role-top {
  display: flex;
  align-items: center;
}


/* 角色图标 */

.role-icon {
  width: 44px;
  height: 44px;

  display: flex;
  align-items: center;
  justify-content: center;

  border-radius: 10px;

  background: #409eff;
  color: #fff;

  font-size: 18px;
  font-weight: 600;

  flex-shrink: 0;
}


/* 角色信息 */

.role-info {
  flex: 1;
  margin-left: 12px;
  min-width: 0;
}

.role-name {
  font-size: 16px;
  font-weight: 600;
}

.role-code {
  margin-top: 4px;

  color: #909399;

  font-size: 13px;
}


/* 角色描述 */

.role-description {
  min-height: 42px;

  margin-top: 20px;

  color: #606266;

  font-size: 14px;

  line-height: 21px;
}


/* 角色 ID */

.role-id {
  margin-top: 10px;

  color: #c0c4cc;

  font-size: 12px;
}


/* 操作按钮 */

.role-actions {
  display: flex;

  justify-content: flex-end;

  margin-top: 15px;

  padding-top: 12px;

  border-top: 1px solid #ebeef5;
}


/* 权限区域 */

.permission-container {
  min-height: 200px;
}


/* 当前角色 */

.current-role {
  display: flex;

  align-items: center;

  margin-bottom: 20px;

  font-size: 14px;
}

.current-role-code {
  margin-left: 12px;

  color: #909399;

  font-size: 13px;
}


/* 权限列表 */

.permission-list {
  display: flex;

  flex-direction: column;
}

.permission-item {
  padding: 12px 4px;

  border-bottom: 1px solid #ebeef5;
}

.permission-item:last-child {
  border-bottom: none;
}

.permission-name {
  font-weight: 500;
}

.permission-code {
  margin-left: 12px;

  color: #909399;

  font-size: 13px;
}


/* 移动端 */

@media (max-width: 768px) {

  .page-container {
    padding: 12px;
  }

  .page-header {
    align-items: flex-start;

    flex-direction: column;

    gap: 12px;
  }

  .role-grid {
    grid-template-columns: 1fr;
  }

}

</style>