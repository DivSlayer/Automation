<template>
  <div>
    <div class="mb-6">
      <h1 class="text-3xl font-bold text-gray-900 mb-2">
        خوش آمدید، {{ authStore.fullName }}
      </h1>
      <p class="text-gray-600">
        {{ authStore.user?.position || 'سمت ثبت نشده' }} | {{ authStore.user?.department || 'بخش ثبت نشده' }}
      </p>
    </div>

    <div v-if="!authStore.isApproved" class="bg-yellow-100 border-r-4 border-yellow-500 p-4 mb-6 rounded">
      <p class="text-yellow-800">
        حساب شما هنوز توسط سرپرست تایید نشده است. لطفاً تا تایید نهایی صبر کنید.
      </p>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <!-- Attendance Card -->
      <div class="bg-white rounded-lg shadow p-6">
        <h2 class="text-xl font-semibold mb-4">وضعیت حضور امروز</h2>
        <div v-if="loading" class="text-center py-8">
          <p class="text-gray-500">در حال بارگذاری...</p>
        </div>
        <div v-else-if="todayAttendance">
          <div class="text-center">
            <p class="text-gray-600 mb-2">زمان ورود</p>
            <p class="text-3xl font-bold text-green-600">{{ formatTime(todayAttendance.time_in) }}</p>
            <div v-if="todayAttendance.time_out" class="mt-4">
              <p class="text-gray-600">زمان خروج: <strong>{{ formatTime(todayAttendance.time_out) }}</strong></p>
            </div>
            <button
              v-else-if="authStore.isApproved"
              @click="clockOut"
              class="mt-4 px-6 py-2 bg-red-600 text-white rounded hover:bg-red-700"
            >
              ثبت خروج
            </button>
          </div>
        </div>
        <div v-else class="text-center">
          <p class="text-gray-500 mb-4">امروز هنوز ورود خود را ثبت نکرده‌اید.</p>
          <button
            v-if="authStore.isApproved"
            @click="clockIn"
            class="px-6 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
          >
            ثبت ورود
          </button>
          <p v-else class="text-gray-500">تا زمان تایید سرپرست امکان ثبت حضور وجود ندارد.</p>
        </div>
      </div>

      <!-- Quick Actions Card -->
      <div class="bg-white rounded-lg shadow p-6">
        <h2 class="text-xl font-semibold mb-4">دسترسی‌های سریع</h2>
        <div class="space-y-3">
          <NuxtLink
            v-if="authStore.isApproved"
            to="/messages/send"
            class="block w-full px-4 py-2 bg-blue-50 text-blue-700 rounded hover:bg-blue-100 text-center"
          >
            ارسال پیام داخلی
          </NuxtLink>
          <button
            v-else
            disabled
            class="block w-full px-4 py-2 bg-gray-100 text-gray-400 rounded cursor-not-allowed text-center"
          >
            ارسال پیام داخلی
          </button>
          
          <NuxtLink
            v-if="authStore.isApproved"
            to="/leaves/create"
            class="block w-full px-4 py-2 bg-gray-50 text-gray-700 rounded hover:bg-gray-100 text-center"
          >
            ثبت درخواست مرخصی
          </NuxtLink>
          <button
            v-else
            disabled
            class="block w-full px-4 py-2 bg-gray-100 text-gray-400 rounded cursor-not-allowed text-center"
          >
            ثبت درخواست مرخصی
          </button>
        </div>
        
        <div v-if="unreadCount > 0" class="mt-4 p-3 bg-blue-50 rounded">
          <p class="text-sm text-blue-700">
            پیام‌های خوانده‌نشده: <strong>{{ unreadCount }}</strong>
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
definePageMeta({
  middleware: 'auth'
})

const authStore = useAuthStore()
const api = useApi()

const loading = ref(true)
const todayAttendance = ref(null)
const unreadCount = ref(0)

const formatTime = (time) => {
  if (!time) return ''
  const [hours, minutes] = time.split(':')
  return `${hours}:${minutes}`
}

const fetchTodayAttendance = async () => {
  try {
    const response = await api.get('/attendance/today/')
    todayAttendance.value = response.data
  } catch (error) {
    if (error.response?.status !== 404) {
      console.error('Error fetching attendance:', error)
    }
  }
}

const fetchUnreadCount = async () => {
  try {
    const response = await api.get('/messages/unread_count/')
    unreadCount.value = response.data.count
  } catch (error) {
    console.error('Error fetching unread count:', error)
  }
}

const clockIn = async () => {
  try {
    await api.post('/attendance/clock_in/')
    await fetchTodayAttendance()
  } catch (error) {
    alert(error.response?.data?.error || 'خطا در ثبت ورود')
  }
}

const clockOut = async () => {
  try {
    await api.post('/attendance/clock_out/')
    await fetchTodayAttendance()
  } catch (error) {
    alert(error.response?.data?.error || 'خطا در ثبت خروج')
  }
}

onMounted(async () => {
  await Promise.all([fetchTodayAttendance(), fetchUnreadCount()])
  loading.value = false
})
</script>

