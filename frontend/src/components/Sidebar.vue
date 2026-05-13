<template>
  <aside class="sidebar">
    <div class="sidebar-header">
      <h3>笔记列表</h3>
      <span class="note-count">{{ notes.length }} 篇</span>
    </div>
    <div v-if="searchQuery" class="search-notice">
      搜索 "{{ searchQuery }}" <button @click="$emit('clearSearch')">✕ 清除</button>
    </div>
    <div v-if="loading" class="sidebar-loading">加载中…</div>
    <div v-else-if="notes.length === 0" class="sidebar-empty">
      <p v-if="searchQuery">没有找到匹配的笔记</p>
      <p v-else>还没有笔记<br/>点击上方 "+ 新建" 开始</p>
    </div>
    <div v-else class="sidebar-list">
      <div
        v-for="note in notes"
        :key="note.id"
        :class="['sidebar-item', { active: note.id === currentId }]"
        @click="$emit('select', note.id)"
      >
        <div class="item-title">{{ note.title }}</div>
        <div class="item-date">{{ formatDate(note.updated_at) }}</div>
        <button
          class="item-delete"
          @click.stop="confirmDelete(note)"
          title="删除"
        >
          🗑
        </button>
      </div>
    </div>
  </aside>
</template>

<script setup>
defineProps({
  notes: Array,
  currentId: String,
  loading: Boolean,
  searchQuery: String,
})
const emit = defineEmits(['select', 'delete', 'clearSearch'])

const formatDate = (dateStr) => {
  if (!dateStr) return ''
  const d = new Date(dateStr)
  const now = new Date()
  const diff = now - d
  if (diff < 60000) return '刚刚'
  if (diff < 3600000) return `${Math.floor(diff / 60000)} 分钟前`
  if (diff < 86400000) return `${Math.floor(diff / 3600000)} 小时前`
  return d.toLocaleDateString('zh-CN')
}

const confirmDelete = (note) => {
  if (confirm(`确定删除笔记「${note.title}」？`)) {
    emit('delete', note.id)
  }
}
</script>