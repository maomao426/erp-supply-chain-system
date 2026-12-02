<template>
  <el-card>
    <div ref="chartRef" style="height:400px;"></div>
  </el-card>
</template>


<script setup lang="ts">

import { onMounted, ref } from 'vue'
import * as echarts from 'echarts'


const chartRef = ref()


onMounted(()=>{


  const chart = echarts.init(
    chartRef.value
  )


  chart.setOption({

    title:{
      text:'销售采购趋势'
    },


    tooltip:{
      trigger:'axis'
    },


    legend:{
      data:[
        '销售金额',
        '采购金额'
      ]
    },


    xAxis:{
      type:'category',
      data:[
        '1月',
        '2月',
        '3月',
        '4月',
        '5月'
      ]
    },


    yAxis:{
      type:'value'
    },


    series:[

      {
        name:'销售金额',
        type:'line',
        data:[
          200,
          450,
          700,
          900,
          1200
        ]
      },


      {
        name:'采购金额',
        type:'line',
        data:[
          300,
          600,
          1000,
          1300,
          1600
        ]
      }

    ]

  })


})


</script>