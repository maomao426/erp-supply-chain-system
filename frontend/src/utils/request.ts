import axios from 'axios'


const request = axios.create({
  baseURL: '/api',
  timeout: 5000
})


request.interceptors.request.use(
  config => {

    const user = JSON.parse(
      localStorage.getItem('user') || '{}'
    )


    if (user.token) {

      config.headers = config.headers || {}

      config.headers.Authorization =
        `Bearer ${user.token}`

    }


    return config

  }
)


export default request