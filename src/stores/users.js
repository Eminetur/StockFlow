
import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '@/services/api'

export const useUsersStore = defineStore('users', () => {
  const users = ref([])
  const loading = ref(false)

  // Veritabanından kullanıcıları getir
  async function fetchUsers() {
    loading.value = true

    try {
      const response = await api.get('/users/')
      users.value = response.data.map(user => ({
        ...user,
        lastLogin: user.last_login
          ? new Date(user.last_login).toLocaleString('tr-TR')
          : '-'
      }))
    } catch (error) {
      console.error('Kullanıcılar yüklenemedi:', error)
      throw error
    } finally {
      loading.value = false
    }
  }

  // Yeni kullanıcı ekle
  async function addUser(userData) {
    const response = await api.post('/users/', userData)
    await fetchUsers()
    return response.data
  }

  // Kullanıcı güncelle
  async function updateUser(id, userData) {
    const response = await api.put(`/users/${id}`, userData)
    await fetchUsers()
    return response.data
  }

  // Kullanıcı sil
  async function deleteUser(id) {
    await api.delete(`/users/${id}`)
    await fetchUsers()
  }

  return {
    users,
    loading,
    fetchUsers,
    addUser,
    updateUser,
    deleteUser
  }
})
