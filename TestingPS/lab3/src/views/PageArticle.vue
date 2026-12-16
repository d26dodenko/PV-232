<template>
  <main class="container article">
    <article>
      <h1>О нас</h1>
      <p><b>VinylStore</b> — магазин виниловых пластинок. Мы собираем оригинальные издания и переиздания новой волны, ограниченные тиражи и цветной винил.</p>
      <h2>Почему мы</h2>
      <p>Только проверенные лейблы, честное состояние пластинок, быстрая доставка и аналоговый звук без компромиссов.</p>
      <h2>Что у нас есть</h2>
      <p><b>Оригинал</b> — первые издания. <b>Переиздание</b> — свежие тиражи. <b>Цветной винил</b> — для коллекции.</p>
      <h2>Наш подход</h2>
      <p>«Ставим пластинку. Слушаем. Дышим.» — и только потом рекомендуем.</p>
    </article>
    <aside>
      <h3>Содержание</h3>
      <ul>
        <li><a href="#">О нас</a></li>
        <li><a href="#">Почему мы</a></li>
        <li><a href="#">Что у нас есть</a></li>
        <li><a href="#">Наш подход</a></li>
      </ul>
    </aside>
  </main>
</template>

<script>
export default { name: 'PageArticle' }
</script>

<style scoped>
.article { display: flex; gap: 30px; align-items: flex-start; margin-bottom: 60px; margin-top: 30px; }
.article article { flex: 2; }
.article aside { flex: 1; background: #16161b; padding: 20px; border-radius: 8px; border: 1px solid #26262e; }
.article aside ul { padding-left: 20px; color: #c7c7d1; }
.article aside a { color: #a855f7; text-decoration: none; }
.article aside a:hover { color: #c084fc; }

@media (max-width: 768px) {
  .article { flex-direction: column; }
}
</style>