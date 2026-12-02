import { get } from './request'

export interface AIAnalysisData {
  sales: {
    total_amount: number
    order_count: number
  }

  purchases: {
    total_amount: number
    order_count: number
  }

  finance: {
    total_income: number
    total_expense: number
    balance: number
    health: string
  }

  analysis: {
    purchase_sales_ratio: number
  }

  advice: string[]
}

export function getAIAnalysis() {
  return get<AIAnalysisData>('/ai/analysis')
}