﻿<template>
  <div class="page-container">

    <el-card>

      <!-- ============================= -->
      <!-- 顶部 -->
      <!-- ============================= -->
      <template #header>

        <div class="card-header">

          <span>库存管理</span>

          <el-button
            v-if="hasPermission('inventory:create')"
            type="primary"
            @click="handleCreate"
          >
            <el-icon>
              <Plus />
            </el-icon>
            新增库存
          </el-button>

        </div>

      </template>


      <!-- ============================= -->
      <!-- 查询区域 -->
      <!-- ============================= -->
      <div class="search-bar">

        <el-input
          v-model="keyword"
          placeholder="请输入商品名称或 SKU"
          clearable
          style="width: 260px"
        />

        <el-button
          type="primary"
          @click="loadInventory"
        >
          查询
        </el-button>

        <el-button
          @click="resetSearch"
        >
          重置
        </el-button>

      </div>


      <!-- ============================= -->
      <!-- 库存表格 -->
      <!-- ============================= -->
      <el-table
        v-loading="loading"
        :data="filteredInventory"
        border
        stripe
        style="width: 100%"
      >

        <el-table-column
          prop="id"
          label="ID"
          width="80"
        />

        <el-table-column
          prop="product_name"
          label="商品名称"
          min-width="180"
        />

        <el-table-column
          prop="sku"
          label="SKU"
          min-width="150"
        />

        <el-table-column
          prop="quantity"
          label="库存数量"
          width="120"
        />

        <el-table-column
          prop="warehouse"
          label="仓库"
          min-width="150"
        />

        <el-table-column
          prop="status"
          label="状态"
          width="120"
        >

          <template #default="{ row }">

            <el-tag
              :type="row.status === 'normal' ? 'success' : 'warning'"
            >
              {{ row.status === 'normal' ? '正常' : row.status }}
            </el-tag>

          </template>

        </el-table-column>


        <el-table-column
          prop="created_time"
          label="创建时间"
          min-width="180"
        />


        <!-- ============================= -->
        <!-- 操作 -->
        <!-- ============================= -->
        <el-table-column
          label="操作"
          width="180"
          fixed="right"
        >

          <template #default="{ row }">

            <el-button
              v-if="hasPermission('inventory:update')"
              type="primary"
              link
              @click="handleEdit(row)"
            >
              编辑
            </el-button>


            <el-button
              v-if="hasPermission('inventory:delete')"
              type="danger"
              link
              @click="handleDelete(row)"
            >
              删除
            </el-button>

          </template>

        </el-table-column>

      </el-table>


      <!-- ============================= -->
      <!-- 空数据 -->
      <!-- ============================= -->
      <el-empty
        v-if="!loading && filteredInventory.length === 0"
        description="暂无库存数据"
      />

    </el-card>


    <!-- ============================= -->
    <!-- 新增 / 编辑弹窗 -->
    <!-- ============================= -->
    <el-dialog
      v-model="dialogVisible"
      :title="isEdit ? '编辑库存' : '新增库存'"
      width="500px"
    >

      <el-form
        ref="formRef"
        :model="form"
        :rules="rules"
        label-width="100px"
      >

        <el-form-item
          label="商品名称"
          prop="product_name"
        >

          <el-input
            v-model="form.product_name"
            placeholder="请输入商品名称"
          />

        </el-form-item>


        <el-form-item
          label="SKU"
          prop="sku"
        >

          <el-input
            v-model="form.sku"
            placeholder="请输入 SKU"
          />

        </el-form-item>


        <el-form-item
          label="库存数量"
          prop="quantity"
        >

          <el-input-number
            v-model="form.quantity"
            :min="0"
            style="width: 100%"
          />

        </el-form-item>


        <el-form-item
          label="仓库"
          prop="warehouse"
        >

          <el-input
            v-model="form.warehouse"
            placeholder="请输入仓库名称"
          />

        </el-form-item>


        <el-form-item
          label="状态"
          prop="status"
        >

          <el-select
            v-model="form.status"
            style="width: 100%"
          >

            <el-option
              label="正常"
              value="normal"
            />

            <el-option
              label="缺货"
              value="out_of_stock"
            />

            <el-option
              label="停用"
              value="disabled"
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
          :loading="submitting"
          @click="handleSubmit"
        >
          {{ isEdit ? '保存修改' : '创建库存' }}
        </el-button>

      </template>

    </el-dialog>

  </div>
</template>


<script setup lang="ts">

import {
  ref,
  computed,
  onMounted
} from 'vue'

import {
  ElMessage,
  ElMessageBox
} from 'element-plus'

import {
  Plus
} from '@element-plus/icons-vue'

import request from '@/utils/request'

import { useUserStore } from '@/stores/user'


// =====================================
// User Store
// =====================================

