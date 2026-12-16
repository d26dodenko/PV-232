import { once } from 'node:events'
import { createServer } from 'vite'
import { createShop } from '../../server/app.js'

export default async function setup() {
  const api = createShop()
  api.listen(0, '127.0.0.1')
  await once(api, 'listening')
  const stopApi = () => new Promise(resolve => {
    api.close(resolve)
    api.closeAllConnections()
  })

  try {
    const frontend = await createServer({
      server: {
        host: '127.0.0.1', port: 0, strictPort: true,
        proxy: { '/api': `http://127.0.0.1:${api.address().port}` }
      }
    })
    try {
      await frontend.listen()
      process.env.SHOP_TEST_URL = `http://127.0.0.1:${frontend.httpServer.address().port}`
    } catch (error) {
      await frontend.close()
      throw error
    }
    return async () => {
      await Promise.all([frontend.close(), stopApi()])
    }
  } catch (error) {
    await stopApi()
    throw error
  }
}
