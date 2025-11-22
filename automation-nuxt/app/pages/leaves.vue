<template>
  <div>
    <div class="flex justify-between items-center mb-6">
      <h1 class="text-2xl font-bold">درخواست‌های مرخصی</h1>
      <NuxtLink
        v-if="authStore.isApproved"
        to="/leaves/create"
        class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
      >
        درخواست جدید
      </NuxtLink>
    </div>

    <div v-if="loading" class="text-center py-8">
      <p class="text-gray-500">در حال بارگذاری...</p>
    </div>

    <div v-else class="space-y-4">
      <div
        v-for="leave in leaves"
        :key="leave.id"
        class="bg-white rounded-lg shadow p-4"
      >
        <div class="flex justify-between items-start">
          <div class="flex-1">
            <p class="font-semibold text-lg mb-1">{{ leave.leave_type_display }}</p>
            <p class="text-sm text-gray-600 mb-2">
              از {{ formatDateTime(leave.start_datetime) }} تا {{ formatDateTime(leave.end_datetime) }}
            </p>
            <p class="text-gray-700">{{ leave.reason }}</p>
          </div>
          <div class="text-left ml-4">
            <span
              :class="{
                'bg-yellow-100 text-yellow-800': leave.status === 'pending',
                'bg-green-100 text-green-800': leave.status === 'approved',
                'bg-red-100 text-red-800': leave.status === 'rejected',
              }"
              class="px-3 py-1 rounded text-sm"
            >
              {{ leave.status_display }}
            </span>
            <p class="text-xs text-gray-500 mt-2">{{ formatDate(leave.created_at) }}</p>
          </div>
        </div>
      </div>

      <div v-if="leaves.length === 0" class="bg-white rounded-lg shadow p-8 text-center">
        <p class="text-gray-500">هیچ درخواستی وجود ندارد.</p>
      </div>
    </div>
  </div>
</template>

<script setup>
definePageMeta({
  middleware: 'auth'
})

const api = useApi()
const authStore = useAuthStore()

const loading = ref(true)
const leaves = ref([])

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return new Intl.DateTimeFormat('fa-IR', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  }).format(date)
}

const formatDateTime = (dateString) => {
  const date = new Date(dateString)
  return new Intl.DateTimeFormat('fa-IR', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  }).format(date)
}

const fetchLeaves = async () => {
  try {
    const response = await api.get('/leaves/')
    leaves.value = response.data.results || response.data
  } catch (error) {
    console.error('Error fetching leaves:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchLeaves()
})
</script>

