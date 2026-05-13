<template>
  <div class="editor-wrapper">
    <div class="editor-title-bar">
      <input
        v-model="noteTitle"
        class="editor-title-input"
        placeholder="笔记标题…"
        @input="onTitleChange"
      />
    </div>
    <div class="editor-content milkdown" ref="editorRoot"></div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { Editor, rootCtx, defaultValueCtx, editorViewCtx, editorViewOptionsCtx } from '@milkdown/kit/core'
import { commonmark } from '@milkdown/kit/preset/commonmark'
import { gfm } from '@milkdown/kit/preset/gfm'
import { history } from '@milkdown/kit/plugin/history'
import { listener, listenerCtx } from '@milkdown/kit/plugin/listener'
import '@milkdown/crepe/theme/common/style.css'
import '@milkdown/crepe/theme/frame.css'

const props = defineProps({
  noteId: String,
  content: String,
  title: String,
})

const emit = defineEmits(['update:content', 'update:title', 'headings'])
const editorRoot = ref(null)
const noteTitle = ref(props.title || '')

let milkEditor = null
let creating = false

const decodeMarkdown = (content) => {
  if (!content) return ''
  return content
    .replace(/\\#/g, '#')
    .replace(/\\\*/g, '*')
    .replace(/\\-/g, '-')
    .replace(/\\>/g, '>')
    .replace(/\\`/g, '`')
    .replace(/\\~/g, '~')
    .replace(/\\\|/g, '|')
}

const createEditor = async () => {
  if (!editorRoot.value || creating) return
  creating = true

  const decodedContent = decodeMarkdown(props.content)

  milkEditor = Editor.make()
    .config((ctx) => {
      ctx.set(rootCtx, editorRoot.value)
      ctx.set(defaultValueCtx, decodedContent || '')
      ctx.set(editorViewOptionsCtx, {
        editable: () => true,
      })
    })
    .use(commonmark)
    .use(gfm)
    .use(history)
    .use(listener)
    .config((ctx) => {
      const mgr = ctx.get(listenerCtx)
      mgr.markdownUpdated((ctx, markdown) => {
        emit('update:content', markdown)
      })
    })

  await milkEditor.create()
  creating = false
}

const scrollToHeading = (index) => {
  if (!milkEditor) return
  milkEditor.action((ctx) => {
    const view = ctx.get(editorViewCtx)
    const doc = view.state.doc
    let count = 0
    doc.descendants((node, pos) => {
      if (node.type.name === 'heading') {
        if (count === index) {
          const dom = view.nodeDOM(pos)
          if (dom) {
            dom.scrollIntoView({ behavior: 'smooth', block: 'start' })
          }
        }
        count++
      }
    })
  })
}

let titleTimer = null
const onTitleChange = () => {
  clearTimeout(titleTimer)
  titleTimer = setTimeout(() => {
    emit('update:title', noteTitle.value)
  }, 500)
}

onMounted(() => {
  createEditor()
})

onUnmounted(async () => {
  if (milkEditor) {
    await milkEditor.destroy()
    milkEditor = null
  }
})

defineExpose({ scrollToHeading })
</script>