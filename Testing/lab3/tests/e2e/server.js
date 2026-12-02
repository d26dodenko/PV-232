import { preview } from 'vite';
import { createApp } from '../../back/app.js';
import { createShop } from '../../back/shop.js';

const close = (server) => new Promise((resolve, reject) => {
  server.close((error) => error ? reject(error) : resolve());
});

export default async function startStore() {
  const shop = createShop(':memory:');
  const api = createApp(shop).listen(3001, '127.0.0.1');
  try {
    await new Promise((resolve, reject) => {
      api.once('listening', resolve);
      api.once('error', reject);
    });
    const frontend = await preview({
      configFile: 'front/vite.config.js',
      preview: { host: '127.0.0.1', port: 4173, strictPort: true },
    });
    return async () => {
      try {
        await Promise.all([close(frontend.httpServer), close(api)]);
      } finally {
        shop.close();
      }
    };
  } catch (error) {
    if (api.listening) await close(api);
    shop.close();
    throw error;
  }
}
