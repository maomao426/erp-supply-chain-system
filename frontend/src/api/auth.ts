import { get, post } from './request'


// 登录
export function login(
  data: {
    username:string
    password:string
  }
){

  return post(
    '/auth/login',
    new URLSearchParams({
      username:data.username,
      password:data.password,
    })
  )

}


// 登出
export function logout(){

  return post('/auth/logout')

}


// 当前用户
export function getUserInfo(){

  return get('/auth/me')

}


// ===============================
// 获取动态菜单
// ===============================

export function getMenus(){

  return get('/menus')

}