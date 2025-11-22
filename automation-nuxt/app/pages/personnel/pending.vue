<template>
  <div>
    <h1 class="text-2xl font-bold mb-6">کاربران در انتظار تایید</h1>

    <div v-if="loading" class="text-center py-8">
      <p class="text-gray-500">در حال بارگذاری...</p>
    </div>

    <div v-else-if="pendingUsers.length === 0" class="bg-white rounded-lg shadow p-8 text-center">
      <p class="text-gray-500">هیچ کاربری در انتظار تایید نیست.</p>
    </div>

    <div v-else class="space-y-4">
      <div
        v-for="user in pendingUsers"
        :key="user.id"
        class="bg-white rounded-lg shadow p-4"
      >
        <div class="flex justify-between items-center">
          <div>
            <p class="font-semibold">{{ user.full_name || user.username }}</p>
            <p class="text-sm text-gray-600">
              کد پرسنلی: {{ user.personnel_code }}
            </p>
            <p class="text-sm text-gray-600">
              {{ user.department || '' }} | {{ user.position || '' }}
            </p>
          </div>
          <button
            @click="approveUser(user.id)"
            class="px-4 py-2 bg-green-600 text-white rounded hover:bg-green-700"
          >
            تایید
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
definePageMeta({
  middleware: ['auth', 'staff']
})

const api = useApi()
const router = useRouter()

const loading = ref(true)
const pendingUsers = ref([])

const fetchPending = async () => {
  try {
    const response = await api.get('/personnel/pending/')
    pendingUsers.value = response.data
  } catch (error) {
    console.error('Error fetching pending users:', error)
  } finally {
    loading.value = false
  }
}

const approveUser = async (userId) => {
  try {
    await api.post(`/personnel/${userId}/approve/`)
    await fetchPending()
    alert('کاربر با موفقیت تایید شد.')
  } catch (error) {
    alert('خطا در تایید کاربر')
  }
}

onMounted(() => {
  fetchPending()
})
</script>

