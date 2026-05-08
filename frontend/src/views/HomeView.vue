<script setup lang="ts">
import ModuleCard from '../components/ModuleCard.vue'

const modules = [
  {
    title: '风险预测服务',
    description: '提供贫血恶性风险分层接口骨架，便于后续接入多模态模型。',
    status: 'Scaffold',
  },
  {
    title: '中医辨证推荐',
    description: '提供证型识别、经典方推荐和医师审核提示的服务入口。',
    status: 'Scaffold',
  },
  {
    title: '知识图谱与 RAG',
    description: '预留 Neo4j Cypher Schema、知识检索和大模型推理扩展位。',
    status: 'Planned',
  },
  {
    title: '私有云部署',
    description: '内含 K8s YAML 示例，适用于院内网络、对象存储与数据库部署。',
    status: 'Ready',
  },
]
</script>

<template>
  <section class="hero">
    <div>
      <p class="eyebrow">本院私有云 · 初版骨架</p>
      <h1>贫血恶性风险预警与中医辨证辅助平台</h1>
      <p class="summary">
        该版本用于院内项目立项、架构评审和后续研发扩展，不包含真实患者数据、模型权重和生产级密钥。
      </p>
    </div>
    <div class="hero__panel">
      <h2>部署原则</h2>
      <ul>
        <li>院内网络闭环访问</li>
        <li>AI 输出仅供医生参考</li>
        <li>预留等保三级与审计能力</li>
      </ul>
    </div>
  </section>

  <section class="grid">
    <ModuleCard
      v-for="module in modules"
      :key="module.title"
      :title="module.title"
      :description="module.description"
      :status="module.status"
    />
  </section>

  <section class="notice">
    <h2>下一步工作</h2>
    <ol>
      <li>对接院内 HIS / LIS / EMR 数据接口与统一认证。</li>
      <li>替换样例规则为经过脱敏数据训练并审核通过的模型。</li>
      <li>完善医生工作站、日志审计、权限控制与运维监控。</li>
    </ol>
  </section>
</template>

<style scoped>
.hero {
  display: grid;
  grid-template-columns: minmax(0, 2fr) minmax(280px, 1fr);
  gap: 1.5rem;
  align-items: stretch;
}

.eyebrow {
  margin: 0;
  font-size: 0.95rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #2563eb;
}

h1 {
  margin: 0.75rem 0 1rem;
  font-size: clamp(2rem, 4vw, 3rem);
  line-height: 1.2;
  color: #eff6ff;
}

.summary {
  max-width: 52rem;
  margin: 0;
  font-size: 1.05rem;
  line-height: 1.8;
  color: #cbd5e1;
}

.hero__panel,
.notice {
  padding: 1.5rem;
  border-radius: 20px;
  background: rgba(15, 23, 42, 0.72);
  border: 1px solid rgba(148, 163, 184, 0.25);
}

.hero__panel h2,
.notice h2 {
  margin-top: 0;
  color: #f8fafc;
}

.hero__panel ul,
.notice ol {
  margin: 0;
  padding-left: 1.2rem;
  line-height: 1.9;
  color: #e2e8f0;
}

.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 1rem;
  margin-top: 2rem;
}

.notice {
  margin-top: 2rem;
}

@media (max-width: 900px) {
  .hero {
    grid-template-columns: 1fr;
  }
}
</style>
