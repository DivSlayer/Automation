import axios, { type AxiosInstance } from 'axios'

export default defineNuxtPlugin(() => {
  const config = useRuntimeConfig()
  const apiBase = config.public.apiBase

  const api: AxiosInstance = axios.create({
    baseURL: `${apiBase}/api`,
    withCredentials: true,
    headers: {
      'Content-Type': 'application/json',
    },
  })

  // Request interceptor
  api.interceptors.request.use(
    (config) => {
      // Get CSRF token from cookies if available
      const csrftoken = useCookie('csrftoken')
      if (csrftoken.value) {
        config.headers['X-CSRFToken'] = csrftoken.value
      }
      return config
    },
    (error) => {
      return Promise.reject(error)
    }
  )

  // Response interceptor
  api.interceptors.response.use(
    (response) => response,
    async (error) => {
      if (error.response?.status === 401) {
        // Unauthorized - clear auth and redirect to login
        const authStore = useAuthStore()
        if (authStore.isAuthenticated) {
          authStore.logout()
          if (process.client) {
            await navigateTo('/login')
          }
        }
      }
      return Promise.reject(error)
    }
  )

  return {
    provide: {
      api,
    },
  }
})

declare module '#app' {
  interface NuxtApp {
    $api: AxiosInstance
  }
}


