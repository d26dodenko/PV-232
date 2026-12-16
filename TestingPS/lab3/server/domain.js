import { getProductById, products } from '../src/data/products.js'

export class InputError extends Error {}

export function searchCatalog(query, edition = '') {
  const term = query.trim().toLocaleLowerCase('ru')
  return products.filter(product => {
    const reissue = product.meta.includes('Переиздание')
    return (!edition || reissue === (edition === 'reissue')) &&
      `${product.title} ${product.artist}`.toLocaleLowerCase('ru').includes(term)
  })
}

export function priceInRubles(product) {
  return Number(product.price.replaceAll(' ', ''))
}

export function calculateOrder(cart) {
  if (!Array.isArray(cart) || cart.length === 0) throw new InputError('Корзина пуста')

  const quantities = new Map()
  for (const item of cart) {
    if (!item || !Number.isInteger(item.quantity) || item.quantity < 1) {
      throw new InputError('Укажите целое количество от 1 до 10')
    }
    const product = getProductById(item.productId)
    if (!product) throw new InputError('Пластинка не найдена')
    const quantity = (quantities.get(product.id) ?? 0) + item.quantity
    if (quantity > 10) throw new InputError('Укажите целое количество от 1 до 10')
    quantities.set(product.id, quantity)
  }

  const items = [...quantities].map(([productId, quantity]) => {
    const product = getProductById(productId)
    return { productId, title: product.title, quantity, unitPrice: priceInRubles(product) }
  })
  return { items, total: items.reduce((sum, item) => sum + item.unitPrice * item.quantity, 0) }
}

export function credentials(body, register = false) {
  const email = typeof body?.email === 'string' ? body.email.trim().toLowerCase() : ''
  const password = body?.password
  const name = typeof body?.name === 'string' ? body.name.trim() : ''
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || email.length > 254) {
    throw new InputError('Введите корректный email')
  }
  if (typeof password !== 'string' || password.length < 6 || password.length > 128) {
    throw new InputError('Пароль должен содержать от 6 до 128 символов')
  }
  if (register && (!name || name.length > 80)) throw new InputError('Введите имя до 80 символов')
  return { name, email, password }
}
