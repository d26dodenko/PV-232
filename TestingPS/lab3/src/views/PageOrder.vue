<template>
  <main class="container order">
    <template v-if="order">
      <h1>Заказ №{{ order.id }} оформлен</h1>
      <ul>
        <li v-for="item in order.items" :key="item.productId">{{ item.title }} × {{ item.quantity }}</li>
      </ul>
      <p>Итого: {{ formatPrice(order.total) }}</p>
    </template>
    <p v-else-if="error" role="alert">{{ error }}</p>
    <p v-else role="status">Загружаем заказ</p>
    <RouterLink to="/">Вернуться в каталог</RouterLink>
  </main>
</template>

<script setup>
import { ref, watch } from 'vue'
import { api, formatPrice } from '../shop.js'

const props = defineProps({ id: { type: String, required: true } })
const order = ref(null)
const error = ref('')

watch(() => props.id, async id => {
  order.value = null
  error.value = ''
  try {
    const result = await api(`/orders/${encodeURIComponent(id)}`)
    if (props.id === id) order.value = result
  } catch (failure) {
    if (props.id === id) error.value = failure.message
  }
}, { immediate: true })
</script>

<style scoped>
.order { display: grid; gap: 16px; margin-block: 36px; }
.order ul { padding-inline-start: 24px; }
</style>
