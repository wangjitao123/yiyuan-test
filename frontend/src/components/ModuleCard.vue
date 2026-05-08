<script setup lang="ts">
defineProps<{
  title: string
  description: string
  status: string
}>()
</script>

<template>
  <article class="module-card">
    <div class="module-card__header">
      <h3>{{ title }}</h3>
      <span>{{ status }}</span>
    </div>
    <p>{{ description }}</p>
  </article>
</template>

<style scoped>
.module-card {
  padding: 1.25rem;
  border-radius: 16px;
  background: #ffffff;
  box-shadow: 0 16px 32px rgba(15, 23, 42, 0.08);
  border: 1px solid #dbeafe;
}

.module-card__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

h3 {
  margin: 0;
  font-size: 1.05rem;
  color: #0f172a;
}

span {
  padding: 0.2rem 0.6rem;
  font-size: 0.8rem;
  color: #1d4ed8;
  background: #dbeafe;
  border-radius: 999px;
}

p {
  margin: 0.85rem 0 0;
  line-height: 1.7;
  color: #334155;
}
</style>
