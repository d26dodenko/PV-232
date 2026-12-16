<template>
  <article class="card">
    <a href="#" class="card__cover" @click.prevent="$emit('open-product', product)">
      <img :src="product.cover" :alt="product.title">
    </a>
    <div class="card__body">
      <p class="card__artist">{{ product.artist }}</p>
      <h2 class="card__title">{{ product.title }}</h2>
      <p class="card__meta">{{ product.meta }}</p>
      <div class="card__footer">
        <span class="card__price">{{ product.price }} ₽</span>
        <button @click.prevent="$emit('open-product', product)" class="btn btn--primary btn--small">Купить</button>
      </div>
    </div>
  </article>
</template>

<script>
export default {
  name: 'ProductCard',
  props: ['product'],
  emits: ['open-product']
}
</script>

<style scoped>
.card {
  background: #16161b;
  border-radius: 8px;
  border: 1px solid #26262e;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  transition: border-color .2s;
}
.card:hover { border-color: #a855f7; }
.card__cover { display: block; cursor: pointer; }
.card__cover img {
  width: 100%;
  aspect-ratio: 1 / 1;
  object-fit: cover;
  display: block;
}
.card__body { padding: 16px; display: flex; flex-direction: column; flex: 1; }
.card__artist { font-size: 13px; color: #a855f7; margin-bottom: 4px; }
.card__title { font-size: 16px; margin-bottom: 4px; color: #fff; }
.card__meta { font-size: 13px; color: #6b6b78; margin-bottom: 14px; }
.card__footer { display: flex; justify-content: space-between; align-items: center; margin-top: auto; }
.card__price { font-weight: bold; color: #fff; }
</style>