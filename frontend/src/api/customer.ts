import {
  get,
  post,
  put,
  del
} from './request'


export interface Customer {
  id?: number
  name: string
  code: string
  contact_name?: string
  phone?: string
  address?: string
  level: string
  status: string
  created_time?: string
}


export function getCustomers(){
  return get<Customer[]>(
    '/customers'
  )
}


export function getCustomer(
  id: number
){
  return get<Customer>(
    `/customers/${id}`
  )
}


export function createCustomer(
  data: Customer
){
  return post<Customer>(
    '/customers',
    data
  )
}


export function updateCustomer(
  id: number,
  data: Partial<Customer>
){
  return put<Customer>(
    `/customers/${id}`,
    data
  )
}


export function deleteCustomer(
  id: number
){
  return del(
    `/customers/${id}`
  )
}
