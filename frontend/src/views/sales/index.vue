﻿<template>
  <div class="page-container">

    <el-card>

      <template #header>
        <div class="card-header">

          <span>销售管理</span>

          <el-button
            v-if="hasPermission('sales:create')"
            type="primary"
            size="small"
            @click="openCreate"
          >
            新建销售单
          </el-button>

        </div>
      </template>


      <el-table
        :data="sales"
        border
      >

        <el-table-column
          prop="id"
          label="ID"
          width="80"
        />

        <el-table-column
          prop="order_no"
          label="订单号"
        />

        <el-table-column
          prop="customer_name"
          label="客户"
        />

        <el-table-column
          prop="amount"
          label="金额"
        />

        <el-table-column
          prop="status"
          label="状态"
        />

        <el-table-column
          prop="created_time"
          label="创建时间"
        />


        <el-table-column label="操作">

          <template #default="scope">

            <el-button
              v-if="hasPermission('sales:update')"
              type="primary"
              size="small"
              @click="openEdit(scope.row)"
            >
              编辑
            </el-button>


            <el-button
              v-if="hasPermission('sales:delete')"
              type="danger"
              size="small"
              @click="deleteSale(scope.row.id)"
            >
              删除
            </el-button>

          </template>

        </el-table-column>


      </el-table>

      
<el-pagination
  v-model:current-page="page"
  v-model:page-size="pageSize"
  :total="total"
  layout="total, sizes, prev, pager, next"
  @current-change="getSales"
  @size-change="getSales"
/>


      <!-- 新建销售弹窗 -->

      <el-dialog
        v-model="dialogVisible"
        title="新建销售单"
      >

        <el-form :model="form" :rules="rules">

          <el-form-item label="订单号">

            <el-input
              v-model="form.order_no"
            />

          </el-form-item>



          <el-form-item label="客户名称">

            <el-input
              v-model="form.customer_name"
            />

          </el-form-item>



          <el-form-item label="金额">

            <el-input
              v-model="form.amount"
            />

          </el-form-item>



          <el-form-item label="状态">

            <el-input
              v-model="form.status"
            />

          </el-form-item>


        </el-form>


        <template #footer>

          <el-button
            @click="dialogVisible=false"
          >
            取消
          </el-button>


          <el-button
            type="primary"
            @click="createSale"
          >
            提交
          </el-button>


        </template>


      </el-dialog>




      <!-- 编辑销售弹窗 -->


      <el-dialog
        v-model="editDialogVisible"
        title="编辑销售单"
      >


        <el-form :model="editData" :rules="editRules">


          <el-form-item label="订单号">

            <el-input
              v-model="editData.order_no"
            />

          </el-form-item>



          <el-form-item label="客户名称">

            <el-input
              v-model="editData.customer_name"
            />

          </el-form-item>



          <el-form-item label="金额">

            <el-input
              v-model="editData.amount"
            />

          </el-form-item>



          <el-form-item label="状态">

            <el-input
              v-model="editData.status"
            />

          </el-form-item>


        </el-form>



        <template #footer>


          <el-button
            @click="editDialogVisible=false"
          >
            取消
          </el-button>


          <el-button
            type="primary"
            @click="updateSale"
          >
            保存
          </el-button>


        </template>


      </el-dialog>


    </el-card>

  </div>

</template>



<script setup lang="ts">

import { ref,onMounted } from 'vue'

import { hasPermission } from '@/utils/permission'

import request from '@/utils/request'

import { ElMessageBox } from 'element-plus'

const sales = ref([])

const total = ref(0)

const page = ref(1)

const pageSize = ref(10)

const dialogVisible = ref(false)


const editDialogVisible = ref(false)



const form = ref({

  order_no:'',

  customer_name:'',

  amount:0,

  status:'pending'

})

const rules = {

  order_no:[
    {
      required:true,
      message:'请输入订单号',
      trigger:'blur'
    }
  ],

  customer_name:[
    {
      required:true,
      message:'请输入客户名称',
      trigger:'blur'
    }
  ],

  amount:[
    {
      required:true,
      message:'请输入金额',
      trigger:'blur'
    }
  ]

}

const editData = ref({

  id:0,

  order_no:'',

  customer_name:'',

  amount:0,

  status:''

})

const editRules = {

  order_no:[
    {
      required:true,
      message:'请输入订单号',
      trigger:'blur'
    }
  ],

  customer_name:[
    {
      required:true,
      message:'请输入客户名称',
      trigger:'blur'
    }
  ],

  amount:[
    {
      required:true,
      message:'请输入金额',
      trigger:'blur'
    }
  ]

}




// 获取列表

const getSales = async () => {

  const res = await request.get('/sales', {
    params: {
      page: page.value,
      page_size: pageSize.value
    }
  })

  sales.value = res.data.items

  total.value = res.data.total

}




// 新建

const openCreate=()=>{

  dialogVisible.value=true

}



const createSale = async()=>{

  if(
    !form.value.order_no ||
    !form.value.customer_name ||
    !form.value.amount
  ){

    return

  }


  await request.post(
    '/sales',
    form.value
  )


  dialogVisible.value=false


  await getSales()

}




// 删除

const deleteSale = async(id:number)=>{

  try {

    await ElMessageBox.confirm(
      '确认删除该销售单吗？',
      '删除确认',
      {
        confirmButtonText:'确定',
        cancelButtonText:'取消',
        type:'warning'
      }
    )


    await request.delete(
      `/sales/${id}`
    )


    await getSales()


  } catch {

    console.log('取消删除')

  }

}




// 编辑

const openEdit=(row:any)=>{


  console.log("编辑数据:",row)


  editData.value={
    ...row
  }


  editDialogVisible.value=true


}



const updateSale = async()=>{

  if(
    !editData.value.order_no ||
    !editData.value.customer_name ||
    !editData.value.amount
  ){

    return

  }


  await request.put(

    `/sales/${editData.value.id}`,

    editData.value

  )


  editDialogVisible.value=false


  await getSales()

}




onMounted(()=>{

  getSales()

})


</script>



<style scoped>

.card-header{

  display:flex;

  align-items:center;

  justify-content:space-between;

}

</style>