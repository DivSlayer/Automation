<template>
  <div class="min-h-screen bg-gray-50">
    <nav class="bg-gray-900 text-white shadow-lg">
      <div class="container mx-auto px-4">
        <div class="flex justify-between items-center h-16">
          <NuxtLink to="/" class="text-xl font-bold">اتوماسیون سازمانی</NuxtLink>
          
          <div class="flex items-center gap-4">
            <template v-if="authStore.isAuthenticated">
              <NuxtLink to="/" class="px-3 py-2 hover:bg-gray-800 rounded">داشبورد</NuxtLink>
              <NuxtLink to="/attendance" class="px-3 py-2 hover:bg-gray-800 rounded">حضور و غیاب</NuxtLink>
              <NuxtLink to="/leaves" class="px-3 py-2 hover:bg-gray-800 rounded">مرخصی</NuxtLink>
              <NuxtLink to="/messages" class="px-3 py-2 hover:bg-gray-800 rounded">پیام‌ها</NuxtLink>
              <NuxtLink v-if="authStore.isStaff" to="/personnel" class="px-3 py-2 hover:bg-gray-800 rounded">کاربران</NuxtLink>
              
              <div class="flex items-center gap-3 mr-4">
                <span class="text-sm">{{ authStore.fullName }}</span>
                <button @click="handleLogout" class="px-3 py-2 bg-red-600 hover:bg-red-700 rounded">خروج</button>
              </div>
            </template>
            <template v-else>
              <NuxtLink to="/login" class="px-3 py-2 hover:bg-gray-800 rounded">ورود</NuxtLink>
              <NuxtLink to="/register" class="px-3 py-2 bg-blue-600 hover:bg-blue-700 rounded px-4 py-2">ثبت‌نام</NuxtLink>
            </template>
          </div>
        </div>
      </div>
    </nav>
    
    <main class="container mx-auto px-4 py-8">
      <slot />
    </main>
  </div>
</template>

<script setup>
const authStore = useAuthStore()

const handleLogout = async () => {
  authStore.logout()
  await navigateTo('/login')
}
</script>

