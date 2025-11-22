<template>
  <div>
    <NuxtLayout>
      <NuxtPage />
    </NuxtLayout>
  </div>
</template>

<script setup>
const authStore = useAuthStore()

// Fetch user on app init if we have a session
onMounted(async () => {
  await authStore.fetchUser()
})
</script>

