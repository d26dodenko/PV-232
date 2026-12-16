<template>
  <main class="container notfound">
    <h1>404</h1>
    <p>Такой страницы не существует.</p>
    <RouterLink to="/" class="btn btn--primary">На главную</RouterLink>
  </main>
</template>

<script>
export default { name: 'NotFound' }
</script>

<style scoped>
.notfound { text-align: center; padding: 80px 20px; }
.notfound h1 { font-size: 64px; color: #a855f7; margin-bottom: 8px; }
.notfound p { margin-bottom: 24px; color: #9a9aa5; }
</style>