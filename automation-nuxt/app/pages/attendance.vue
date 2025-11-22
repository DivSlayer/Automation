<template>
  <div>
    <h1 class="text-2xl font-bold mb-6">حضور و غیاب</h1>

    <div v-if="loading" class="text-center py-8">
      <p class="text-gray-500">در حال بارگذاری...</p>
    </div>

    <div v-else class="space-y-4">
      <div
        v-for="record in attendance"
        :key="record.id"
        class="bg-white rounded-lg shadow p-4"
      >
        <div class="flex justify-between items-center">
          <div>
            <p class="font-semibold">{{ formatDate(record.date) }}</p>
            <p class="text-sm text-gray-600">
              ورود: {{ formatTime(record.time_in) }}
              <span v-if="record.time_out"> | خروج: {{ formatTime(record.time_out) }}</span>
            </p>
          </div>
          <span
            v-if="record.time_out"
            class="px-3 py-1 bg-green-100 text-green-800 rounded text-sm"
          >
            کامل
          </span>
          <span v-else class="px-3 py-1 bg-yellow-100 text-yellow-800 rounded text-sm">
            ناقص
          </span>
        </div>
      </div>

      <div v-if="attendance.length === 0" class="bg-white rounded-lg shadow p-8 text-center">
        <p class="text-gray-500">هیچ رکوردی وجود ندارد.</p>
      </div>
    </div>
  </div>
</template>

<script setup>
definePageMeta({
  middleware: 'auth'
})

const api = useApi()

const loading = ref(true)
const attendance = ref([])

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return new Intl.DateTimeFormat('fa-IR', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  }).format(date)
}

const formatTime = (time) => {
  if (!time) return ''
  const [hours, minutes] = time.split(':')
  return `${hours}:${minutes}`
}

const fetchAttendance = async () => {
  try {
    const response = await api.get('/attendance/')
    attendance.value = response.data.results || response.data
  } catch (error) {
    console.error('Error fetching attendance:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchAttendance()
})
</script>

