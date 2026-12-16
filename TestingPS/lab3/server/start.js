import { createShop } from './app.js'

const port = Number(process.env.SHOP_API_PORT ?? 4174)
const filename = process.env.SHOP_DATABASE ?? 'bruno.sqlite'

createShop({ filename }).listen(port, '127.0.0.1', () => {
  console.log(`Bruno Records API: http://127.0.0.1:${port}`)
})
