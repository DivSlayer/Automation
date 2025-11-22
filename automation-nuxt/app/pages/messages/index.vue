<template>
  <div>
    <div class="flex justify-between items-center mb-6">
      <h1 class="text-2xl font-bold">پیام‌ها</h1>
      <div class="flex gap-2">
        <NuxtLink
          to="/messages/outbox"
          class="px-4 py-2 bg-gray-100 text-gray-700 rounded hover:bg-gray-200"
        >
          ارسالی‌ها
        </NuxtLink>
        <NuxtLink
          to="/messages/send"
          class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
        >
          پیام جدید
        </NuxtLink>
      </div>
    </div>

    <div v-if="loading" class="text-center py-8">
      <p class="text-gray-500">در حال بارگذاری...</p>
    </div>

    <div v-else-if="messages.length === 0" class="bg-white rounded-lg shadow p-8 text-center">
      <p class="text-gray-500">هیچ پیامی ندارید.</p>
    </div>

    <div v-else class="space-y-3">
      <div
        v-for="message in messages"
        :key="message.id"
        class="bg-white rounded-lg shadow p-4 hover:shadow-md transition cursor-pointer"
        :class="{ 'border-r-4 border-blue-500 bg-blue-50': !message.is_read }"
        @click="viewMessage(message.id)"
      >
        <div class="flex justify-between items-start">
          <div class="flex-1">
            <h3 class="font-semibold text-lg mb-1">{{ message.subject }}</h3>
            <p class="text-sm text-gray-600 mb-2">
              از: {{ message.sender.full_name || message.sender.username }}
            </p>
            <p class="text-gray-700 line-clamp-2">{{ message.body }}</p>
          </div>
          <div class="text-left ml-4">
            <span
              v-if="!message.is_read"
              class="inline-block px-2 py-1 bg-yellow-100 text-yellow-800 text-xs rounded"
            >
              جدید
            </span>
            <p class="text-xs text-gray-500 mt-2">{{ formatDate(message.created_at) }}</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
definePageMeta({
  middleware: ['auth', 'approved']
})

const api = useApi()
const router = useRouter()

const loading = ref(true)
const messages = ref([])

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return new Intl.DateTimeFormat('fa-IR', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  }).format(date)
}

const fetchMessages = async () => {
  try {
    const response = await api.get('/messages/inbox/')
    messages.value = response.data.results || response.data
  } catch (error) {
    console.error('Error fetching messages:', error)
  } finally {
    loading.value = false
  }
}

const viewMessage = (id) => {
  router.push(`/messages/${id}`)
}

onMounted(() => {
  fetchMessages()
})
</script>

