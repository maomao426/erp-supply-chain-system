import {
  get,
  post,
  put,
  del
} from './request'


export interface Supplier {
  id?: number
  name: string
  code: string
  contact_name?: string
  phone?: string
  address?: string
  status: string
  created_time?: string
}


export interface SupplierPage {
  total: number
  page: number
  page_size: number
  items: Supplier[]
}


export function getSuppliers(
  params: {
    page?: number
    page_size?: number
    keyword?: string
  } = {}
){
  return get<SupplierPage>(
    '/suppliers',
    {
      params
    }
  )
}


export function getSupplier(
  id: number
){
  return get<Supplier>(
    `/suppliers/${id}`
  )
}


export function createSupplier(
  data: Supplier
){
  return post<Supplier>(
    '/suppliers',
    data
  )
}


export function updateSupplier(
  id: number,
  data: Partial<Supplier>
){
  return put<Supplier>(
    `/suppliers/${id}`,
    data
  )
}


export function deleteSupplier(
  id: number
){
  return del(
    `/suppliers/${id}`
  )
}
