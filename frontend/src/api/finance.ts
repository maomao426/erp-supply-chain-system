import {
  get,
  post,
  put,
  del
} from './request'


// 财务记录类型
export interface FinanceRecord {

  id?: number

  type: string

  amount: number

  description?: string

  status: string

  created_time?: string
}



// 查询财务记录
export function getFinanceList(){

  return get<FinanceRecord[]>(
    '/finance'
  )

}



// 新增财务记录
export function createFinance(
  data: FinanceRecord
){

  return post<FinanceRecord>(
    '/finance',
    data
  )

}



// 更新财务记录
export function updateFinance(
  id:number,
  data:Partial<FinanceRecord>
){

  return put<FinanceRecord>(
    `/finance/${id}`,
    data
  )

}



// 删除财务记录
export function deleteFinance(
  id:number
){

  return del(
    `/finance/${id}`
  )

}