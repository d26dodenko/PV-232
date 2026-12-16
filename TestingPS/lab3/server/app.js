import { createHash, randomBytes, scryptSync, timingSafeEqual } from 'node:crypto'
import { createServer } from 'node:http'
import { DatabaseSync } from 'node:sqlite'
import { calculateOrder, credentials, InputError, searchCatalog } from './domain.js'

const sessionAge = 8 * 60 * 60
const digest = value => createHash('sha256').update(value).digest('hex')

function respond(response, status, data, headers = {}) {
  response.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...headers })
  response.end(JSON.stringify(data))
}

async function readJson(request) {
  const chunks = []
  let length = 0
  for await (const chunk of request) {
    length += chunk.length
    if (length > 32_768) throw new InputError('Слишком большой запрос')
    chunks.push(chunk)
  }
  try {
    return JSON.parse(Buffer.concat(chunks).toString('utf8'))
  } catch {
    throw new InputError('Некорректный JSON')
  }
}

export function createShop({ filename = ':memory:', secureCookies = false } = {}) {
  const db = new DatabaseSync(filename)
  db.exec(`
    CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE,
      salt TEXT NOT NULL, password_hash TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS sessions (
      token TEXT PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id), expires INTEGER NOT NULL
    );
    CREATE TABLE IF NOT EXISTS orders (
      id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id), payload TEXT NOT NULL
    );
  `)

  function cookie(token, age) {
    return { 'Set-Cookie': `session=${token}; Max-Age=${age}; Path=/; HttpOnly; SameSite=Lax${secureCookies ? '; Secure' : ''}` }
  }

  function signIn(response, user, status) {
    const token = randomBytes(32).toString('hex')
    db.prepare('DELETE FROM sessions WHERE expires <= ?').run(Date.now())
    db.prepare('INSERT INTO sessions VALUES (?, ?, ?)').run(digest(token), user.id, Date.now() + sessionAge * 1000)
    respond(response, status, { name: user.name, email: user.email }, cookie(token, sessionAge))
  }

  const server = createServer(async (request, response) => {
    try {
      const { pathname, searchParams } = new URL(request.url, 'http://localhost')
      const route = `${request.method} ${pathname}`
      const token = request.headers.cookie?.match(/(?:^|;\s*)session=([a-f0-9]{64})(?:;|$)/)?.[1]
      const sessionKey = token && digest(token)
      const user = sessionKey && db.prepare(`
        SELECT users.id, name, email FROM sessions JOIN users ON sessions.user_id = users.id
        WHERE token = ? AND expires > ?
      `).get(sessionKey, Date.now())

      switch (route) {
        case 'GET /api/health':
          return respond(response, 200, { ok: true })
        case 'GET /api/catalog':
          return respond(response, 200, searchCatalog(searchParams.get('q') ?? '', searchParams.get('edition') ?? ''))
        case 'GET /api/session':
          return respond(response, 200, { user: user ? { name: user.name, email: user.email } : null })
        case 'POST /api/register': {
          const { name, email, password } = credentials(await readJson(request), true)
          if (db.prepare('SELECT id FROM users WHERE email = ?').get(email)) {
            return respond(response, 409, { error: 'Email уже зарегистрирован' })
          }
          const salt = randomBytes(16).toString('hex')
          const hash = scryptSync(password, salt, 64).toString('hex')
          const result = db.prepare('INSERT INTO users (name, email, salt, password_hash) VALUES (?, ?, ?, ?)')
            .run(name, email, salt, hash)
          return signIn(response, { id: result.lastInsertRowid, name, email }, 201)
        }
        case 'POST /api/login': {
          const { email, password } = credentials(await readJson(request))
          const account = db.prepare('SELECT * FROM users WHERE email = ?').get(email)
          const actual = scryptSync(password, account?.salt ?? 'unused-for-missing-account', 64)
          if (!account || !timingSafeEqual(actual, Buffer.from(account.password_hash, 'hex'))) {
            return respond(response, 401, { error: 'Неверный email или пароль' })
          }
          return signIn(response, account, 200)
        }
        case 'POST /api/logout':
          if (sessionKey) db.prepare('DELETE FROM sessions WHERE token = ?').run(sessionKey)
          return respond(response, 200, { ok: true }, cookie('', 0))
        case 'POST /api/orders': {
          if (!user) return respond(response, 401, { error: 'Войдите, чтобы оформить заказ' })
          const order = calculateOrder((await readJson(request))?.items)
          const result = db.prepare('INSERT INTO orders (user_id, payload) VALUES (?, ?)')
            .run(user.id, JSON.stringify(order))
          const id = Number(result.lastInsertRowid)
          return respond(response, 201, { id, ...order }, { Location: `/api/orders/${id}` })
        }
      }

      const match = route.match(/^GET \/api\/orders\/(\d+)$/)
      if (match) {
        if (!user) return respond(response, 401, { error: 'Войдите, чтобы посмотреть заказ' })
        const order = db.prepare('SELECT id, payload FROM orders WHERE id = ? AND user_id = ?')
          .get(Number(match[1]), user.id)
        if (order) return respond(response, 200, { id: order.id, ...JSON.parse(order.payload) })
      }
      return respond(response, 404, { error: 'Запись не найдена' })
    } catch (error) {
      if (error instanceof InputError) return respond(response, 400, { error: error.message })
      console.error(error)
      return respond(response, 500, { error: 'Внутренняя ошибка сервера' })
    }
  })
  server.once('close', () => db.close())
  return server
}
