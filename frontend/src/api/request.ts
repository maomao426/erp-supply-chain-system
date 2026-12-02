import axios, {
  AxiosInstance,
  AxiosRequestConfig,
  AxiosResponse,
} from 'axios'

import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'
import router from '@/router'


const request: AxiosInstance = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
  timeout: 30000,
})


// ================================
// 请求拦截器
// ================================

request.interceptors.request.use(
  (config) => {

    const userStore = useUserStore()

    if (userStore.token) {
      config.headers.Authorization =
        `Bearer ${userStore.token}`
    }

    return config
  },

  (error) => {
    return Promise.reject(error)
  }
)


// ================================
// 响应拦截器
// ================================

request.interceptors.response.use(

  (response: AxiosResponse) => {

    // 后端 FastAPI 直接返回 JSON
    // 例如：
    // {
    //   "name": "财务人员",
    //   "code": "finance",
    //   "id": 5
    // }

    return response.data
  },

  (error) => {

    const status = error.response?.status

    // ================================
    // 401 未登录 / Token 过期
    // ================================

    if (status === 401) {

      const userStore = useUserStore()

      userStore.logout()

      router.push('/login')

      ElMessage.error(
        '登录已过期，请重新登录'
      )

      return Promise.reject(error)
    }


    // ================================
    // 403 没有权限
    // ================================

    if (status === 403) {

      ElMessage.error(
        error.response?.data?.detail ||
        '没有权限执行此操作'
      )

      return Promise.reject(error)
    }


    // ================================
    // 400 / 404 / 500 等后端错误
    // ================================

    ElMessage.error(
      error.response?.data?.detail ||
      error.response?.data?.message ||
      error.message ||
      '请求失败'
    )

    return Promise.reject(error)
  }
)


// ================================
// 导出 request
// ================================

export default request


// ================================
// GET
// ================================

export function get<T = any>(
  url: string,
  config?: AxiosRequestConfig
): Promise<T> {

  return request.get(
    url,
    config
  ) as Promise<T>
}


// ================================
// POST
// ================================

export function post<T = any>(
  url: string,
  data?: any,
  config?: AxiosRequestConfig
): Promise<T> {

  return request.post(
    url,
    data,
    config
  ) as Promise<T>
}


// ================================
// PUT
// ================================

export function put<T = any>(
  url: string,
  data?: any,
  config?: AxiosRequestConfig
): Promise<T> {

  return request.put(
    url,
    data,
    config
  ) as Promise<T>
}


// ================================
// DELETE
// ================================

export function del<T = any>(
  url: string,
  config?: AxiosRequestConfig
): Promise<T> {

  return request.delete(
    url,
    config
  ) as Promise<T>
}