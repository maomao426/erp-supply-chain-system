import request from '@/utils/request'


export function getUsers(){

  return request.get(
    '/users'
  )

}


export function getUser(id:number){

  return request.get(
    `/users/${id}`
  )

}


export function assignRole(
  userId:number,
  roleId:number
){

  return request.post(
    `/users/${userId}/roles/${roleId}`
  )

}