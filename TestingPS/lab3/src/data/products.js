export const products = [
  { id: 1, artist: '4 Позиции Бруно', title: 'Шерсть', meta: '2025 · 12" · Новая волна', price: '4 500', cover: '/img/sherst-front.jpg', backCover: '/img/sherst-back.jpg' },
  { id: 2, artist: '4 Позиции Бруно', title: 'Очень Вкусный Человек', meta: '2025 · 12" · Новая волна', price: '4 500', cover: '/img/chelovek-front.jpg', backCover: '/img/chelovek-back.jpg' },
  { id: 3, artist: '4 Позиции Бруно', title: 'Ненужный Опыт', meta: '2016/2025 · 12" · Переиздание', price: '5 200', cover: '/img/opyt-front.jpg', backCover: '/img/opyt-back.jpg' },
  { id: 4, artist: '4 Позиции Бруно', title: 'Два Вперёд Назад Четыре', meta: '2023 · 12" · Новая волна', price: '4 900', cover: '/img/dva-front.jpg', backCover: '/img/dva-back.jpg' }
]

export function getProductById(id) {
  return products.find(p => String(p.id) === String(id))
}