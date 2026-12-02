import request from './request'

export function getRoles() {
  return request.get('/roles')
}

export function createRole(data: any) {
  return request.post('/roles', data)
}

export function updateRole(id: number, data: any) {
  return request.put(`/roles/${id}`, data)
}

export function deleteRole(id: number) {
  return request.delete(`/roles/${id}`)
}

// 获取角色已有权限
export function getRolePermissions(roleId: number) {
  return request.get(`/roles/${roleId}/permissions`)
}

// 给角色添加权限
export function assignPermission(
  roleId: number,
  permissionId: number
) {
  return request.post(
    `/roles/${roleId}/permissions/${permissionId}`
  )
}

// 删除角色权限
export function removePermission(
  roleId: number,
  permissionId: number
) {
  return request.delete(
    `/roles/${roleId}/permissions/${permissionId}`
  )
}

// 获取全部权限
export function getPermissions() {
  return request.get('/permissions')
}