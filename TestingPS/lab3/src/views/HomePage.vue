<template>
  <main class="container">
    <section class="hero">
      <h1 class="hero__title">Новая волна на виниле</h1>
      <p class="hero__subtitle">Оригинальные издания и переиздания. Ограниченные тиражи, аналоговый звук.</p>
    </section>

    <section class="filters" aria-label="Фильтры каталога">
      <input v-model="query" type="search" aria-label="Поиск пластинки" placeholder="Поиск пластинки">
      <button v-for="option in editions" :key="option.value" class="filter"
        :class="{ 'filter--active': edition === option.value }" :aria-pressed="edition === option.value"
        @click="edition = option.value">{{ option.label }}</button>
    </section>

    <p v-if="error" role="alert">{{ error }}</p>
    <p v-else-if="loaded && !products.length" role="status">Пластинки не найдены</p>
    <section class="cards" id="catalog">
      <ProductCard
        v-for="item in products"
        :key="item.id"
        :product="item"
        @open-product="openProduct"
      />
    </section>
  </main>
</template>

<script>
import ProductCard from '../components/ProductCard.vue'
import { api } from '../shop.js'

export default {
  name: 'HomePage',
  components: { ProductCard },
  data() {
    return {
      products: [], loaded: false, error: '', query: '', edition: '', requestNumber: 0,
      editions: [
        { value: '', label: 'Все' }, { value: 'original', label: 'Оригинал' },
        { value: 'reissue', label: 'Переиздание' }
      ]
    }
  },
  watch: {
    query: 'loadCatalog',
    edition: 'loadCatalog'
  },
  mounted() {
    this.loadCatalog()
  },
  methods: {
    async loadCatalog() {
      const requestNumber = ++this.requestNumber
      const params = new URLSearchParams({ q: this.query, edition: this.edition })
      this.error = ''
      try {
        const products = await api(`/catalog?${params}`)
        if (requestNumber === this.requestNumber) {
          this.products = products
          this.loaded = true
        }
      } catch (error) {
        if (requestNumber === this.requestNumber) this.error = error.message
      }
    },
    openProduct(product) {
      this.$router.push({ name: 'product', params: { id: product.id } })
    }
  }
}
</script>

<style scoped>
.hero {
  background: #16161b;
  padding: 40px;
  border-radius: 8px;
  margin: 30px 0;
  text-align: center;
  border: 1px solid #26262e;
}
.hero__title { font-size: 32px; margin-bottom: 12px; color: #fff; }
.hero__subtitle { color: #9a9aa5; margin-bottom: 20px; }

.filters { display: flex; gap: 10px; margin-bottom: 20px; flex-wrap: wrap; }
.filters input { width: min(100%, 290px); }
.filter {
  padding: 6px 16px;
  border-radius: 20px;
  border: 1px solid #26262e;
  background: #121216;
  color: #9a9aa5;
  cursor: pointer;
  font-size: 14px;
  font-family: inherit;
  transition: all .2s;
}
.filter:hover { border-color: #a855f7; color: #a855f7; }
.filter--active { background: #a855f7; color: #fff; border-color: #a855f7; }

.cards {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 20px;
  margin-bottom: 60px;
}

@media (max-width: 768px) {
  .hero { padding: 24px; }
  .hero__title { font-size: 24px; }
}
</style>