const userStore = useUserStore()


// =====================================
// 权限判断
// =====================================

function hasPermission(
  permission: string
) {

  return userStore.permissions.includes(
    permission
  )

}


// =====================================
// 数据
// =====================================

const loading = ref(false)

const submitting = ref(false)

const keyword = ref('')

const inventoryList = ref<any[]>([])


// =====================================
// 弹窗
// =====================================

const dialogVisible = ref(false)

const isEdit = ref(false)

const editingId = ref<number | null>(null)


// =====================================
// 表单
// =====================================

const form = ref({

  product_name: '',

  sku: '',

  quantity: 0,

  warehouse: '',

  status: 'normal'

})


// =====================================
// 表单规则
// =====================================

const rules = {

  product_name: [
    {
      required: true,
      message: '请输入商品名称',
      trigger: 'blur'
    }
  ],

  sku: [
    {
      required: true,
      message: '请输入 SKU',
      trigger: 'blur'
    }
  ],

  quantity: [
    {
      required: true,
      message: '请输入库存数量',
      trigger: 'change'
    }
  ],

  warehouse: [
    {
      required: true,
      message: '请输入仓库名称',
      trigger: 'blur'
    }
  ]

}


// =====================================
// 查询过滤
// =====================================

const filteredInventory = computed(() => {

  const value =
    keyword.value
      .trim()
      .toLowerCase()

  if (!value) {

    return inventoryList.value

  }

  return inventoryList.value.filter(
    item =>
      String(
        item.product_name || ''
      )
        .toLowerCase()
        .includes(value)

      ||

      String(
        item.sku || ''
      )
        .toLowerCase()
        .includes(value)
  )

})


// =====================================
// 获取库存
// =====================================

async function loadInventory() {

  loading.value = true

  try {

    const response =
      await request.get(
        '/inventory'
      )

    inventoryList.value =
      response.data?.items || []

  } catch (error: any) {

    console.error(
      '获取库存失败:',
      error
    )

    ElMessage.error(
      error?.response?.data?.detail ||
      '获取库存失败'
    )

  } finally {

    loading.value = false

  }

}


// =====================================
// 重置查询
// =====================================

function resetSearch() {

  keyword.value = ''

}


// =====================================
// 新增
// =====================================

function handleCreate() {

  isEdit.value = false

  editingId.value = null

  form.value = {

    product_name: '',

    sku: '',

    quantity: 0,

    warehouse: '',

    status: 'normal'

  }

  dialogVisible.value = true

}


// =====================================
// 编辑
// =====================================

function handleEdit(row: any) {

  isEdit.value = true

  editingId.value = row.id

  form.value = {

    product_name:
      row.product_name,

    sku:
      row.sku,

    quantity:
      row.quantity,

    warehouse:
      row.warehouse,

    status:
      row.status || 'normal'

  }

  dialogVisible.value = true

}


// =====================================
// 提交
// =====================================

async function handleSubmit() {

  if (

    !form.value.product_name ||

    !form.value.sku ||

    !form.value.warehouse

  ) {

    ElMessage.warning(
      '请填写完整信息'
    )

    return

  }


  submitting.value = true

  try {

    if (isEdit.value) {

      await request.put(
        `/inventory/${editingId.value}`,
        form.value
      )

      ElMessage.success(
        '库存修改成功'
      )

    } else {

      await request.post(
        '/inventory',
        form.value
      )

      ElMessage.success(
        '库存创建成功'
      )

    }


    dialogVisible.value = false

    await loadInventory()

  } catch (error: any) {

    console.error(
      '保存库存失败:',
      error
    )

    ElMessage.error(
      error?.response?.data?.detail ||
      '保存库存失败'
    )

  } finally {

    submitting.value = false

  }

}


// =====================================
// 删除
// =====================================

async function handleDelete(
  row: any
) {

  try {

    await ElMessageBox.confirm(

      `确定删除库存「${row.product_name}」吗？`,

      '删除确认',

      {
        type: 'warning'
      }

    )

    await request.delete(
      `/inventory/${row.id}`
    )

    ElMessage.success(
      '删除成功'
    )

    await loadInventory()

  } catch (error: any) {

    if (
      error === 'cancel' ||
      error === 'close'
    ) {

      return

    }

    console.error(
      '删除库存失败:',
      error
    )

    ElMessage.error(
      error?.response?.data?.detail ||
      '删除库存失败'
    )

  }

}


// =====================================
// 初始化
// =====================================

onMounted(() => {

  loadInventory()

})

</script>


<style lang="scss" scoped>

.page-container {

  width: 100%;

}


.card-header {

  display: flex;

  align-items: center;

  justify-content: space-between;

}


.search-bar {

  display: flex;

  align-items: center;

  gap: 12px;

  margin-bottom: 20px;

}

</style>