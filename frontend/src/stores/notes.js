import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '../utils/api'

export const useNotesStore = defineStore('notes', () => {
  const notes = ref([])
  const currentNote = ref(null)
  const isLoading = ref(false)
  const searchQuery = ref('')

  const fetchNotes = async () => {
    isLoading.value = true
    try {
      const { data } = await api.get('/notes')
      notes.value = data
    } finally {
      isLoading.value = false
    }
  }

  const fetchNote = async (id) => {
    const { data } = await api.get(`/notes/${id}`)
    currentNote.value = data
    return data
  }

  const createNote = async (title, content = '') => {
    const { data } = await api.post('/notes', { title, content })
    notes.value.unshift(data)
    currentNote.value = data
    return data
  }

  const updateNote = async (id, payload) => {
    const { data } = await api.put(`/notes/${id}`, payload)
    currentNote.value = data
    const idx = notes.value.findIndex((n) => n.id === id)
    if (idx >= 0) {
      notes.value[idx] = { ...notes.value[idx], ...payload, updated_at: data.updated_at }
    }
    return data
  }

  const deleteNote = async (id) => {
    await api.delete(`/notes/${id}`)
    notes.value = notes.value.filter((n) => n.id !== id)
    if (currentNote.value?.id === id) {
      currentNote.value = null
    }
  }

  const searchNotes = async (q) => {
    const { data } = await api.get('/notes/search', { params: { q } })
    return data
  }

  const uploadImage = async (file) => {
    const formData = new FormData()
    formData.append('file', file)
    const { data } = await api.post('/notes/upload/image', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
    return data.url
  }

  return { notes, currentNote, isLoading, searchQuery, fetchNotes, fetchNote, createNote, updateNote, deleteNote, searchNotes, uploadImage }
})