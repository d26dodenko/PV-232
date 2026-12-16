import { reactive } from 'vue'

export const shop = reactive({ user: null, cart: [] })

export async function api(path, { method = 'GET', body } = {}) {
  const response = await fetch(`/api${path}`, {
    method,
    headers: body === undefined ? {} : { 'Content-Type': 'application/json' },
    body: body === undefined ? undefined : JSON.stringify(body)
  })
  const data = await response.json()
  if (!response.ok) throw new Error(data.error)
  return data
}

export function addToCart(product) {
  const line = shop.cart.find(item => item.productId === product.id)
  if (!line) shop.cart.push({ productId: product.id, quantity: 1 })
  else if (line.quantity < 10) line.quantity++
}

export function formatPrice(price) {
  return new Intl.NumberFormat('ru-RU').format(price) + ' ₽'
}
