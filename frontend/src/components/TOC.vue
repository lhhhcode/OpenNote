<template>
  <aside class="toc" v-if="headings.length > 0">
    <h4 class="toc-title">目录</h4>
    <ul class="toc-list">
      <li
        v-for="(h, i) in headings"
        :key="i"
        :class="['toc-item', `toc-level-${h.level}`]"
        @click="$emit('navigate', i)"
      >
        {{ h.text || '(空标题)' }}
      </li>
    </ul>
  </aside>
  <aside class="toc toc-empty" v-else>
    <h4 class="toc-title">目录</h4>
    <p class="toc-hint">使用标题语法生成目录</p>
  </aside>
</template>

<script setup>
defineProps({ headings: Array })
defineEmits(['navigate'])
</script>