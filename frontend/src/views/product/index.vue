<template>
  <div class="page-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>产品管理</span>
          <el-button
            type="primary"
            size="small"
            @click="openDialog"
          >
            新增产品
          </el-button>
        </div>
      </template>

      <div class="search-bar">
        <el-input
          v-model="keyword"
          placeholder="产品名称/SKU"
          style="width: 250px"
          clearable
          @keyup.enter="loadProducts"
        />
        <el-button
          type="primary"
          @click="loadProducts"
        >
          搜索
        </el-button>
      </div>

      <el-table
        v-if="products.length"
        :data="products"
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
          label="产品名称"
        />
        <el-table-column
          prop="sku"
          label="SKU"
        />
        <el-table-column label="价格">
          <template #default="scope">
            ¥{{ Number(scope.row.price).toFixed(2) }}
          </template>
        </el-table-column>
        <el-table-column label="成本">
          <template #default="scope">
            ¥{{ Number(scope.row.cost).toFixed(2) }}
          </template>
        </el-table-column>
        <el-table-column
          prop="unit"
          label="单位"
          width="80"
        />
        <el-table-column label="状态" width="100">
          <template #default="scope">
            <el-tag
              :type="scope.row.status === 'active' ? 'success' : 'info'"
              size="small"
            >
              {{ scope.row.status === 'active' ? '在售' : '停售' }}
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
              @click="editProduct(scope.row)"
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
        description="暂无产品数据"
      />

      <el-pagination
        v-if="total"
        style="margin-top: 20px"
        background
        layout="total, prev, pager, next"
        :total="total"
        :current-page="page"
        :page-size="pageSize"
        @current-change="handlePageChange"
      />
    </el-card>

    <el-dialog
      v-model="dialogVisible"
      :title="editMode ? '编辑产品' : '新增产品'"
      width="560px"
    >
      <el-form
        :model="form"
        label-width="90px"
      >
        <el-form-item label="名称">
          <el-input v-model="form.name" />
        </el-form-item>
        <el-form-item label="SKU">
          <el-input v-model="form.sku" />
        </el-form-item>
        <el-form-item label="价格">
          <el-input-number
            v-model="form.price"
            :min="0"
            :precision="2"
          />
        </el-form-item>
        <el-form-item label="成本">
          <el-input-number
            v-model="form.cost"
            :min="0"
            :precision="2"
          />
        </el-form-item>
        <el-form-item label="单位">
          <el-input v-model="form.unit" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="form.status">
            <el-option
              label="在售"
              value="active"
            />
            <el-option
              label="停售"
              value="inactive"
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
  getProducts,
  createProduct,
  updateProduct,
  deleteProduct as deleteProductApi,
  type Product,
} from '@/api/product'

const products = ref<Product[]>([])
const keyword = ref('')
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)

const dialogVisible = ref(false)
const editMode = ref(false)
const currentId = ref<number | null>(null)

const form = ref({
  name: '',
  sku: '',
  price: 0,
  cost: 0,
  unit: '个',
  status: 'active',
  description: '',
})

async function loadProducts() {
  const res: any = await getProducts({
    page: page.value,
    page_size: pageSize.value,
    keyword: keyword.value,
  })
  products.value = res.items || []
  total.value = res.total || 0
}

function handlePageChange(value: number) {
  page.value = value
  loadProducts()
}

function openDialog() {
  editMode.value = false
  currentId.value = null
  form.value = {
    name: '',
    sku: '',
    price: 0,
    cost: 0,
    unit: '个',
    status: 'active',
    description: '',
  }
  dialogVisible.value = true
}

function editProduct(row: Product) {
  editMode.value = true
  currentId.value = row.id || null
  form.value = {
    name: row.name,
    sku: row.sku,
    price: Number(row.price),
    cost: Number(row.cost),
    unit: row.unit,
    status: row.status,
    description: row.description || '',
  }
  dialogVisible.value = true
}

async function submit() {
  try {
    if (editMode.value && currentId.value) {
      await updateProduct(currentId.value, form.value)
      ElMessage.success('修改成功')
    } else {
      await createProduct(form.value as Product)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    loadProducts()
  } catch (error) {
    console.log(error)
  }
}

async function handleDelete(id: number) {
  try {
    await ElMessageBox.confirm(
      '确定删除该产品吗？',
      '提示',
      { type: 'warning' }
    )
    await deleteProductApi(id)
    ElMessage.success('删除成功')
    loadProducts()
  } catch (error) {
    console.log(error)
  }
}

onMounted(() => {
  loadProducts()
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
