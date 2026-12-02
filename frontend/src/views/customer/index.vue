<template>
  <div class="page-container">

    <el-card>

      <template #header>
        <div class="card-header">

          <span>客户管理</span>

          <el-button
            type="primary"
            size="small"
            @click="openDialog"
          >
            新增客户
          </el-button>

        </div>
      </template>


      <el-table
        v-if="customers.length"
        :data="customers"
        border
        style="width:100%"
      >

        <el-table-column
          prop="id"
          label="ID"
          width="80"
        />

        <el-table-column
          prop="name"
          label="客户名称"
        />

        <el-table-column
          prop="code"
          label="客户编码"
        />

        <el-table-column
          prop="contact_name"
          label="联系人"
        />

        <el-table-column
          prop="phone"
          label="联系电话"
        />

        <el-table-column
          prop="address"
          label="地址"
        />

        <el-table-column
          prop="level"
          label="客户等级"
        />

        <el-table-column
          prop="status"
          label="状态"
        />


        <el-table-column
          label="操作"
          width="150"
        >

          <template #default="scope">

            <el-button
              type="primary"
              size="small"
              @click="editCustomer(scope.row)"
            >
              编辑
            </el-button>


            <el-button
              type="danger"
              size="small"
              @click="handleDelete(scope.row.id)"
            >
              删除
            </el-button>


          </template>

        </el-table-column>


      </el-table>


      <el-empty
        v-else
        description="暂无客户数据"
      />


    </el-card>



    <el-dialog
      v-model="dialogVisible"
      title="客户信息"
      width="500px"
    >


      <el-form
        :model="form"
        label-width="90px"
      >


        <el-form-item label="名称">
          <el-input v-model="form.name"/>
        </el-form-item>


        <el-form-item label="编码">
          <el-input v-model="form.code"/>
        </el-form-item>


        <el-form-item label="联系人">
          <el-input v-model="form.contact_name"/>
        </el-form-item>


        <el-form-item label="电话">
          <el-input v-model="form.phone"/>
        </el-form-item>


        <el-form-item label="地址">
          <el-input v-model="form.address"/>
        </el-form-item>


        <el-form-item label="等级">

          <el-select v-model="form.level">

            <el-option
              label="普通客户"
              value="normal"
            />

            <el-option
              label="VIP客户"
              value="vip"
            />

          </el-select>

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
          @click="submit"
        >
          保存
        </el-button>


      </template>


    </el-dialog>


  </div>
</template>



<script setup lang="ts">

import { ref,onMounted } from "vue"

import {
  ElMessage,
  ElMessageBox
} from "element-plus"

import {
  getCustomers,
  createCustomer,
  updateCustomer,
  deleteCustomer as deleteCustomerApi,
  type Customer
} from '@/api/customer'



const customers = ref<Customer[]>([])


const dialogVisible = ref(false)


const editMode = ref(false)


const currentId = ref<number | null>(null)



const form = ref({

  name:"",

  code:"",

  contact_name:"",

  phone:"",

  address:"",

  level:"normal",

  status:"active"

})



// 获取客户列表

const loadCustomers = async()=>{

  const res:any = await getCustomers()


  customers.value = res

}



// 打开新增

const openDialog = ()=>{


  editMode.value=false

  currentId.value=null


  form.value={

    name:"",

    code:"",

    contact_name:"",

    phone:"",

    address:"",

    level:"normal",

    status:"active"

  }


  dialogVisible.value=true

}



// 编辑

const editCustomer=(row:Customer)=>{


  editMode.value=true


  currentId.value=row.id


  form.value={

    name:row.name,

    code:row.code,

    contact_name:row.contact_name,

    phone:row.phone,

    address:row.address,

    level:row.level,

    status:row.status

  }


  dialogVisible.value=true


}



// 保存

const submit=async()=>{


  if(editMode.value && currentId.value){


    await updateCustomer(
      currentId.value,
      form.value
    )


    ElMessage.success(
      "修改成功"
    )


  }else{


    await createCustomer(
      form.value as Customer
    )


    ElMessage.success(
      "创建成功"
    )


  }


  dialogVisible.value=false


  loadCustomers()


}



// 删除

const handleDelete=async(id:number)=>{


  try{


    await ElMessageBox.confirm(

      "确定删除该客户吗？",
      "提示",

      {
        type:"warning"
      }

    )


    await deleteCustomerApi(id)


    ElMessage.success(
      "删除成功"
    )


    loadCustomers()


  }catch(e){}


}



onMounted(()=>{

  loadCustomers()

})


</script>



<style scoped>

.card-header {

  display:flex;

  align-items:center;

  justify-content:space-between;

}

</style>