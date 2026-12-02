<template>
  <div class="page-container">

    <el-card>

      <template #header>
        <div class="card-header">

          <span>供应商管理</span>

          <el-button
            type="primary"
            size="small"
            @click="openDialog"
          >
            新增供应商
          </el-button>

        </div>
      </template>


      <el-table
        v-if="suppliers.length"
        :data="suppliers"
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
          label="供应商名称"
        />


        <el-table-column
          prop="code"
          label="供应商编码"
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
          prop="status"
          label="状态"
        />


        <el-table-column
          label="操作"
          width="180"
        >

          <template #default="scope">

            <el-button
              type="primary"
              size="small"
              @click="editSupplier(scope.row)"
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
        description="暂无供应商数据"
      />

      <el-pagination

  v-if="total"

  style="margin-top:20px"

  background

  layout="total, prev, pager, next"

  :total="total"

  :current-page="page"

  :page-size="pageSize"

  @current-change="handlePageChange"

/>
    </el-card>

<div class="search-bar">

  <el-input
    v-model="keyword"
    placeholder="供应商名称/编码"
    style="width:250px"
  />

  <el-button
    type="primary"
    @click="loadSuppliers"
  >
    搜索
  </el-button>

</div>

    <!-- 新增/编辑弹窗 -->

    <el-dialog
      v-model="dialogVisible"
      :title="editMode ? '编辑供应商' : '新增供应商'"
      width="500px"
    >


      <el-form
        :model="form"
        label-width="90px"
      >


        <el-form-item label="名称">

          <el-input
            v-model="form.name"
          />

        </el-form-item>



        <el-form-item label="编码">

          <el-input
            v-model="form.code"
          />

        </el-form-item>



        <el-form-item label="联系人">

          <el-input
            v-model="form.contact_name"
          />

        </el-form-item>



        <el-form-item label="电话">

          <el-input
            v-model="form.phone"
          />

        </el-form-item>



        <el-form-item label="地址">

          <el-input
            v-model="form.address"
          />

        </el-form-item>



        <el-form-item label="状态">

          <el-select
            v-model="form.status"
          >

            <el-option
              label="正常"
              value="active"
            />

            <el-option
              label="停用"
              value="inactive"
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


import {
  onMounted,
  ref
} from 'vue'


import {
  ElMessage,
  ElMessageBox
} from 'element-plus'


import {
  getSuppliers,
  createSupplier,
  updateSupplier,
  deleteSupplier as deleteSupplierApi,
  type Supplier
} from '@/api/supplier'



const suppliers = ref<Supplier[]>([])

const keyword = ref('')

const page = ref(1)

const pageSize = ref(10)

const total = ref(0)

const dialogVisible = ref(false)



const editMode = ref(false)



const currentId = ref<number | null>(null)




const form = ref({

  name:'',

  code:'',

  contact_name:'',

  phone:'',

  address:'',

  status:'active'

})





// 获取供应商列表

const loadSuppliers = async()=>{


  const res:any =
    await getSuppliers({
      page: page.value,
      page_size: pageSize.value,
      keyword: keyword.value
    })


  suppliers.value =
    res.items


  total.value =
    res.total


}


const handlePageChange = (value:number)=>{

  page.value = value

  loadSuppliers()

}


// 新增

const openDialog = ()=>{


  editMode.value=false


  currentId.value=null



  form.value={

    name:'',

    code:'',

    contact_name:'',

    phone:'',

    address:'',

    status:'active'

  }


  dialogVisible.value=true


}





// 编辑

const editSupplier = (
  row:Supplier
)=>{


  editMode.value=true


  currentId.value=row.id



  form.value={

    name:row.name,

    code:row.code,

    contact_name:row.contact_name,

    phone:row.phone,

    address:row.address,

    status:row.status

  }


  dialogVisible.value=true


}





// 保存

const submit = async()=>{


  try{


    if(
      editMode.value &&
      currentId.value
    ){


      await updateSupplier(
        currentId.value,
        form.value
      )


      ElMessage.success(
        '修改成功'
      )


    }else{


      await createSupplier(
        form.value as Supplier
      )


      ElMessage.success(
        '创建成功'
      )


    }



    dialogVisible.value=false



    loadSuppliers()



  }catch(error){

    console.log(error)

  }


}





// 删除

const handleDelete = async(
  id:number
)=>{


  try{


    await ElMessageBox.confirm(

      '确定删除该供应商吗？',
      '提示',

      {
        type:'warning'
      }

    )


    await deleteSupplierApi(id)



    ElMessage.success(
      '删除成功'
    )



    loadSuppliers()



  }catch(error){


    console.log(error)


  }


}





onMounted(()=>{


  loadSuppliers()


})



</script>



<style scoped>


.card-header {


  display:flex;


  align-items:center;


  justify-content:space-between;


}


</style>