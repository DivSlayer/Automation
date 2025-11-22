export default defineNuxtRouteMiddleware((to, from) => {
  const authStore = useAuthStore()
  
  if (!authStore.isAuthenticated) {
    return navigateTo('/login')
  }
  
  // Check if password change is required
  if (authStore.mustChangePassword && to.path !== '/change-password') {
    return navigateTo('/change-password')
  }
  
  // Redirect to dashboard if trying to access login/register while authenticated
  if ((to.path === '/login' || to.path === '/register') && authStore.isAuthenticated) {
    return navigateTo('/')
  }
})

