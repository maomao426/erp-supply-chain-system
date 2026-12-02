<template>
  <div class="dashboard-page">
    <el-row :gutter="20">
      <el-col :span="6" v-for="stat in stats" :key="stat.title">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-content">
            <div class="stat-info">
              <p class="stat-title">{{ stat.title }}</p>
              <p class="stat-value">{{ stat.value }}</p>
              <p class="stat-desc">
                <span :class="stat.trend > 0 ? 'trend-up' : 'trend-down'">
                  {{ stat.trend > 0 ? '+' : '' }}{{ stat.trend }}%
                </span>
                较上周
              </p>
            </div>
            <el-icon :size="48" :color="stat.color">
              <component :is="stat.icon" />
            </el-icon>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="16">
        <el-card shadow="hover">
          <template #header>
            <span>销售趋势</span>
          </template>
          <div ref="chartRef" style="height: 300px"></div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover">
          <template #header>
            <span>待办事项</span>
          </template>
          <el-timeline>
            <el-timeline-item timestamp="2026-07-28">
              采购订单 PO-20260728 需要审批
            </el-timeline-item>
            <el-timeline-item timestamp="2026-07-27">
              库存预警：商品 A001 库存不足
            </el-timeline-item>
            <el-timeline-item timestamp="2026-07-26">
              财务报表已生成
            </el-timeline-item>
          </el-timeline>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import * as echarts from 'echarts'

const chartRef = ref<HTMLElement>()

const stats = [
  { title: '今日销售额', value: '¥128,560', trend: 12.5, icon: 'Money', color: '#67c23a' },
  { title: '待处理订单', value: '23', trend: -5.2, icon: 'ShoppingCart', color: '#e6a23c' },
  { title: '库存商品', value: '1,256', trend: 2.1, icon: 'Box', color: '#409eff' },
  { title: '活跃客户', value: '89', trend: 8.3, icon: 'Avatar', color: '#f56c6c' },
]

onMounted(() => {
  if (chartRef.value) {
    const chart = echarts.init(chartRef.value)
    chart.setOption({
      tooltip: { trigger: 'axis' },
      xAxis: { type: 'category', data: ['周一', '周二', '周三', '周四', '周五', '周六', '周日'] },
      yAxis: { type: 'value' },
      series: [
        {
          name: '销售额',
          type: 'line',
          smooth: true,
          data: [82000, 93000, 90000, 93000, 129000, 133000, 132000],
          areaStyle: { opacity: 0.3 },
        },
      ],
    })
  }
})
</script>

<style lang="scss" scoped>
.stat-card {
  .stat-content {
    display: flex;
    align-items: center;
    justify-content: space-between;
  }

  .stat-info {
    .stat-title {
      font-size: 14px;
      color: var(--text-secondary);
      margin-bottom: 8px;
    }

    .stat-value {
      font-size: 24px;
      font-weight: bold;
      color: var(--text-primary);
      margin-bottom: 4px;
    }

    .stat-desc {
      font-size: 12px;
      color: var(--text-secondary);

      .trend-up {
        color: var(--success-color);
      }

      .trend-down {
        color: var(--danger-color);
      }
    }
  }
}
</style>
