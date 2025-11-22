<template>
  <div>
    <div class="flex justify-between items-center mb-6">
      <h1 class="text-2xl font-bold">مدیریت کاربران</h1>
      <NuxtLink
        to="/personnel/create"
        class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
      >
        ایجاد کاربر جدید
      </NuxtLink>
    </div>

    <div class="mb-6">
      <NuxtLink
        to="/personnel/pending"
        class="px-4 py-2 bg-yellow-600 text-white rounded hover:bg-yellow-700"
      >
        کاربران در انتظار تایید ({{ pendingCount }})
      </NuxtLink>
    </div>

    <div v-if="loading" class="text-center py-8">
      <p class="text-gray-500">در حال بارگذاری...</p>
    </div>

    <div v-else class="space-y-4">
      <div
        v-for="user in users"
        :key="user.id"
        class="bg-white rounded-lg shadow p-4"
      >
        <div class="flex justify-between items-center">
          <div>
            <p class="font-semibold">{{ user.full_name || user.username }}</p>
            <p class="text-sm text-gray-600">
              {{ user.department || '' }} | {{ user.position || '' }}
            </p>
          </div>
          <div>
            <span
              v-if="user.is_approved"
              class="px-3 py-1 bg-green-100 text-green-800 rounded text-sm"
            >
              تایید شده
            </span>
            <span
              v-else
              class="px-3 py-1 bg-yellow-100 text-yellow-800 rounded text-sm"
            >
              در انتظار تایید
            </span>
          </div>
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

const loading = ref(true)
const users = ref([])
const pendingCount = ref(0)

const fetchUsers = async () => {
  try {
    const [usersResponse, pendingResponse] = await Promise.all([
      api.get('/personnel/'),
      api.get('/personnel/pending/'),
    ])
    users.value = usersResponse.data.results || usersResponse.data
    pendingCount.value = pendingResponse.data.length
  } catch (error) {
    console.error('Error fetching users:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchUsers()
})
</script>

