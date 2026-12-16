<template>
  <AppHeader />

  <RouterView />

  <AppFooter />
</template>

<script>
import AppHeader from './components/AppHeader.vue'
import AppFooter from './components/AppFooter.vue'
import { api, shop } from './shop.js'

export default {
  name: 'App',
  components: { AppHeader, AppFooter },
  async mounted() {
    try {
      shop.user = (await api('/session')).user
    } catch (error) {
      console.error(error)
    }
  }
}
</script>
