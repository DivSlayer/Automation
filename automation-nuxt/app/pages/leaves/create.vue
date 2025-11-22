<template>
  <div class="max-w-2xl mx-auto">
    <h1 class="text-2xl font-bold mb-6">ثبت درخواست مرخصی</h1>

    <div class="bg-white rounded-lg shadow p-6">
      <form @submit.prevent="handleSubmit" class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">نوع مرخصی *</label>
          <select
            v-model="form.leave_type"
            required
            class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            <option value="">انتخاب کنید</option>
            <option value="daily">روزانه</option>
            <option value="hourly">ساعتی</option>
          </select>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">شروع *</label>
            <input
              v-model="form.start_datetime"
              type="datetime-local"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">پایان *</label>
            <input
              v-model="form.end_datetime"
              type="datetime-local"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">دلیل *</label>
          <textarea
            v-model="form.reason"
            rows="4"
            required
            class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
          ></textarea>
        </div>

        <div v-if="error" class="p-3 bg-red-100 border border-red-400 text-red-700 rounded">
          {{ error }}
        </div>

        <div class="flex gap-3">
          <button
            type="submit"
            :disabled="loading"
            class="px-6 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 disabled:bg-gray-400"
          >
            {{ loading ? 'در حال ثبت...' : 'ثبت درخواست' }}
          </button>
          <NuxtLink
            to="/leaves"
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
  middleware: ['auth', 'approved']
})

const api = useApi()
const router = useRouter()

const form = reactive({
  leave_type: '',
  start_datetime: '',
  end_datetime: '',
  reason: '',
})

const loading = ref(false)
const error = ref('')

const handleSubmit = async () => {
  loading.value = true
  error.value = ''

  try {
    await api.post('/leaves/', form)
    await router.push('/leaves')
  } catch (err) {
    error.value = err.response?.data?.error || 'خطا در ثبت درخواست'
  } finally {
    loading.value = false
  }
}
</script>

