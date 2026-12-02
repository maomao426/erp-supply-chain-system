import { defineStore } from 'pinia'
import { ref, computed } from 'vue'


export const useUserStore = defineStore(
  'user',
  () => {

    const token = ref<string>('')

    const userInfo = ref<any>(null)

    const roles = ref<any[]>([])

    const permissions = ref<string[]>([])

    // 动态菜单
    const menus = ref<any[]>([])



    const isLoggedIn = computed(
      () => !!token.value
    )



    // 登录
    async function login(
      credentials:{
        username:string
        password:string
      }
    ){

      const {
        login: loginApi
      } = await import('@/api/auth')


      const response:any =
        await loginApi(credentials)


      token.value =
        response.access_token


      await fetchUserInfo()

    }




    // 获取用户信息 + 菜单
    async function fetchUserInfo(){

      const {
        getUserInfo
      } = await import('@/api/auth')


      const {
        getMenus
      } = await import('@/api/menu')



      const response:any =
        await getUserInfo()



      userInfo.value =
        response


      roles.value =
        response.roles || []


      permissions.value =
        response.permissions || []



      // 获取动态菜单

      try{

        const menuResponse:any =
          await getMenus()


        menus.value =
          menuResponse


      }catch(error){

        console.error(
          '获取菜单失败',
          error
        )


        menus.value = []

      }

    }




    // 单独获取菜单

    async function fetchMenus(){

      const {
        getMenus
      } = await import('@/api/menu')



      const response:any =
        await getMenus()



      menus.value =
        response

    }





    // 退出登录

    async function logout(){

      token.value = ''

      userInfo.value = null

      roles.value = []

      permissions.value = []

      menus.value = []

    }




    return {


      token,

      userInfo,

      roles,

      permissions,

      menus,


      isLoggedIn,


      login,

      logout,


      fetchUserInfo,

      fetchMenus,


    }

  },


  {

    persist:{


      paths:[

        'token',

        'userInfo',

        'roles',

        'permissions',

        'menus'

      ]

    }

  }

)