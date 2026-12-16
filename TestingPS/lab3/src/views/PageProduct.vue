<template>
  <main class="container" v-if="product">
    <nav class="breadcrumbs">
      <RouterLink to="/">Каталог</RouterLink> / <span>{{ product.title }}</span>
    </nav>

    <article class="product">
      <div class="product__gallery">
        <div class="product__main">
          <img class="product__img" :src="currentImg" :alt="product.title">
        </div>
        <div class="product__thumbs">
          <label class="product__thumb" :style="{ borderColor: currentImg === product.cover ? '#a855f7' : '#26262e' }">
            <img :src="product.cover" @click="currentImg = product.cover" alt="Перед">
          </label>
          <label class="product__thumb" :style="{ borderColor: currentImg === product.backCover ? '#a855f7' : '#26262e' }">
            <img :src="product.backCover" @click="currentImg = product.backCover" alt="Зад">
          </label>
        </div>
      </div>

      <div class="product__info">
        <p class="product__artist">{{ product.artist }}</p>
        <h1 class="product__title">{{ product.title }}</h1>
        <p class="product__meta">{{ product.meta }}</p>

        <div class="product__rating">★★★★★ <span>5.0 (12 отзывов)</span></div>
        <p class="product__price">{{ product.price }} ₽</p>
        <p class="product__stock">✓ В наличии</p>

        <div class="product__actions">
          <button class="btn btn--primary btn--block" @click="add(false)">Добавить в корзину</button>
          <button class="btn btn--outline btn--block" @click="add(true)">Купить сейчас</button>
          <p v-if="added" role="status">Пластинка в корзине</p>
        </div>

        <h2>Описание</h2>
        <p>Оригинальное издание на виниле. Плотный звук и качественная обложка.</p>

        <h2>Характеристики</h2>
        <ul class="product__specs">
          <li><span>Исполнитель:</span> {{ product.artist }}</li>
          <li><span>Альбом:</span> {{ product.title }}</li>
          <li><span>Год:</span> 2025</li>
          <li><span>Стиль:</span> Новая волна</li>
          <li><span>Состояние:</span> M/M</li>
        </ul>

        <RouterLink to="/" class="btn btn--outline btn--block">← Назад в каталог</RouterLink>
      </div>
    </article>
  </main>
</template>

<script>
import { getProductById } from '../data/products.js'
import { addToCart } from '../shop.js'

export default {
  name: 'PageProduct',
  props: {
    id: { type: [String, Number], required: true }
  },
  data() {
    return { currentImg: '', added: false }
  },
  methods: {
    add(checkout) {
      addToCart(this.product)
      this.added = true
      if (checkout) this.$router.push('/cart')
    }
  },
  computed: {
    product() {
      return getProductById(this.id)
    }
  },
  watch: {
    product: {
      immediate: true,
      handler(val) {
        this.added = false
        if (val) {
          this.currentImg = val.cover
        } else {
          this.$router.replace({ name: 'not-found' })
        }
      }
    }
  }
}
</script>

<style scoped>
.breadcrumbs { margin: 20px 0; font-size: 14px; color: #6b6b78; }
.breadcrumbs a { color: #a855f7; text-decoration: none; cursor: pointer; }
.breadcrumbs a:hover { color: #c084fc; }

.product {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 30px;
  background: #16161b;
  padding: 30px;
  border-radius: 8px;
  border: 1px solid #26262e;
  margin-bottom: 60px;
}
.product__artist { color: #a855f7; font-size: 14px; margin-bottom: 6px; }
.product__title { font-size: 26px; margin-bottom: 8px; color: #fff; }
.product__meta { color: #6b6b78; font-size: 14px; margin-bottom: 16px; }
.product__rating { color: #facc15; margin-bottom: 16px; }
.product__rating span { color: #6b6b78; font-size: 13px; margin-left: 6px; }
.product__price { font-size: 28px; font-weight: bold; margin-bottom: 4px; color: #fff; }
.product__stock { color: #22c55e; margin-bottom: 20px; }
.product__actions { display: grid; gap: 10px; margin-bottom: 24px; }
.product__specs { list-style: none; background: #121216; padding: 16px 20px; border-radius: 6px; margin-bottom: 20px; }
.product__specs li {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid #26262e;
  font-size: 14px;
  color: #e8e8ec;
}
.product__specs li:last-child { border-bottom: none; }
.product__specs span { color: #6b6b78; }

.product__gallery { display: flex; flex-direction: column; gap: 16px; }
.product__main {
  background: #000;
  border-radius: 6px;
  border: 1px solid #26262e;
  overflow: hidden;
  aspect-ratio: 1 / 1;
  display: flex;
  align-items: center;
  justify-content: center;
}
.product__img { width: 100%; height: 100%; object-fit: contain; display: block; }
.product__thumbs { display: flex; gap: 12px; }
.product__thumb {
  width: 88px; height: 88px;
  border-radius: 6px;
  border: 2px solid #26262e;
  background: #000;
  cursor: pointer;
  overflow: hidden;
  transition: border-color .2s;
  display: block;
}
.product__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.product__thumb:hover { border-color: #6b6b78; }

@media (max-width: 768px) {
  .product { grid-template-columns: 1fr; padding: 20px; }
}
</style>
