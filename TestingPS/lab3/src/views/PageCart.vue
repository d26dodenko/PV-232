<template>
  <main class="container checkout">
    <h1>Корзина</h1>
    <template v-if="lines.length">
      <ul class="items">
        <li v-for="line in lines" :key="line.productId">
          <RouterLink :to="{ name: 'product', params: { id: line.productId } }">{{ line.product.title }}</RouterLink>
          <label>
            Количество
            <select v-model.number="line.item.quantity" :aria-label="'Количество: ' + line.product.title" :disabled="busy">
              <option v-for="quantity in 10" :key="quantity" :value="quantity">{{ quantity }}</option>
            </select>
          </label>
          <span>{{ formatPrice(line.subtotal) }}</span>
          <button class="btn btn--outline" :disabled="busy" @click="remove(line.productId)">Удалить</button>
        </li>
      </ul>
      <p class="total">Итого: {{ formatPrice(total) }}</p>
      <button v-if="shop.user" class="btn btn--primary" :disabled="busy" @click="checkout">Оформить заказ</button>
      <RouterLink v-else to="/auth?next=cart" class="btn btn--primary">Войти для оформления</RouterLink>
      <p v-if="error" role="alert">{{ error }}</p>
    </template>
    <template v-else>
      <p>Корзина пуста</p>
      <RouterLink to="/">В каталог</RouterLink>
    </template>
  </main>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import { getProductById } from '../data/products.js'
import { api, formatPrice, shop } from '../shop.js'

const router = useRouter()
const busy = ref(false)
const error = ref('')
const lines = computed(() => shop.cart.map(item => {
  const product = getProductById(item.productId)
  return { item, productId: item.productId, product, subtotal: Number(product.price.replaceAll(' ', '')) * item.quantity }
}))
const total = computed(() => lines.value.reduce((sum, line) => sum + line.subtotal, 0))

function remove(productId) {
  shop.cart = shop.cart.filter(item => item.productId !== productId)
}

async function checkout() {
  busy.value = true
  error.value = ''
  try {
    const { id } = await api('/orders', { method: 'POST', body: { items: shop.cart } })
    shop.cart = []
    await router.push({ name: 'order', params: { id } })
  } catch (failure) {
    error.value = failure.message
  } finally {
    busy.value = false
  }
}
</script>

<style scoped>
.checkout { margin-block: 36px; }
.items { list-style: none; padding: 0; }
.items li { display: flex; flex-wrap: wrap; gap: 16px; align-items: center; padding: 16px 0; border-bottom: 1px solid #26262e; }
.items select { margin-left: 6px; background: #16161b; color: inherit; }
.total { margin-block: 18px; font-size: 1.2rem; }
</style>
