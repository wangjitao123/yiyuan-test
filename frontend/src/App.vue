<template>
  <div class="app-shell">
    <header class="topbar">
      <div>
        <strong>院内 AI 辅助平台</strong>
        <span>Private Cloud Scaffold</span>
      </div>
      <nav>
        <a href="/" aria-current="page">首页</a>
        <a href="https://example.internal" target="_blank" rel="noreferrer">院内文档入口（占位）</a>
      </nav>
    </header>

    <main>
      <RouterView />
    </main>
  </div>
</template>

<style scoped>
:global(body) {
  margin: 0;
  font-family: Inter, "PingFang SC", "Microsoft YaHei", sans-serif;
  background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
}

:global(*) {
  box-sizing: border-box;
}

.app-shell {
  min-height: 100vh;
  color: #f8fafc;
}

.topbar {
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  align-items: center;
  padding: 1.25rem 2rem;
  border-bottom: 1px solid rgba(148, 163, 184, 0.2);
  background: rgba(2, 6, 23, 0.45);
  backdrop-filter: blur(12px);
}

.topbar div {
  display: flex;
  flex-direction: column;
  gap: 0.3rem;
}

.topbar span {
  color: #93c5fd;
  font-size: 0.9rem;
}

nav {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

nav a {
  color: #e2e8f0;
  text-decoration: none;
}

main {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem;
}

@media (max-width: 720px) {
  .topbar {
    padding: 1rem 1.25rem;
    flex-direction: column;
    align-items: flex-start;
  }

  main {
    padding: 1.25rem;
  }
}
</style>
