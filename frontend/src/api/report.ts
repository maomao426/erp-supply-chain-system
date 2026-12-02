import { get } from './request'

export interface ReportStatistics {
  total_sales: number
  total_purchases: number
  total_income: number
  total_expense: number
  balance: number
}

export function getReportStatistics() {
  return get<ReportStatistics>(
    '/report/statistics'
  )
}