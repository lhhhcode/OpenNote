import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '../utils/api'

export const useAuthStore = defineStore('auth', () => {
  const username = ref(localStorage.getItem('username') || '')
  const token = ref(localStorage.getItem('token') || '')

  const isLoggedIn = () => !!token.value

  const register = async (user, pwd) => {
    const { data } = await api.post('/auth/register', { username: user, password: pwd })
    token.value = data.access_token
    username.value = user
    localStorage.setItem('token', data.access_token)
    localStorage.setItem('username', user)
  }

  const login = async (user, pwd) => {
    const { data } = await api.post('/auth/login', { username: user, password: pwd })
    token.value = data.access_token
    username.value = user
    localStorage.setItem('token', data.access_token)
    localStorage.setItem('username', user)
  }

  const logout = () => {
    token.value = ''
    username.value = ''
    localStorage.removeItem('token')
    localStorage.removeItem('username')
  }

  return { username, token, isLoggedIn, register, login, logout }
})