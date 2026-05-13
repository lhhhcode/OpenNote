<template>
  <div class="editor-page">
    <Navbar
      :theme="theme"
      @toggle-theme="$emit('toggleTheme')"
      @search="handleSearch"
      @new-note="handleNewNote"
    />
    <div class="editor-body">
      <Sidebar
        :notes="filteredNotes"
        :current-id="currentNote?.id"
        :loading="notesStore.isLoading"
        :search-query="searchMode"
        @select="handleSelectNote"
        @delete="handleDeleteNote"
        @clear-search="searchMode = ''"
        ref="sidebarRef"
      />
      <div class="editor-main">
        <MilkdownEditor
          v-if="currentNote"
          :key="currentNote.id"
          :note-id="currentNote.id"
          :content="currentNote.content"
          :title="currentNote.title"
          @update:content="onContentChange"
          @update:title="onTitleChange"
          @headings="headings = $event"
          ref="editorRef"
        />
        <div v-else class="empty-state">
          <div class="empty-icon">📝</div>
          <h2>欢迎使用 openNote</h2>
          <p>从左侧选择一个笔记，或创建一个新笔记开始写作</p>
          <button class="btn-primary" @click="handleNewNote">新建笔记</button>
        </div>
      </div>
      <TOC
        :headings="headings"
        @navigate="onTOCNavigate"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useNotesStore } from '../stores/notes'
import { useAuthStore } from '../stores/auth'
import Navbar from '../components/Navbar.vue'
import Sidebar from '../components/Sidebar.vue'
import MilkdownEditor from '../components/MilkdownEditor.vue'
import TOC from '../components/TOC.vue'

const props = defineProps({ theme: String })
defineEmits(['toggleTheme'])

const notesStore = useNotesStore()
const auth = useAuthStore()

const headings = ref([])
const searchMode = ref('')
const sidebarRef = ref(null)
const editorRef = ref(null)

let saveTimer = null

const currentNote = computed(() => notesStore.currentNote)
const filteredNotes = computed(() => {
  if (!searchMode.value) return notesStore.notes
  return notesStore.notes.filter(
    (n) =>
      n.title.toLowerCase().includes(searchMode.value.toLowerCase()),
  )
})

const handleSelectNote = async (id) => {
  await notesStore.fetchNote(id)
  headings.value = []
}

const handleDeleteNote = async (id) => {
  clearTimeout(saveTimer)
  await notesStore.deleteNote(id)
  headings.value = []
}

const handleNewNote = async () => {
  searchMode.value = ''
  const title = '无标题笔记'
  await notesStore.createNote(title)
  headings.value = []
}

const handleSearch = async (query) => {
  if (!query) {
    searchMode.value = ''
    return
  }
  try {
    const results = await notesStore.searchNotes(query)
    searchMode.value = query
    notesStore.notes = results
  } catch {
    searchMode.value = query
  }
}

const onContentChange = (content) => {
  if (!currentNote.value) return
  clearTimeout(saveTimer)
  saveTimer = setTimeout(async () => {
    if (!currentNote.value) return
    try {
      await notesStore.updateNote(currentNote.value.id, { content })
    } catch {
      // ignore save errors
    }
  }, 800)
}

const onTitleChange = async (title) => {
  if (!currentNote.value) return
  try {
    await notesStore.updateNote(currentNote.value.id, { title })
  } catch {
    // ignore save errors
  }
}

const onTOCNavigate = (index) => {
  editorRef.value?.scrollToHeading(index)
}

onMounted(() => {
  notesStore.fetchNotes()
})
</script>