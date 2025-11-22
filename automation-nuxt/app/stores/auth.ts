import { defineStore } from 'pinia'

interface User {
  id: number
  username: string
  first_name: string
  last_name: string
  email: string
  personnel_code: string
  department: string
  position: string
  is_staff: boolean
  is_superuser: boolean
  is_approved: boolean
  must_change_password: boolean
}

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null as User | null,
    isAuthenticated: false,
  }),

  getters: {
    fullName: (state) => {
      if (!state.user) return ''
      return `${state.user.first_name} ${state.user.last_name}`.trim() || state.user.username
    },
    isStaff: (state) => state.user?.is_staff || false,
    isApproved: (state) => state.user?.is_approved || false,
    mustChangePassword: (state) => state.user?.must_change_password || false,
  },

  actions: {
    async login(username: string, password: string) {
      const api = useApi()
      try {
        const response = await api.post('/personnel/login/', {
          username,
          password,
        })
        this.user = response.data.user
        this.isAuthenticated = true
        return { success: true, data: response.data }
      } catch (error: any) {
        return {
          success: false,
          error: error.response?.data?.non_field_errors?.[0] || 'خطا در ورود',
        }
      }
    },

    async register(data: any) {
      const api = useApi()
      try {
        const response = await api.post('/personnel/register/', data)
        return { success: true, data: response.data }
      } catch (error: any) {
        return {
          success: false,
          error: error.response?.data || 'خطا در ثبت‌نام',
        }
      }
    },

    async fetchUser() {
      const api = useApi()
      try {
        const response = await api.get('/personnel/me/')
        this.user = response.data
        this.isAuthenticated = true
        return { success: true, data: response.data }
      } catch (error) {
        this.logout()
        return { success: false }
      }
    },

    async changePassword(oldPassword: string, newPassword: string, newPassword2: string) {
      const api = useApi()
      try {
        const response = await api.post('/personnel/change_password/', {
          old_password: oldPassword,
          new_password: newPassword,
          new_password2: newPassword2,
        })
        this.user!.must_change_password = false
        return { success: true, data: response.data }
      } catch (error: any) {
        return {
          success: false,
          error: error.response?.data || 'خطا در تغییر رمز عبور',
        }
      }
    },

    logout() {
      const api = useApi()
      api.post('/personnel/logout/').catch(() => {})
      this.user = null
      this.isAuthenticated = false
    },
  },
})

