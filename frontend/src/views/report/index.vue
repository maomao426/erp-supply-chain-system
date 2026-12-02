<template>
  <div class="page-container">

    <!-- 页面标题 -->
    <el-card class="header-card">
      <div class="page-header">

        <div>
          <h2>报表统计</h2>
          <p>企业经营数据综合分析</p>
        </div>

        <el-button
          type="primary"
          :loading="loading"
          @click="loadStatistics"
        >
          刷新数据
        </el-button>

      </div>
    </el-card>


    <!-- 核心指标 -->
    <div class="statistics-grid">

      <el-card
        shadow="hover"
        class="statistics-card"
      >
        <div class="card-title">
          总销售额
        </div>

        <div class="card-value sales-value">
          ¥ {{ formatMoney(statistics.total_sales) }}
        </div>

        <div class="card-description">
          销售订单总金额
        </div>
      </el-card>


      <el-card
        shadow="hover"
        class="statistics-card"
      >
        <div class="card-title">
          总采购额
        </div>

        <div class="card-value purchase-value">
          ¥ {{ formatMoney(statistics.total_purchases) }}
        </div>

        <div class="card-description">
          采购订单总金额
        </div>
      </el-card>


      <el-card
        shadow="hover"
        class="statistics-card"
      >
        <div class="card-title">
          总收入
        </div>

        <div class="card-value income-value">
          ¥ {{ formatMoney(statistics.total_income) }}
        </div>

        <div class="card-description">
          财务收入
        </div>
      </el-card>


      <el-card
        shadow="hover"
        class="statistics-card"
      >
        <div class="card-title">
          总支出
        </div>

        <div class="card-value expense-value">
          ¥ {{ formatMoney(statistics.total_expense) }}
        </div>

        <div class="card-description">
          财务支出
        </div>
      </el-card>


      <el-card
        shadow="hover"
        class="statistics-card"
      >
        <div class="card-title">
          当前余额
        </div>

        <div class="card-value balance-value">
          ¥ {{ formatMoney(statistics.balance) }}
        </div>

        <div class="card-description">
          收入减去支出
        </div>
      </el-card>

    </div>


    <!-- 图表区域 -->
    <div class="charts-grid">

      <!-- 销售 / 采购 -->
      <el-card class="chart-card">

        <template #header>
          <div class="chart-title">
            销售额与采购额对比
          </div>
        </template>

        <div
          ref="salesPurchaseChartRef"
          class="chart"
        />

      </el-card>


      <!-- 收入 / 支出 -->
      <el-card class="chart-card">

        <template #header>
          <div class="chart-title">
            收入与支出分析
          </div>
        </template>

        <div
          ref="incomeExpenseChartRef"
          class="chart"
        />

      </el-card>

    </div>


    <!-- 经营数据 -->
    <el-card class="detail-card">

      <template #header>
        <div class="detail-header">
          经营数据明细
        </div>
      </template>

      <el-table
        :data="detailList"
        border
        stripe
        style="width: 100%"
      >

        <el-table-column
          prop="name"
          label="统计项目"
          min-width="200"
        />

        <el-table-column
          label="金额"
          min-width="200"
        >

          <template #default="scope">

            ¥ {{ formatMoney(scope.row.value) }}

          </template>

        </el-table-column>


        <el-table-column
          prop="description"
          label="说明"
        />

      </el-table>

    </el-card>


    <!-- 加载错误 -->
    <el-alert
      v-if="errorMessage"
      class="error-alert"
      title="数据加载失败"
      :description="errorMessage"
      type="error"
      show-icon
    />

  </div>
</template>


<script setup lang="ts">

import {
  ref,
  computed,
  onMounted,
  onBeforeUnmount,
  nextTick
} from 'vue'

import * as echarts from 'echarts'


interface ReportStatistics {

  total_sales: number

  total_purchases: number

  total_income: number

  total_expense: number

  balance: number

}


