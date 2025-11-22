<template>
  <div class="max-w-2xl mx-auto">
    <h1 class="text-2xl font-bold mb-6">ایجاد کاربر جدید</h1>

    <div class="bg-white rounded-lg shadow p-6">
      <form @submit.prevent="handleSubmit" class="space-y-4">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">نام کاربری *</label>
            <input
              v-model="form.username"
              type="text"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">کد پرسنلی *</label>
            <input
              v-model="form.personnel_code"
              type="text"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">نام *</label>
            <input
              v-model="form.first_name"
              type="text"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">نام خانوادگی *</label>
            <input
              v-model="form.last_name"
              type="text"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">ایمیل</label>
          <input
            v-model="form.email"
            type="email"
            class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">موبایل</label>
            <input
              v-model="form.mobile"
              type="text"
              class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">دپارتمان</label>
            <input
              v-model="form.department"
              type="text"
              class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">سمت</label>
          <input
            v-model="form.position"
            type="text"
            class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">آدرس</label>
          <textarea
            v-model="form.address"
            rows="3"
            class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
          ></textarea>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">رمز عبور *</label>
            <input
              v-model="form.password"
              type="password"
              required
              minlength="8"
              class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">تکرار رمز عبور *</label>
            <input
              v-model="form.password2"
              type="password"
              required
              minlength="8"
              class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        </div>

        <div v-if="error" class="p-3 bg-red-100 border border-red-400 text-red-700 rounded">
          {{ error }}
        </div>

        <div v-if="success" class="p-3 bg-green-100 border border-green-400 text-green-700 rounded">
          {{ success }}
        </div>

        <div class="flex gap-3">
          <button
            type="submit"
            :disabled="loading"
            class="px-6 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 disabled:bg-gray-400"
          >
            {{ loading ? 'در حال ایجاد...' : 'ایجاد کاربر' }}
          </button>
          <NuxtLink
            to="/personnel"
            class="px-6 py-2 bg-gray-100 text-gray-700 rounded hover:bg-gray-200"
          >
            انصراف
          </NuxtLink>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
definePageMeta({
  middleware: ['auth', 'staff']
})

const api = useApi()
const router = useRouter()

const form = reactive({
  username: '',
  personnel_code: '',
  first_name: '',
  last_name: '',
  email: '',
  mobile: '',
  department: '',
  position: '',
  address: '',
  password: '',
  password2: '',
})

const loading = ref(false)
const error = ref('')
const success = ref('')

const handleSubmit = async () => {
  loading.value = true
  error.value = ''
  success.value = ''

  if (form.password !== form.password2) {
    error.value = 'رمزهای عبور مطابقت ندارند.'
    loading.value = false
    return
  }

  try {
    const response = await api.post('/personnel/', {
      ...form,
      password2: form.password2,
    })
    success.value = 'کاربر با موفقیت ایجاد شد. نام کاربری و رمز عبور را در اختیار کاربر قرار دهید.'
    setTimeout(() => {
      router.push('/personnel')
    }, 2000)
  } catch (err) {
    error.value = err.response?.data?.error || 'خطا در ایجاد کاربر'
  } finally {
    loading.value = false
  }
}
</script>

