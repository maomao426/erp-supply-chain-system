import { get } from './request'


export function getMenus(){

    return get('/menus')

}