const loading = ref(false)

const errorMessage = ref('')


const statistics = ref<ReportStatistics>({

  total_sales: 0,

  total_purchases: 0,

  total_income: 0,

  total_expense: 0,

  balance: 0

})


/*
 * 图表 DOM
 */

const salesPurchaseChartRef =
  ref<HTMLElement | null>(null)

const incomeExpenseChartRef =
  ref<HTMLElement | null>(null)


let salesPurchaseChart:
  echarts.ECharts | null = null

let incomeExpenseChart:
  echarts.ECharts | null = null


/*
 * 获取 Token
 */

function getToken(): string {

  const userStorage =
    localStorage.getItem('user')

  if (!userStorage) {

    return ''

  }

  try {

    const user =
      JSON.parse(userStorage)

    return user.token || ''

  } catch {

    return ''

  }

}


/*
 * 金额格式化
 */

function formatMoney(
  value: number
): string {

  return Number(
    value || 0
  ).toFixed(2)

}


/*
 * 获取统计数据
 */

async function loadStatistics() {

  loading.value = true

  errorMessage.value = ''

  try {

    const token =
      getToken()


    const response =
      await fetch(
        'http://localhost:8000/api/report/statistics',
        {
          method: 'GET',

          headers: {
            'Content-Type':
              'application/json',

            Authorization:
              `Bearer ${token}`
          }
        }
      )


    if (!response.ok) {

      throw new Error(
        `请求失败：${response.status}`
      )

    }


    const data =
      await response.json()


    statistics.value = {

      total_sales:
        Number(
          data.total_sales || 0
        ),

      total_purchases:
        Number(
          data.total_purchases || 0
        ),

      total_income:
        Number(
          data.total_income || 0
        ),

      total_expense:
        Number(
          data.total_expense || 0
        ),

      balance:
        Number(
          data.balance || 0
        )

    }


    await nextTick()

    initCharts()

  } catch (error) {

    console.error(
      '报表统计加载失败:',
      error
    )

    errorMessage.value =
      '无法获取报表统计数据，请检查后端服务。'

  } finally {

    loading.value = false

  }

}


/*
 * 初始化销售采购图
 */

function initSalesPurchaseChart() {

  if (
    !salesPurchaseChartRef.value
  ) {

    return

  }


  if (salesPurchaseChart) {

    salesPurchaseChart.dispose()

  }


  salesPurchaseChart =
    echarts.init(
      salesPurchaseChartRef.value
    )


  salesPurchaseChart.setOption({

    tooltip: {
      trigger: 'axis'
    },

    legend: {
      data: [
        '销售额',
        '采购额'
      ]
    },

    xAxis: {

      type: 'category',

      data: [
        '经营数据'
      ]

    },

    yAxis: {

      type: 'value',

      axisLabel: {

        formatter: '¥ {value}'

      }

    },

    series: [

      {

        name: '销售额',

        type: 'bar',

        data: [
          statistics.value.total_sales
        ],

        barWidth: 50

      },

      {

        name: '采购额',

        type: 'bar',

        data: [
          statistics.value.total_purchases
        ],

        barWidth: 50

      }

    ]

  })

}


/*
 * 初始化收入支出图
 */

function initIncomeExpenseChart() {

  if (
    !incomeExpenseChartRef.value
  ) {

    return

  }


  if (incomeExpenseChart) {

    incomeExpenseChart.dispose()

  }


  incomeExpenseChart =
    echarts.init(
      incomeExpenseChartRef.value
    )


  incomeExpenseChart.setOption({

    tooltip: {

      trigger: 'item',

      formatter:
        '{b}: ¥ {c}'

    },

    legend: {

      bottom: 0

    },

    series: [

      {

        name: '财务统计',

        type: 'pie',

        radius: [
          '45%',
          '70%'
        ],

        avoidLabelOverlap: true,

        itemStyle: {

          borderRadius: 8,

          borderColor: '#fff',

          borderWidth: 2

        },

        label: {

          formatter:
            '{b}\n¥ {c}'

        },

        data: [

          {

            value:
              statistics.value.total_income,

            name: '收入'

          },

          {

            value:
              statistics.value.total_expense,

            name: '支出'

          }

        ]

      }

    ]

  })

}


