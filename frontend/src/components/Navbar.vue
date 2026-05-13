<template>
  <nav class="navbar">
    <div class="navbar-left">
      <span class="logo">📒 openNote</span>
    </div>
    <div class="navbar-center">
      <div class="search-box">
        <input
          v-model="query"
          type="text"
          placeholder="搜索笔记…"
          @keydown.enter="doSearch"
        />
        <button @click="clearSearch" v-if="query">✕</button>
      </div>
    </div>
    <div class="navbar-right">
      <button class="btn-new" @click="$emit('newNote')">+ 新建</button>
      <button class="btn-icon" @click="$emit('toggleTheme')" :title="theme === 'light' ? '暗色模式' : '亮色模式'">
        {{ theme === 'light' ? '🌙' : '☀️' }}
      </button>
      <span class="user-info">{{ auth.username }}</span>
      <button class="btn-logout" @click="handleLogout">退出</button>
    </div>
  </nav>
</template>

<script setup>
import { ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

defineProps({ theme: String })
const emit = defineEmits(['toggleTheme', 'search', 'newNote'])

const router = useRouter()
const auth = useAuthStore()
const query = ref('')

let debounceTimer = null

watch(query, (val) => {
  clearTimeout(debounceTimer)
  debounceTimer = setTimeout(() => emit('search', val), 300)
})

const doSearch = () => emit('search', query.value)
const clearSearch = () => {
  query.value = ''
  emit('search', '')
}

const handleLogout = () => {
  auth.logout()
  router.push('/login')
}
</script>