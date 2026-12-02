<template>
  <el-container class="main-layout">
    <el-aside :width="appStore.sidebarCollapsed ? '64px' : '220px'" class="sidebar">
      <div class="logo">
        <el-icon :size="24"><Monitor /></el-icon>
        <span v-show="!appStore.sidebarCollapsed">ERP 管理系统</span>
      </div>
      <el-menu
        :default-active="activeMenu"
        :collapse="appStore.sidebarCollapsed"
        background-color="var(--sidebar-bg)"
        text-color="var(--sidebar-text)"
        active-text-color="#409eff"
        router
      >
        <template v-for="menu in menuRoutes" :key="menu.id">

  <el-menu-item :index="menu.path">

    <el-icon>
      <component :is="menu.icon || 'Menu'" />
    </el-icon>

    <template #title>
      {{ menu.name }}
    </template>

  </el-menu-item>

</template>
      </el-menu>
    </el-aside>

    <el-container>
      <el-header class="header">
        <div class="header-left">
          <el-icon class="collapse-btn" :size="20" @click="appStore.toggleSidebar()">
            <Fold v-if="!appStore.sidebarCollapsed" />
            <Expand v-else />
          </el-icon>
          <el-breadcrumb separator="/">
            <el-breadcrumb-item :to="{ path: '/dashboard' }">首页</el-breadcrumb-item>
            <el-breadcrumb-item>{{ currentRoute.meta?.title }}</el-breadcrumb-item>
          </el-breadcrumb>
        </div>
        <div class="header-right">
          <el-tooltip content="全屏" placement="bottom">
            <el-icon :size="18" class="header-icon" @click="toggleFullscreen">
              <FullScreen />
            </el-icon>
          </el-tooltip>
          <el-tooltip content="主题" placement="bottom">
            <el-icon :size="18" class="header-icon" @click="toggleTheme">
              <Moon v-if="appStore.theme === 'light'" />
              <Sunny v-else />
            </el-icon>
          </el-tooltip>
          <el-dropdown trigger="click">
            <div class="user-info">
              <el-avatar :size="32" :icon="UserFilled" />
              <span class="username">{{ userStore.userInfo?.username || 'Admin' }}</span>
            </div>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item @click="goProfile">个人中心</el-dropdown-item>
                <el-dropdown-item divided @click="handleLogout">退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>

      <el-main class="main-content">
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup lang="ts">

import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAppStore } from '@/stores/app'
import { useUserStore } from '@/stores/user'
import { UserFilled } from '@element-plus/icons-vue'


const route = useRoute()

const router = useRouter()

const appStore = useAppStore()

const userStore = useUserStore()



const activeMenu = computed(
  () => route.path
)


const currentRoute = computed(
  () => route
)



// ================================
// 菜单权限过滤
// ================================
const menuRoutes = computed(() => {


  const permissions =
    userStore.permissions || []



  const menus =
    userStore.menus || []



  return menus.filter(
    (menu:any)=>{


      // 没配置权限
      // 默认显示

      if(
        !menu.permission_code
      ){

        return true

      }



      // 根据权限显示

      return permissions.includes(
        menu.permission_code
      )

    }
  )


})




// 全屏

function toggleFullscreen(){

  if(!document.fullscreenElement){

    document.documentElement.requestFullscreen()

  }else{

    document.exitFullscreen()

  }

}



// 主题

function toggleTheme(){

  appStore.setTheme(
    appStore.theme === 'light'
      ? 'dark'
      : 'light'
  )

}



// 个人中心

function goProfile(){

  router.push('/profile')

}



// 退出

async function handleLogout(){

  await userStore.logout()

  router.push('/login')

}


</script>

<style lang="scss" scoped>
.main-layout {
  height: 100vh;
}

.sidebar {
  background-color: var(--sidebar-bg);
  transition: width 0.3s;
  overflow: hidden;

  .logo {
    height: var(--header-height);
    display: flex;
    align-items: center;
    justify-content: center;
    color: #fff;
    font-size: 16px;
    font-weight: bold;
    gap: 8px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  }

  .el-menu {
    border-right: none;
  }
}

.header {
  background-color: var(--header-bg);
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid var(--border-color);
  padding: 0 20px;

  .header-left {
    display: flex;
    align-items: center;
    gap: 16px;

    .collapse-btn {
      cursor: pointer;
      color: var(--text-regular);

      &:hover {
        color: var(--primary-color);
      }
    }
  }

  .header-right {
    display: flex;
    align-items: center;
    gap: 16px;

    .header-icon {
      cursor: pointer;
      color: var(--text-regular);

      &:hover {
        color: var(--primary-color);
      }
    }

    .user-info {
      display: flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;

      .username {
        font-size: 14px;
      }
    }
  }
}

.main-content {
  background-color: var(--bg-color);
  padding: 20px;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
