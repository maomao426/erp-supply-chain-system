<template>
  <div class="page-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>财务管理</span>

          <el-button
            type="primary"
            @click="openCreate"
          >
            新增财务
          </el-button>
        </div>
      </template>

      <div class="summary">

        <el-card shadow="hover">
          <div class="summary-title">总收入</div>
          <div class="summary-income">
            ¥ {{ totalIncome.toFixed(2) }}
          </div>
        </el-card>

        <el-card shadow="hover">
          <div class="summary-title">总支出</div>
          <div class="summary-expense">
            ¥ {{ totalExpense.toFixed(2) }}
          </div>
        </el-card>

        <el-card shadow="hover">
          <div class="summary-title">余额</div>
          <div class="summary-balance">
            ¥ {{ balance.toFixed(2) }}
          </div>
        </el-card>

      </div>

      <el-table
        :data="financeList"
        border
        style="width: 100%"
      >

        <el-table-column
          prop="id"
          label="ID"
          width="80"
        />

        <el-table-column
          label="类型"
          width="120"
        >
          <template #default="scope">

            <el-tag
              v-if="scope.row.type === 'income'"
              type="success"
            >
              收入
            </el-tag>

            <el-tag
              v-else-if="scope.row.type === 'expense'"
              type="danger"
            >
              支出
            </el-tag>

            <span v-else>
              {{ scope.row.type }}
            </span>

          </template>
        </el-table-column>

        <el-table-column
          prop="amount"
          label="金额"
        />

        <el-table-column
          prop="description"
          label="描述"
        />

        <el-table-column
          prop="status"
          label="状态"
        />

        <el-table-column
          prop="created_time"
          label="创建时间"
        />

        <el-table-column
          label="操作"
          width="180"
        >
          <template #default="scope">

            <el-button
              size="small"
              @click="editItem(scope.row)"
            >
              编辑
            </el-button>

            <el-button
              type="danger"
              size="small"
              @click="deleteItem(scope.row.id)"
            >
              删除
            </el-button>

          </template>
        </el-table-column>

      </el-table>

    </el-card>

    <el-dialog
      v-model="dialogVisible"
      title="财务记录"
      width="500px"
    >

      <el-form>

        <el-form-item label="类型">

          <el-select
            v-model="form.type"
            placeholder="请选择类型"
            style="width: 100%"
          >

            <el-option
              label="收入"
              value="income"
            />

            <el-option
              label="支出"
              value="expense"
            />

          </el-select>

        </el-form-item>

        <el-form-item label="金额">

          <el-input-number
            v-model="form.amount"
            :min="0"
            :precision="2"
            style="width: 100%"
          />

        </el-form-item>

        <el-form-item label="描述">

          <el-input
            v-model="form.description"
            placeholder="请输入财务描述"
          />

        </el-form-item>

        <el-form-item label="状态">

          <el-select
            v-model="form.status"
            style="width: 100%"
          >

            <el-option
              label="已完成"
              value="completed"
            />

            <el-option
              label="处理中"
              value="pending"
            />

            <el-option
              label="已取消"
              value="cancelled"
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
          @click="saveFinance"
        >
          保存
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
  getFinanceList,
  createFinance,
  updateFinance,
  deleteFinance
} from '@/api/finance'

import type {
  FinanceRecord
} from '@/api/finance'


const financeList =
  ref<FinanceRecord[]>([])

const dialogVisible =
  ref(false)

const editId =
  ref<number | null>(null)


const form =
  ref<FinanceRecord>({
    type: 'income',
    amount: 0,
    description: '',
    status: 'completed'
  })


const totalIncome =
  ref(0)

const totalExpense =
  ref(0)

const balance =
  ref(0)


async function loadStatistics() {

 const user = JSON.parse(
  localStorage.getItem('user') || '{}'
)

const response = await fetch(
  '/api/finance/statistics',
  {
    headers: {
      Authorization:
        `Bearer ${user.token || ''}`
    }
  }
)

  const data =
    await response.json()

  totalIncome.value =
    Number(data.total_income || 0)

  totalExpense.value =
    Number(data.total_expense || 0)

  balance.value =
    Number(data.balance || 0)
}


async function loadFinance() {

  financeList.value =
    await getFinanceList()

}


function openCreate() {

  editId.value = null

  form.value = {
    type: 'income',
    amount: 0,
    description: '',
    status: 'completed'
  }

  dialogVisible.value = true

}


function editItem(
  row: FinanceRecord
) {

  editId.value =
    row.id || null

  form.value = {
    type: String(row.type),
    amount: Number(row.amount),
    description: row.description || '',
    status: row.status
  }

  dialogVisible.value = true

}


async function saveFinance() {

  if (!form.value.type) {
    return
  }

  if (editId.value) {

    await updateFinance(
      editId.value,
      form.value
    )

  } else {

    await createFinance(
      form.value
    )

  }

  dialogVisible.value = false

  editId.value = null

  await loadFinance()

  await loadStatistics()

}


async function deleteItem(
  id: number
) {

  await deleteFinance(id)

  await loadFinance()

  await loadStatistics()

}


onMounted(async () => {

  await loadFinance()

  await loadStatistics()

})

</script>


<style scoped>

.page-container {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.summary {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-bottom: 20px;
}

.summary-title {
  font-size: 14px;
  color: #909399;
  margin-bottom: 10px;
}

.summary-income {
  font-size: 26px;
  font-weight: bold;
  color: #67c23a;
}

.summary-expense {
  font-size: 26px;
  font-weight: bold;
  color: #f56c6c;
}

.summary-balance {
  font-size: 26px;
  font-weight: bold;
  color: #409eff;
}

</style>