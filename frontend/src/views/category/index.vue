<template>
  <div class="page-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>分类管理</span>
          <el-button
            type="primary"
            size="small"
            @click="openDialog"
          >
            新增分类
          </el-button>
        </div>
      </template>

      <div class="search-bar">
        <el-input
          v-model="keyword"
          placeholder="分类名称/编码"
          style="width: 250px"
          clearable
          @keyup.enter="loadCategories"
        />
        <el-button
          type="primary"
          @click="loadCategories"
        >
          搜索
        </el-button>
      </div>

      <el-table
        v-if="categories.length"
        :data="categories"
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
          label="分类名称"
        />
        <el-table-column
          prop="code"
          label="编码"
        />
        <el-table-column
          prop="parent_id"
          label="父级ID"
          width="100"
        />
        <el-table-column
          prop="sort"
          label="排序"
          width="80"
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
              @click="editCategory(scope.row)"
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
        description="暂无分类数据"
      />
    </el-card>

    <el-dialog
      v-model="dialogVisible"
      :title="editMode ? '编辑分类' : '新增分类'"
      width="500px"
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
        <el-form-item label="父级ID">
          <el-input-number
            v-model="form.parent_id"
            :min="0"
          />
        </el-form-item>
        <el-form-item label="排序">
          <el-input-number
            v-model="form.sort"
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
  getCategories,
  createCategory,
  updateCategory,
  deleteCategory as deleteCategoryApi,
  type Category,
} from '@/api/category'

const categories = ref<Category[]>([])
const keyword = ref('')
const dialogVisible = ref(false)
const editMode = ref(false)
const currentId = ref<number | null>(null)

const form = ref({
  name: '',
  code: '',
  parent_id: 0,
  sort: 0,
  is_active: true,
  description: '',
})

async function loadCategories() {
  const res: any = await getCategories(keyword.value)
  categories.value = res || []
}

function openDialog() {
  editMode.value = false
  currentId.value = null
  form.value = {
    name: '',
    code: '',
    parent_id: 0,
    sort: 0,
    is_active: true,
    description: '',
  }
  dialogVisible.value = true
}

function editCategory(row: Category) {
  editMode.value = true
  currentId.value = row.id || null
  form.value = {
    name: row.name,
    code: row.code,
    parent_id: row.parent_id || 0,
    sort: row.sort || 0,
    is_active: row.is_active ?? true,
    description: row.description || '',
  }
  dialogVisible.value = true
}

async function submit() {
  try {
    if (editMode.value && currentId.value) {
      await updateCategory(currentId.value, form.value)
      ElMessage.success('修改成功')
    } else {
      await createCategory(form.value as Category)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    loadCategories()
  } catch (error) {
    console.log(error)
  }
}

async function handleDelete(id?: number) {
  if (!id) return
  try {
    await ElMessageBox.confirm(
      '确定删除该分类吗？',
      '提示',
      { type: 'warning' }
    )
    await deleteCategoryApi(id)
    ElMessage.success('删除成功')
    loadCategories()
  } catch (error) {
    console.log(error)
  }
}

onMounted(() => {
  loadCategories()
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
