export const useApi = () => {
  const { $api } = useNuxtApp()
  if (!$api) {
    throw new Error('API plugin not initialized')
  }
  return $api
}

