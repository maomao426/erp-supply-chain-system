<template>
  <el-card>
    <div ref="chartRef" style="height: 400px;"></div>
  </el-card>
</template>

<script setup lang="ts">

import { onMounted, ref } from 'vue'
import * as echarts from 'echarts'


const chartRef = ref()


onMounted(() => {

  const chart = echarts.init(chartRef.value)


  chart.setOption({

    title: {
      text: '经营数据分析'
    },

    tooltip: {},

    xAxis: {
      type: 'category',
      data: [
        '销售',
        '采购',
        '收入',
        '支出'
      ]
    },


    yAxis: {
      type: 'value'
    },


    series: [
      {
        name: '金额',
        type: 'bar',
        data: [
          2200,
          5000,
          500,
          200
        ]
      }
    ]

  })


})


</script>