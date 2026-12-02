import {
  get,
  post,
  put,
  del
} from './request'


export interface Warehouse {
  id?: number
  name: string
  code: string
  location?: string
  manager?: string
  phone?: string
  capacity?: number
  is_active?: boolean
  description?: string
  created_time?: string
}


export function getWarehouses(
  keyword: string = ''
){
  return get<Warehouse[]>(
    '/warehouses',
    {
      params: {
        keyword
      }
    }
  )
}


export function getWarehouse(
  id: number
){
  return get<Warehouse>(
    `/warehouses/${id}`
  )
}


export function createWarehouse(
  data: Warehouse
){
  return post<Warehouse>(
    '/warehouses',
    data
  )
}


export function updateWarehouse(
  id: number,
  data: Partial<Warehouse>
){
  return put<Warehouse>(
    `/warehouses/${id}`,
    data
  )
}


export function deleteWarehouse(
  id: number
){
  return del(
    `/warehouses/${id}`
  )
}
