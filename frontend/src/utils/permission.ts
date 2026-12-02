import { useUserStore } from '@/stores/user'

export function hasPermission(permission: string): boolean {
  const userStore = useUserStore()

  return userStore.permissions.includes(permission)
}
