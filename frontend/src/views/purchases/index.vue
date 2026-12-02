<template>
  <div class="page-container">

    <el-card>

      <template #header>

        <div class="card-header">

          <span>采购管理</span>


          <el-button
            v-if="hasPermission('purchase:create')"
            type="primary"
            size="small"
            @click="openCreate"
          >
            新建采购单
          </el-button>
        <el-dialog
  v-model="editDialogVisible"
  title="编辑采购单"
>


  <el-form :model="editData">


    <el-form-item label="采购单号">

      <el-input v-model="editData.order_no"/>

    </el-form-item>


    <el-form-item label="供应商">

      <el-input v-model="editData.supplier_name"/>

    </el-form-item>


    <el-form-item label="金额">

      <el-input v-model="editData.amount"/>

    </el-form-item>


    <el-form-item label="状态">

      <el-input v-model="editData.status"/>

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
      @click="updatePurchase"
    >
      保存
    </el-button>


  </template>


</el-dialog>

        </div>

      </template>


      <el-table
        :data="purchases"
        border
      >

        <el-table-column
          prop="id"
          label="ID"
          width="80"
        />


        <el-table-column
          prop="order_no"
          label="采购单号"
        />


        <el-table-column
          prop="supplier_name"
          label="供应商"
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
              v-if="hasPermission('purchase:update')"
              type="primary"
              size="small"
              @click="openEdit(scope.row)"
            >
              编辑
            </el-button>



            <el-button
              v-if="hasPermission('purchase:delete')"
              type="danger"
              size="small"
              @click="deletePurchase(scope.row.id)"
            >
              删除
            </el-button>


          </template>


        </el-table-column>


      </el-table>


    </el-card>



    <el-dialog
      v-model="dialogVisible"
      title="新建采购单"
    >


      <el-form :model="form">


        <el-form-item label="采购单号">

          <el-input v-model="form.order_no"/>

        </el-form-item>



        <el-form-item label="供应商">

          <el-input v-model="form.supplier_name"/>

        </el-form-item>



        <el-form-item label="金额">

          <el-input v-model="form.amount"/>

        </el-form-item>



      </el-form>


      <template #footer>

        <el-button @click="dialogVisible=false">
          取消
        </el-button>


        <el-button
          type="primary"
          @click="createPurchase"
        >
          提交
        </el-button>


      </template>


    </el-dialog>



  </div>
</template>



<script setup lang="ts">

import { ref,onMounted } from 'vue'

import { ElMessage, ElMessageBox } from 'element-plus'

import request from '@/utils/request'

import { hasPermission } from '@/utils/permission'



const purchases = ref([])



const dialogVisible = ref(false)

const editDialogVisible = ref(false)


const editData = ref({

  id:0,

  order_no:'',

  supplier_name:'',

  amount:0,

  status:'pending'

})



const form = ref({

  order_no:'',

  supplier_name:'',

  amount:0,

  status:'pending'

})



const getPurchases = async()=>{


  const res = await request.get('/purchases')


  purchases.value = res.data.items


}



const openCreate = ()=>{

  dialogVisible.value=true

}



const createPurchase = async()=>{

  try {

    await request.post(
      '/purchases',
      form.value
    )


    dialogVisible.value=false


    form.value = {
      order_no:'',
      supplier_name:'',
      amount:0,
      status:'pending'
    }


    await getPurchases()


  } catch(error){

    console.error(
      "创建采购失败:",
      error
    )

  }

}



const deletePurchase = async(id:number)=>{


  try {


    await ElMessageBox.confirm(
      '确认删除该采购单吗？',
      '提示',
      {
        confirmButtonText:'确认',
        cancelButtonText:'取消',
        type:'warning',
      }
    )


    await request.delete(
      `/purchases/${id}`
    )


    ElMessage.success(
      '删除成功'
    )


    await getPurchases()



  } catch(error){


    if(error !== 'cancel'){

      ElMessage.error(
        '删除失败'
      )

    }


  }


}

const updatePurchase = async()=>{


  try {


    await request.put(
      `/purchases/${editData.value.id}`,
      editData.value
    )


    editDialogVisible.value = false


    await getPurchases()


  } catch(error){

    console.error(
      "修改采购失败:",
      error
    )

  }


}


const openEdit = (row:any)=>{


  console.log("编辑采购:",row)


  editData.value = {
    ...row
  }


  editDialogVisible.value = true


}



onMounted(()=>{

  getPurchases()

})


</script>



<style scoped>

.card-header{

  display:flex;

  justify-content:space-between;

  align-items:center;

}

</style>