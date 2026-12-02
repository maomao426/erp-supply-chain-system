import {
  get,
  post,
  put,
  del
} from './request'


export interface Category {
  id?: number
  name: string
  code: string
  parent_id?: number
  sort?: number
  is_active?: boolean
  description?: string
  created_time?: string
}


export function getCategories(
  keyword: string = ''
){
  return get<Category[]>(
    '/categories',
    {
      params: {
        keyword
      }
    }
  )
}


export function getCategory(
  id: number
){
  return get<Category>(
    `/categories/${id}`
  )
}


export function createCategory(
  data: Category
){
  return post<Category>(
    '/categories',
    data
  )
}


export function updateCategory(
  id: number,
  data: Partial<Category>
){
  return put<Category>(
    `/categories/${id}`,
    data
  )
}


export function deleteCategory(
  id: number
){
  return del(
    `/categories/${id}`
  )
}
