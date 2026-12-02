import {
  get,
  post,
  put,
  del
} from './request'


export interface Product {
  id?: number
  name: string
  sku: string
  category_id?: number | null
  warehouse_id?: number | null
  price: number
  cost: number
  unit: string
  status: string
  description?: string
  created_time?: string
}


export interface ProductPage {
  total: number
  page: number
  page_size: number
  items: Product[]
}


export function getProducts(
  params: {
    page?: number
    page_size?: number
    keyword?: string
  } = {}
){
  return get<ProductPage>(
    '/products',
    {
      params
    }
  )
}


export function getProduct(
  id: number
){
  return get<Product>(
    `/products/${id}`
  )
}


export function createProduct(
  data: Product
){
  return post<Product>(
    '/products',
    data
  )
}


export function updateProduct(
  id: number,
  data: Partial<Product>
){
  return put<Product>(
    `/products/${id}`,
    data
  )
}


export function deleteProduct(
  id: number
){
  return del(
    `/products/${id}`
  )
}
