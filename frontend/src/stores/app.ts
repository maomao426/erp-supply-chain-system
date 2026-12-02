import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAppStore = defineStore(
  'app',
  () => {
    const sidebarCollapsed = ref(false)
    const theme = ref<'light' | 'dark'>('light')
    const language = ref<string>('zh-CN')

    function toggleSidebar() {
      sidebarCollapsed.value = !sidebarCollapsed.value
    }

    function setTheme(newTheme: 'light' | 'dark') {
      theme.value = newTheme
      document.documentElement.classList.toggle('dark', newTheme === 'dark')
    }

    function setLanguage(lang: string) {
      language.value = lang
    }

    return {
      sidebarCollapsed,
      theme,
      language,
      toggleSidebar,
      setTheme,
      setLanguage,
    }
  },
  {
    persist: {
      paths: ['sidebarCollapsed', 'theme', 'language'],
    },
  }
)
