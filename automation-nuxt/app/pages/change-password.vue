<template>
  <div class="max-w-md mx-auto mt-20">
    <div class="bg-white rounded-lg shadow-lg p-8">
      <h1 class="text-2xl font-bold text-center mb-6">تغییر رمز عبور</h1>
      <p class="text-center text-gray-600 mb-6">لطفاً رمز عبور خود را تغییر دهید.</p>
      
      <div v-if="error" class="mb-4 p-3 bg-red-100 border border-red-400 text-red-700 rounded">
        {{ error }}
      </div>
      
      <form @submit.prevent="handleChangePassword" class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">رمز عبور فعلی</label>
          <input
            v-model="form.oldPassword"
            type="password"
            required
            class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>
        
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">رمز عبور جدید</label>
          <input
            v-model="form.newPassword"
            type="password"
            required
            minlength="8"
            class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>
        
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">تکرار رمز عبور جدید</label>
          <input
            v-model="form.newPassword2"
            type="password"
            required
            minlength="8"
            class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>
        
        <button
          type="submit"
          :disabled="loading"
          class="w-full py-2 bg-blue-600 text-white rounded hover:bg-blue-700 disabled:bg-gray-400"
        >
          {{ loading ? 'در حال تغییر...' : 'تغییر رمز عبور' }}
        </button>
      </form>
    </div>
  </div>
</template>

<script setup>
definePageMeta({
  middleware: 'auth',
  layout: 'default'
})

const authStore = useAuthStore()
const router = useRouter()

const form = reactive({
  oldPassword: '',
  newPassword: '',
  newPassword2: '',
})

const loading = ref(false)
const error = ref('')

const handleChangePassword = async () => {
  loading.value = true
  error.value = ''
  
  if (form.newPassword !== form.newPassword2) {
    error.value = 'رمزهای عبور جدید مطابقت ندارند.'
    loading.value = false
    return
  }
  
  const result = await authStore.changePassword(
    form.oldPassword,
    form.newPassword,
    form.newPassword2
  )
  
  if (result.success) {
    await router.push('/')
  } else {
    error.value = typeof result.error === 'string' ? result.error : 'خطا در تغییر رمز عبور'
  }
  
  loading.value = false
}
</script>

