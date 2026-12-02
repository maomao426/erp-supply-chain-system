<template>
  <div class="page-container">

    <el-card>
      <template #header>
        <div class="card-header">
          <span>AI 经营分析</span>
          <el-button
            type="primary"
            :loading="loading"
            @click="loadAnalysis"
          >
            刷新分析
          </el-button>
        </div>
      </template>

      <el-row :gutter="20">

        <el-col :span="6">
          <el-card shadow="hover">
            <div class="title">销售总额</div>
            <div class="value income">
              ¥{{ data.sales.total_amount.toFixed(2) }}
            </div>
            <div class="desc">
              {{ data.sales.order_count }} 笔销售订单
            </div>
          </el-card>
        </el-col>

        <el-col :span="6">
          <el-card shadow="hover">
            <div class="title">采购总额</div>
            <div class="value expense">
              ¥{{ data.purchases.total_amount.toFixed(2) }}
            </div>
            <div class="desc">
              {{ data.purchases.order_count }} 笔采购订单
            </div>
          </el-card>
        </el-col>

        <el-col :span="6">
          <el-card shadow="hover">
            <div class="title">财务收入</div>
            <div class="value income">
              ¥{{ data.finance.total_income.toFixed(2) }}
            </div>
            <div class="desc">
              财务余额 ¥{{ data.finance.balance.toFixed(2) }}
            </div>
          </el-card>
        </el-col>

        <el-col :span="6">
          <el-card shadow="hover">
            <div class="title">财务状态</div>
            <div class="value">
              <el-tag
                :type="data.finance.health === '正常' ? 'success' : 'warning'"
                size="large"
              >
                {{ data.finance.health }}
              </el-tag>
            </div>
            <div class="desc">
              采购/销售比 {{ data.analysis.purchase_sales_ratio }}
            </div>
          </el-card>
        </el-col>

      </el-row>

      <el-divider />

      <el-alert
        title="AI 经营分析"
        type="info"
        :closable="false"
      >
        当前销售额 ¥{{ data.sales.total_amount.toFixed(2) }}，
        采购额 ¥{{ data.purchases.total_amount.toFixed(2) }}。
        财务收入 ¥{{ data.finance.total_income.toFixed(2) }}，
        支出 ¥{{ data.finance.total_expense.toFixed(2) }}，
        当前余额 ¥{{ data.finance.balance.toFixed(2) }}。
      </el-alert>


      <!-- 新增图表 -->

  <el-divider />

  <BusinessChart />

  <el-divider />
  <TrendChart />

  <el-divider />
  <AdviceCard :advice="data.advice" />

    </el-card>

  </div>
</template>

<script setup lang="ts">

import { onMounted, reactive, ref } from 'vue'

import BusinessChart from './components/BusinessChart.vue'

import TrendChart from './components/TrendChart.vue'

import AdviceCard from './components/AdviceCard.vue'

import {
  getAIAnalysis,
  type AIAnalysisData
} from '@/api/ai'


const loading = ref(false)


const data = reactive<AIAnalysisData>({
  sales: {
    total_amount: 0,
    order_count: 0
  },

  purchases: {
    total_amount: 0,
    order_count: 0
  },

  finance: {
    total_income: 0,
    total_expense: 0,
    balance: 0,
    health: '正常'
  },

  analysis: {
  purchase_sales_ratio: 0
},

advice: []

})


async function loadAnalysis() {

  loading.value = true

  try {

    const result = await getAIAnalysis()

    Object.assign(
      data,
      result
    )

  } finally {

    loading.value = false

  }

}


onMounted(() => {

  loadAnalysis()

})

</script>

<style scoped>

.page-container {
  padding: 20px;
}

.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.title {
  color: #909399;
  font-size: 14px;
  margin-bottom: 12px;
}

.value {
  font-size: 26px;
  font-weight: bold;
}

.income {
  color: #67c23a;
}

.expense {
  color: #f56c6c;
}

.desc {
  margin-top: 10px;
  color: #909399;
  font-size: 13px;
}

</style>