<template>
  <main class="container auth">
    <div class="auth__card">
      <input type="radio" name="auth-tab" id="tab-login" class="auth__radio" value="login" v-model="activeTab">
      <input type="radio" name="auth-tab" id="tab-register" class="auth__radio" value="register" v-model="activeTab">

      <div class="auth__tabs">
        <label for="tab-login" class="auth__tab">Вход</label>
        <label for="tab-register" class="auth__tab">Регистрация</label>
      </div>

      <form v-if="activeTab === 'login'" class="auth__form" @submit.prevent="submitForm">
        <label class="custom-input-group">
          <span class="custom-input-icon">✉️</span>
          <input v-model="email" type="email" placeholder="Email" aria-label="Email" required>
        </label>
        <label class="custom-input-group">
          <span class="custom-input-icon">🔒</span>
          <input v-model="password" :type="showPassword ? 'text' : 'password'" placeholder="Пароль" aria-label="Пароль" required>
          <span class="custom-input-toggle" @click="showPassword = !showPassword">
            {{ showPassword ? '👁️' : '🙈' }}
          </span>
        </label>
        <button type="submit" class="btn btn--primary btn--block custom-btn" :disabled="busy">Войти</button>
      </form>

      <form v-if="activeTab === 'register'" class="auth__form" @submit.prevent="submitForm">
        <label class="custom-input-group">
          <span class="custom-input-icon">👤</span>
          <input v-model="name" type="text" placeholder="Имя" aria-label="Имя" required>
        </label>
        <label class="custom-input-group">
          <span class="custom-input-icon">✉️</span>
          <input v-model="email" type="email" placeholder="Email" aria-label="Email" required>
        </label>
        <label class="custom-input-group">
          <span class="custom-input-icon">🔒</span>
          <input v-model="password" :type="showPassword ? 'text' : 'password'" placeholder="Пароль (мин. 6 символов)" aria-label="Пароль" minlength="6" required>
          <span class="custom-input-toggle" @click="showPassword = !showPassword">
            {{ showPassword ? '👁️' : '🙈' }}
          </span>
        </label>
        <button type="submit" class="btn btn--primary btn--block custom-btn" :disabled="busy">Зарегистрироваться</button>
      </form>
      <p v-if="error" role="alert">{{ error }}</p>
    </div>
  </main>
</template>

<script>
import { api, shop } from '../shop.js'

export default {
  name: 'PageAuth',
  data() {
    return {
      activeTab: 'login',
      showPassword: false,
      name: '', email: '', password: '', error: '', busy: false
    }
  },
  watch: {
    activeTab() {
      this.showPassword = false
      this.error = ''
    }
  },
  methods: {
    async submitForm() {
      this.busy = true
      this.error = ''
      try {
        shop.user = await api(`/${this.activeTab}`, {
          method: 'POST', body: { name: this.name, email: this.email, password: this.password }
        })
        await this.$router.push(this.$route.query.next === 'cart' ? '/cart' : '/')
      } catch (error) {
        this.error = error.message
      } finally {
        this.busy = false
      }
    }
  }
}
</script>

<style scoped>
.auth { display: flex; justify-content: center; margin: 40px auto; }
.auth__card { background: #16161b; padding: 30px; border-radius: 8px; border: 1px solid #26262e; width: 100%; max-width: 400px; box-shadow: 0 10px 30px rgba(168, 85, 247, 0.1); }
.auth__radio { display: none; }

.auth__tabs { display: flex; gap: 8px; margin-bottom: 20px; border-bottom: 1px solid #26262e; }
.auth__tab { flex: 1; padding: 10px; text-align: center; cursor: pointer; font-size: 15px; font-weight: bold; color: #6b6b78; border-bottom: 2px solid transparent; margin-bottom: -1px; transition: color .2s, border-color .2s; user-select: none; }
.auth__tab:hover { color: #9a9aa5; }

.custom-input-group { position: relative; display: flex; align-items: center; margin-bottom: 16px; }
.custom-input-icon { position: absolute; left: 12px; font-size: 16px; color: #6b6b78; pointer-events: none; }
.custom-input-toggle { position: absolute; right: 12px; cursor: pointer; font-size: 16px; opacity: 0.7; transition: opacity 0.2s; }
.custom-input-toggle:hover { opacity: 1; }

.custom-input-group input {
  width: 100%;
  padding: 12px 12px 12px 40px !important;
  background: #0a0a0c !important;
  border: 1px solid #26262e !important;
  border-radius: 8px !important;
  color: #e8e8ec !important;
  font-size: 15px !important;
  transition: all 0.3s ease !important;
}
.custom-input-group input:focus {
  border-color: #a855f7 !important;
  box-shadow: 0 0 0 3px rgba(168, 85, 247, 0.2) !important;
  outline: none !important;
}
.custom-btn { margin-top: 10px; padding: 12px !important; font-weight: bold; letter-spacing: 0.5px; transition: transform 0.1s; }
.custom-btn:active { transform: scale(0.98); }
</style>
