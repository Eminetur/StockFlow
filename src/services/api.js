
import axios from 'axios'

const api = axios.create({
  baseURL: 'http://127.0.0.1:8001/api',
  headers: {
    'Content-Type': 'application/json'
  }
})

// Giriş yapılmışsa token'ı otomatik gönder.
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('stockflow_token')

    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }

    return config
  },
  (error) => Promise.reject(error)
)

export default api
