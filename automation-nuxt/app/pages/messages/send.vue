<template>
  <div class="max-w-3xl mx-auto">
    <h1 class="text-2xl font-bold mb-6">ارسال پیام جدید</h1>

    <div class="bg-white rounded-lg shadow p-6">
      <form @submit.prevent="handleSend" class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">گیرنده *</label>
          <select
            v-model="form.recipient_id"
            required
            class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            <option value="">انتخاب گیرنده</option>
            <option v-for="user in users" :key="user.id" :value="user.id">
              {{ user.full_name || user.username }} - {{ user.department || '' }}
            </option>
          </select>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">موضوع *</label>
          <input
            v-model="form.subject"
            type="text"
            required
            class="w-full px-4 py-2 border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">متن پیام *</label>
          <textarea
            v-model="form.body"
            rows="6"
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
            {{ loading ? 'در حال ارسال...' : 'ارسال' }}
          </button>
          <NuxtLink
            to="/messages"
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
  recipient_id: '',
  subject: '',
  body: '',
})

const loading = ref(false)
const error = ref('')
const users = ref([])

const fetchUsers = async () => {
  try {
    const response = await api.get('/personnel/search/?q=')
    users.value = response.data.results || []
  } catch (err) {
    console.error('Error fetching users:', err)
  }
}

const handleSend = async () => {
  loading.value = true
  error.value = ''

  try {
    await api.post('/messages/', form)
    await router.push('/messages')
  } catch (err) {
    error.value = err.response?.data?.error || 'خطا در ارسال پیام'
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchUsers()
})
</script>

