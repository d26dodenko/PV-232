import assert from 'node:assert/strict'
import { once } from 'node:events'
import test from 'node:test'
import { createShop } from '../../server/app.js'

const user = { name: 'Илья', email: 'ilya@example.test', password: 'test-password' }
const order = { items: [{ productId: 2, quantity: 2 }] }

async function setup(context) {
  const server = createShop()
  server.listen(0, '127.0.0.1')
  await once(server, 'listening')
  context.after(() => new Promise(resolve => server.close(resolve)))
  return async (path, { method = 'GET', body, cookie = '' } = {}) => {
    const response = await fetch(`http://127.0.0.1:${server.address().port}/api${path}`, {
      method,
      headers: { Cookie: cookie, 'Content-Type': 'application/json' },
      body: typeof body === 'string' ? body : JSON.stringify(body)
    })
    return {
      status: response.status, headers: response.headers, data: await response.json(),
      cookie: response.headers.get('set-cookie')?.split(';')[0]
    }
  }
}

test('каталог отвечает результатами поиска', async context => {
  const request = await setup(context)
  const reply = await request('/catalog?' + new URLSearchParams({ q: 'шерсть' }))
  assert.equal((await request('/health')).status, 200)
  assert.equal(reply.status, 200)
  assert.deepEqual(reply.data.map(item => item.title), ['Шерсть'])
})

test('регистрация → выход → вход восстанавливает сессию', async context => {
  const request = await setup(context)
  const registered = await request('/register', { method: 'POST', body: user })
  assert.equal(registered.status, 201)
  assert.match(registered.headers.get('set-cookie'), /HttpOnly/)
  assert.deepEqual((await request('/session', { cookie: registered.cookie })).data.user,
    { name: user.name, email: user.email })
  assert.equal((await request('/logout', { method: 'POST', cookie: registered.cookie })).status, 200)
  assert.equal((await request('/session', { cookie: registered.cookie })).data.user, null)
  const loggedIn = await request('/login', { method: 'POST', body: user })
  assert.equal(loggedIn.status, 200)
  assert.equal((await request('/session', { cookie: loggedIn.cookie })).data.user.email, user.email)
})

test('повторная регистрация и неверный пароль отклоняются', async context => {
  const request = await setup(context)
  await request('/register', { method: 'POST', body: user })
  assert.equal((await request('/register', { method: 'POST', body: user })).status, 409)
  assert.equal((await request('/login', { method: 'POST', body: { ...user, password: 'incorrect' } })).status, 401)
})

test('гостю требуется вход для оформления и просмотра', async context => {
  const request = await setup(context)
  assert.equal((await request('/orders', { method: 'POST', body: order })).status, 401)
  assert.equal((await request('/orders/1')).status, 401)
})

test('заказ сохраняется и доступен владельцу по ID', async context => {
  const request = await setup(context)
  const owner = await request('/register', { method: 'POST', body: user })
  const created = await request('/orders', { method: 'POST', body: order, cookie: owner.cookie })
  assert.equal(created.status, 201)
  assert.equal(created.headers.get('location'), `/api/orders/${created.data.id}`)
  assert.deepEqual(created.data.items, [{ productId: 2, quantity: 2, title: 'Очень Вкусный Человек', unitPrice: 4500 }])
  assert.equal(created.data.total, 9000)
  const found = await request(`/orders/${created.data.id}`, { cookie: owner.cookie })
  assert.equal(found.status, 200)
  assert.deepEqual(found.data, created.data)
  const other = await request('/register', { method: 'POST', body: { ...user, email: 'other@example.test' } })
  assert.equal((await request(`/orders/${created.data.id}`, { cookie: other.cookie })).status, 404)
})

test('пустой заказ и битый JSON дают 400', async context => {
  const request = await setup(context)
  const registered = await request('/register', { method: 'POST', body: user })
  assert.equal((await request('/orders', { method: 'POST', body: { items: [] }, cookie: registered.cookie })).status, 400)
  assert.equal((await request('/orders', { method: 'POST', body: '{', cookie: registered.cookie })).status, 400)
})
