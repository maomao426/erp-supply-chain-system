import { createRouter, createWebHistory } from 'vue-router'
import NProgress from 'nprogress'
import 'nprogress/nprogress.css'

import { useUserStore } from '@/stores/user'

NProgress.configure({
  showSpinner: false,
})

const routes = [
  // ================================
  // 登录
  // ================================
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/login/index.vue'),
    meta: {
      title: '登录',
      requiresAuth: false,
    },
  },

  // ================================
  // 403
  // ================================
  {
    path: '/403',
    name: 'Forbidden',
    component: () => import('@/views/403/index.vue'),
    meta: {
      title: '无权限',
      requiresAuth: true,
    },
  },

  // ================================
  // 主布局
  // ================================
  {
    path: '/',
    component: () => import('@/layouts/MainLayout.vue'),
    redirect: '/dashboard',

    children: [

      // ================================
      // 工作台
      // ================================
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/dashboard/index.vue'),
        meta: {
          title: '工作台',
          icon: 'Monitor',
        },
      },

      // ================================
      // 系统管理
      // ================================
      {
        path: 'system',
        name: 'System',
        component: () => import('@/views/system/index.vue'),
        meta: {
          title: '系统管理',
          icon: 'Setting',
        },
      },

      // ================================
      // 用户管理
      // ================================
      {
        path: 'users',
        name: 'Users',
        component: () => import('@/views/user/index.vue'),
        meta: {
          title: '用户管理',
          icon: 'User',
          permission: 'user:read',
        },
      },

      // ================================
      // 角色管理
      // ================================
      {
        path: 'role',
        name: 'Role',
        component: () => import('@/views/role/index.vue'),
        meta: {
          title: '角色管理',
          icon: 'UserFilled',
          permission: 'role:read',
        },
      },

      // ================================
      // 菜单管理
      // ================================
      {
        path: 'menus',
        name: 'Menus',
        component: () => import('@/views/menu/index.vue'),
        meta: {
          title: '菜单管理',
          icon: 'Menu',
          permission: 'menu:read',
        },
      },

      // ================================
      // 仓库管理
      // ================================
      {
        path: 'warehouse',
        name: 'Warehouse',
        component: () => import('@/views/warehouse/index.vue'),
        meta: {
          title: '仓库管理',
          icon: 'Warehouse',
        },
      },

      // ================================
      // 分类管理
      // ================================
      {
        path: 'category',
        name: 'Category',
        component: () => import('@/views/category/index.vue'),
        meta: {
          title: '分类管理',
          icon: 'Menu',
        },
      },

      // ================================
      // 产品管理
      // ================================
      {
        path: 'product',
        name: 'Product',
        component: () => import('@/views/product/index.vue'),
        meta: {
          title: '产品管理',
          icon: 'Goods',
        },
      },

      // ================================
      // 供应商管理
      // ================================
      {
  path: 'supplier',
  name: 'Supplier',
  component: () => import('@/views/supplier/index.vue'),
  meta: {
    title: '供应商管理',
    icon: 'OfficeBuilding',
    permission: 'supplier:read',
  },
},

      // ================================
      // 客户管理
      // ================================
      {
        path: 'customer',
        name: 'Customer',
        component: () => import('@/views/customer/index.vue'),
        meta: {
          title: '客户管理',
          icon: 'Avatar',
          permission: 'customer:read',
        },
      },

      // ================================
      // 采购管理
      // ================================
      {
        path: 'purchases',
        name: 'Purchases',
        component: () => import('@/views/purchases/index.vue'),
        meta: {
          title: '采购管理',
          icon: 'ShoppingCart',
          permission: 'purchase:read',
        },
      },

      // ================================
      // 库存管理
      // ================================
      {
        path: 'inventory',
        name: 'Inventory',
        component: () => import('@/views/inventory/index.vue'),
        meta: {
          title: '库存管理',
          icon: 'Box',
          permission: 'inventory:read',
        },
      },

      // ================================
      // 销售管理
      // ================================
      {
        path: 'sales',
        name: 'Sales',
        component: () => import('@/views/sales/index.vue'),
        meta: {
          title: '销售管理',
          icon: 'Sell',
          permission: 'sales:read',
        },
      },

      // ================================
      // 财务管理
      // ================================
      {
  path: 'finance',
  name: 'Finance',
  component: () => import('@/views/finance/index.vue'),
  meta: {
    title: '财务管理',
    icon: 'Money',
    permission: 'finance:read',
  },
},

      // ================================
      // 报表统计
      // ================================
      {
        path: 'report',
        name: 'Report',
        component: () => import('@/views/report/index.vue'),
        meta: {
          title: '报表统计',
          icon: 'DataAnalysis',
        },
      },

      // ================================
      // AI 分析
      // ================================
      {
        path: 'ai',
        name: 'AI',
        component: () => import('@/views/ai/index.vue'),
        meta: {
          title: 'AI 分析',
          icon: 'MagicStick',
        },
      },


      {
  path: 'ai-agent',
  name: 'AIAgent',
  component: () => import('@/views/ai-agent/index.vue'),
  meta: {
    title: 'AI Agent',
    icon: 'MagicStick',
  },
},






      // ================================
      // 个人中心
      // ================================
      {
        path: 'profile',
        name: 'Profile',
        component: () => import('@/views/profile/index.vue'),
        meta: {
          title: '个人中心',
          icon: 'User',
        },
      },
    ],
  },

  // ================================
  // 404
  // ================================
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('@/views/dashboard/index.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

// ================================
// 路由权限守卫
// ================================
router.beforeEach((to, from, next) => {
  NProgress.start()

  const userStore = useUserStore()

  // ================================
  // 1. 未登录检查
  // ================================
  if (
    to.meta.requiresAuth !== false &&
    !userStore.token
  ) {
    next({
      name: 'Login',
      query: {
        redirect: to.fullPath,
      },
    })

    return
  }

  // ================================
  // 2. 路由权限检查
  // ================================
  const permission =
    to.meta.permission as string | undefined

  if (
    permission &&
    !userStore.permissions.includes(permission)
  ) {
    console.warn(
      `无权限访问: ${permission}`
    )

    next('/403')

    return
  }

  // ================================
  // 3. 允许访问
  // ================================
  next()
})

// ================================
// 路由完成
// ================================
router.afterEach(() => {
  NProgress.done()
})

export default router