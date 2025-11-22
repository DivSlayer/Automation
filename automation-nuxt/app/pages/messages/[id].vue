<template>
  <div class="max-w-4xl mx-auto">
    <NuxtLink to="/messages" class="text-blue-600 hover:underline mb-4 inline-block">
      ← بازگشت به صندوق ورودی
    </NuxtLink>

    <div v-if="loading" class="text-center py-8">
      <p class="text-gray-500">در حال بارگذاری...</p>
    </div>

    <div v-else-if="message" class="bg-white rounded-lg shadow p-6">
      <div class="border-b pb-4 mb-4">
        <h1 class="text-2xl font-bold mb-2">{{ message.subject }}</h1>
        <div class="text-sm text-gray-600">
          <p>از: {{ message.sender.full_name || message.sender.username }}</p>
          <p>به: {{ message.recipient.full_name || message.recipient.username }}</p>
          <p>تاریخ: {{ formatDate(message.created_at) }}</p>
        </div>
      </div>

      <div class="prose max-w-none mb-6">
        <p class="whitespace-pre-wrap">{{ message.body }}</p>
      </div>

      <div v-if="message.attachments && message.attachments.length > 0" class="mb-6">
        <h3 class="font-semibold mb-2">پیوست‌ها:</h3>
        <div class="space-y-2">
          <a
            v-for="attachment in message.attachments"
            :key="attachment.id"
            :href="attachment.file_url"
            target="_blank"
            class="block px-4 py-2 bg-gray-100 rounded hover:bg-gray-200"
          >
            📎 {{ attachment.original_name }}
          </a>
        </div>
      </div>

      <div class="flex gap-3">
        <NuxtLink
          :to="`/messages/send?reply_to=${message.id}`"
          class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
        >
          پاسخ
        </NuxtLink>
      </div>
    </div>
  </div>
</template>

<script setup>
definePageMeta({
  middleware: ['auth', 'approved']
})

const route = useRoute()
const api = useApi()

const loading = ref(true)
const message = ref(null)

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

const fetchMessage = async () => {
  try {
    const response = await api.get(`/messages/${route.params.id}/`)
    message.value = response.data
    
    // Mark as read if recipient
    if (!response.data.is_read && response.data.recipient.id === useAuthStore().user?.id) {
      await api.post(`/messages/${route.params.id}/mark_read/`)
    }
  } catch (error) {
    console.error('Error fetching message:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchMessage()
})
</script>

