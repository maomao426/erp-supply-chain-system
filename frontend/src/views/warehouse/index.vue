<template>
  <div class="page-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>仓库管理</span>
          <el-button
            type="primary"
            size="small"
            @click="openDialog"
          >
            新增仓库
          </el-button>
        </div>
      </template>

      <div class="search-bar">
        <el-input
          v-model="keyword"
          placeholder="仓库名称/编码"
          style="width: 250px"
          clearable
          @keyup.enter="loadWarehouses"
        />
        <el-button
          type="primary"
          @click="loadWarehouses"
        >
          搜索
        </el-button>
      </div>

      <el-table
        v-if="warehouses.length"
        :data="warehouses"
        border
        style="width: 100%; margin-top: 16px"
      >
        <el-table-column
          prop="id"
          label="ID"
          width="80"
        />
        <el-table-column
          prop="name"
          label="仓库名称"
        />
        <el-table-column
          prop="code"
          label="编码"
        />
        <el-table-column
          prop="location"
          label="位置"
        />
        <el-table-column
          prop="manager"
          label="负责人"
          width="120"
        />
        <el-table-column
          prop="phone"
          label="电话"
          width="140"
        />
        <el-table-column
          prop="capacity"
          label="容量"
          width="100"
        />
        <el-table-column label="状态" width="100">
          <template #default="scope">
            <el-tag
              :type="scope.row.is_active ? 'success' : 'info'"
              size="small"
            >
              {{ scope.row.is_active ? '启用' : '停用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column
          label="操作"
          width="180"
        >
          <template #default="scope">
            <el-button
              type="primary"
              size="small"
              @click="editWarehouse(scope.row)"
            >
              编辑
            </el-button>
            <el-button
              type="danger"
              size="small"
              @click="handleDelete(scope.row.id)"
            >
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <el-empty
        v-else
        description="暂无仓库数据"
      />
    </el-card>

    <el-dialog
      v-model="dialogVisible"
      :title="editMode ? '编辑仓库' : '新增仓库'"
      width="560px"
    >
      <el-form
        :model="form"
        label-width="90px"
      >
        <el-form-item label="名称">
          <el-input v-model="form.name" />
        </el-form-item>
        <el-form-item label="编码">
          <el-input v-model="form.code" />
        </el-form-item>
        <el-form-item label="位置">
          <el-input v-model="form.location" />
        </el-form-item>
        <el-form-item label="负责人">
          <el-input v-model="form.manager" />
        </el-form-item>
        <el-form-item label="电话">
          <el-input v-model="form.phone" />
        </el-form-item>
        <el-form-item label="容量">
          <el-input-number
            v-model="form.capacity"
            :min="0"
          />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="form.is_active">
            <el-option
              label="启用"
              :value="true"
            />
            <el-option
              label="停用"
              :value="false"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="描述">
          <el-input
            v-model="form.description"
            type="textarea"
          />
        </el-form-item>
      </el-form>

      <template #footer>
        <el-button @click="dialogVisible = false">
          取消
        </el-button>
        <el-button
          type="primary"
          @click="submit"
        >
          保存
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import {
  getWarehouses,
  createWarehouse,
  updateWarehouse,
  deleteWarehouse as deleteWarehouseApi,
  type Warehouse,
} from '@/api/warehouse'

const warehouses = ref<Warehouse[]>([])
const keyword = ref('')
const dialogVisible = ref(false)
const editMode = ref(false)
const currentId = ref<number | null>(null)

const form = ref({
  name: '',
  code: '',
  location: '',
  manager: '',
  phone: '',
  capacity: 0,
  is_active: true,
  description: '',
})

async function loadWarehouses() {
  const res: any = await getWarehouses(keyword.value)
  warehouses.value = res || []
}

function openDialog() {
  editMode.value = false
  currentId.value = null
  form.value = {
    name: '',
    code: '',
    location: '',
    manager: '',
    phone: '',
    capacity: 0,
    is_active: true,
    description: '',
  }
  dialogVisible.value = true
}

function editWarehouse(row: Warehouse) {
  editMode.value = true
  currentId.value = row.id || null
  form.value = {
    name: row.name,
    code: row.code,
    location: row.location || '',
    manager: row.manager || '',
    phone: row.phone || '',
    capacity: row.capacity || 0,
    is_active: row.is_active ?? true,
    description: row.description || '',
  }
  dialogVisible.value = true
}

async function submit() {
  try {
    if (editMode.value && currentId.value) {
      await updateWarehouse(currentId.value, form.value)
      ElMessage.success('修改成功')
    } else {
      await createWarehouse(form.value as Warehouse)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    loadWarehouses()
  } catch (error) {
    console.log(error)
  }
}

async function handleDelete(id?: number) {
  if (!id) return
  try {
    await ElMessageBox.confirm(
      '确定删除该仓库吗？',
      '提示',
      { type: 'warning' }
    )
    await deleteWarehouseApi(id)
    ElMessage.success('删除成功')
    loadWarehouses()
  } catch (error) {
    console.log(error)
  }
}

onMounted(() => {
  loadWarehouses()
})
</script>

<style lang="scss" scoped>
.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.search-bar {
  display: flex;
  gap: 12px;
}
</style>