/*
 * 初始化所有图表
 */

function initCharts() {

  initSalesPurchaseChart()

  initIncomeExpenseChart()

}


/*
 * 浏览器窗口变化
 */

function handleResize() {

  salesPurchaseChart?.resize()

  incomeExpenseChart?.resize()

}


/*
 * 明细数据
 */

const detailList = computed(() => [

  {

    name: '总销售额',

    value:
      statistics.value.total_sales,

    description:
      '销售订单总金额'

  },

  {

    name: '总采购额',

    value:
      statistics.value.total_purchases,

    description:
      '采购订单总金额'

  },

  {

    name: '总收入',

    value:
      statistics.value.total_income,

    description:
      '财务收入总金额'

  },

  {

    name: '总支出',

    value:
      statistics.value.total_expense,

    description:
      '财务支出总金额'

  },

  {

    name: '余额',

    value:
      statistics.value.balance,

    description:
      '收入减去支出'

  }

])


/*
 * 页面加载
 */

onMounted(() => {

  loadStatistics()

  window.addEventListener(
    'resize',
    handleResize
  )

})


/*
 * 页面销毁
 */

onBeforeUnmount(() => {

  window.removeEventListener(
    'resize',
    handleResize
  )


  salesPurchaseChart?.dispose()

  incomeExpenseChart?.dispose()

})

</script>


<style scoped>

.page-container {
  padding: 20px;
}


/* 页面标题 */

.header-card {
  margin-bottom: 20px;
}


.page-header {

  display: flex;

  align-items: center;

  justify-content: space-between;

}


.page-header h2 {

  margin: 0 0 8px 0;

  font-size: 22px;

  font-weight: 600;

}


.page-header p {

  margin: 0;

  color: #909399;

  font-size: 14px;

}


/* 统计卡片 */

.statistics-grid {

  display: grid;

  grid-template-columns:
    repeat(5, minmax(0, 1fr));

  gap: 20px;

  margin-bottom: 20px;

}


.statistics-card {

  min-height: 150px;

  display: flex;

  flex-direction: column;

  justify-content: center;

}


.card-title {

  font-size: 15px;

  color: #909399;

  margin-bottom: 15px;

}


.card-value {

  font-size: 26px;

  font-weight: 700;

  margin-bottom: 12px;

}


.card-description {

  font-size: 13px;

  color: #909399;

}


.sales-value {

  color: #409eff;

}


.purchase-value {

  color: #e6a23c;

}


.income-value {

  color: #67c23a;

}


.expense-value {

  color: #f56c6c;

}


.balance-value {

  color: #409eff;

}


/* 图表 */

.charts-grid {

  display: grid;

  grid-template-columns:
    repeat(2, minmax(0, 1fr));

  gap: 20px;

  margin-bottom: 20px;

}


.chart-card {

  min-height: 400px;

}


.chart-title {

  font-size: 16px;

  font-weight: 600;

}


.chart {

  width: 100%;

  height: 340px;

}


/* 明细 */

.detail-card {

  margin-bottom: 20px;

}


.detail-header {

  font-size: 16px;

  font-weight: 600;

}


/* 错误 */

.error-alert {

  margin-top: 20px;

}


/* 响应式 */

@media (max-width: 1200px) {

  .statistics-grid {

    grid-template-columns:
      repeat(3, minmax(0, 1fr));

  }

}


@media (max-width: 900px) {

  .charts-grid {

    grid-template-columns:
      1fr;

  }

}


@media (max-width: 768px) {

  .statistics-grid {

    grid-template-columns:
      1fr;

  }

}

</style>