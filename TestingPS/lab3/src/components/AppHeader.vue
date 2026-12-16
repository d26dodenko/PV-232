<template>
  <header class="header">
    <div class="container header__inner">
      <RouterLink to="/" class="logo">Бруно <span>Рекордс</span></RouterLink>
      <nav class="nav">
        <RouterLink to="/" class="nav__link" exact-active-class="nav__link--active">Главная</RouterLink>
        <RouterLink to="/article" class="nav__link" active-class="nav__link--active">Статья</RouterLink>
        <RouterLink to="/cart" class="nav__link">Корзина ({{ count }})</RouterLink>
        <RouterLink v-if="!shop.user" to="/auth" class="nav__link">Вход и регистрация</RouterLink>
        <template v-else>
          <span>{{ shop.user.name }}</span>
          <button type="button" class="nav__link logout" @click="logout">Выйти</button>
        </template>
      </nav>
    </div>
    <p v-if="error" class="container" role="alert">{{ error }}</p>
  </header>
</template>

<script>
import { api, shop } from '../shop.js'

export default {
  name: 'AppHeader',
  data: () => ({ shop, error: '' }),
  computed: {
    count() {
      return this.shop.cart.reduce((sum, item) => sum + item.quantity, 0)
    }
  },
  methods: {
    async logout() {
      this.error = ''
      try {
        await api('/logout', { method: 'POST' })
        this.shop.user = null
        this.shop.cart = []
        await this.$router.push('/')
      } catch (error) {
        this.error = error.message
      }
    }
  }
}
</script>

<style scoped>
.header { background: #121216; border-bottom: 1px solid #26262e; }
.header__inner { display: flex; justify-content: space-between; align-items: center; padding: 16px 0; }
.logo { font-weight: bold; font-size: 20px; color: #a855f7; text-decoration: none; }
.logo span { color: #e8e8ec; }

.nav { display: flex; gap: 16px; flex-wrap: wrap; align-items: center; }
.logout { background: transparent; padding: 0; border: 0; font: inherit; }
@media (max-width: 720px) { .header__inner { align-items: flex-start; flex-direction: column; gap: 12px; } }
.nav__link { color: #9a9aa5; text-decoration: none; cursor: pointer; }
.nav__link:hover { color: #a855f7; }
.nav__link--active { color: #a855f7; font-weight: bold; }
</style>
