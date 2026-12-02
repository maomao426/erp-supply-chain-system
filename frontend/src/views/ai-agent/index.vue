<template>

  <div class="page-container">


    <el-card>


      <template #header>

        <div class="header">

          <span>
            AI Agent 经营分析
          </span>


          <el-button
            type="primary"
            :loading="loading"
            @click="loadAgent"
          >

            重新分析

          </el-button>


        </div>

      </template>



      <el-alert

        title="AI Agent 分析报告"

        type="info"

        :closable="false"

      />



      <el-divider />



      <el-card
        shadow="hover"
        class="report-card"
      >


        <div class="report-content">

          {{ report }}


        </div>


      </el-card>



    </el-card>


  </div>

</template>



<script setup lang="ts">


import {

  ref,

  onMounted

} from 'vue'



import request from '@/api/request'



const loading = ref(false)



const report = ref("")





async function loadAgent(){


  loading.value = true


  try{


    const res = await request.get(
      '/ai-agent/analysis'
    )



    report.value =
      res.advice?.[0] || ""



  }

  finally{


    loading.value = false


  }


}





onMounted(()=>{


  loadAgent()


})



</script>




<style scoped>


.page-container{

  padding:20px;

}



.header{

  display:flex;

  justify-content:space-between;

  align-items:center;

}



.report-card{

  margin-top:20px;

}



.report-content{


  white-space:pre-wrap;


  line-height:1.8;


  font-size:16px;


}



</style>