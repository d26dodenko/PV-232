import { createRouter, createWebHistory } from 'vue-router'

import HomePage from '../views/HomePage.vue'
import PageArticle from '../views/PageArticle.vue'
import PageAuth from '../views/PageAuth.vue'
import PageProduct from '../views/PageProduct.vue'
import NotFound from '../views/NotFound.vue'
import PageCart from '../views/PageCart.vue'
import PageOrder from '../views/PageOrder.vue'

const routes = [
  { path: '/', name: 'home', component: HomePage },
  { path: '/article', name: 'article', component: PageArticle },
  { path: '/auth', name: 'auth', component: PageAuth },
  { path: '/cart', name: 'cart', component: PageCart },
  { path: '/orders/:id', name: 'order', component: PageOrder, props: true },
  {
    path: '/product/:id',
    name: 'product',
    component: PageProduct,
    props: true
  },
  { path: '/:pathMatch(.*)*', name: 'not-found', component: NotFound }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
  scrollBehavior() {
    return { top: 0 }
  }
})

export default router
