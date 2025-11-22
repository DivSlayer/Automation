<template>
  <div class="max-w-2xl mx-auto mt-20">
    <div class="bg-white rounded-lg shadow-lg p-8 text-center">
      <div class="mb-6">
        <svg class="mx-auto h-16 w-16 text-yellow-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
        </svg>
      </div>
      <h1 class="text-2xl font-bold mb-4">در انتظار تایید</h1>
      <p class="text-gray-600 mb-6">
        حساب کاربری شما ایجاد شده است اما هنوز توسط سرپرست تایید نشده است.
        لطفاً تا تایید نهایی صبر کنید.
      </p>
      <button
        @click="handleLogout"
        class="px-6 py-2 bg-gray-600 text-white rounded hover:bg-gray-700"
      >
        خروج
      </button>
    </div>
  </div>
</template>

<script setup>
definePageMeta({
  middleware: 'auth',
  layout: 'default'
})

const authStore = useAuthStore()
const router = useRouter()

const handleLogout = async () => {
  authStore.logout()
  await router.push('/login')
}
</script>

