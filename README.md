# 贫血恶性风险预警与中医辨证辅助系统（初版骨架）

> 面向**本院私有云内部署**场景的初版工程骨架。当前仓库仅提供可扩展的 Scaffold、示例接口、页面原型、知识图谱脚本与 Kubernetes 部署样例，**不包含真实患者数据、模型权重或生产级密钥**。

## 1. 项目简介与功能概览

本项目用于搭建“西医检验指标 + 中医四诊信息 + AI 风险预测 + 中医辨证/经方推荐”的院内辅助平台初步框架，服务于医生内部使用、社区初筛与专科转诊协同。

初版骨架覆盖以下能力：

- **风险预测服务**：提供贫血恶性风险分层接口示例。
- **中医辨证服务**：提供证型识别与经典方推荐接口骨架。
- **API 网关**：统一聚合 Swagger/OpenAPI 文档与健康检查入口。
- **AI 模型骨架**：预留训练、推理、RAG 检索与知识库接口目录。
- **知识图谱**：提供 Neo4j Cypher Schema 与样例查询。
- **前端原型**：提供 Vue3 + TypeScript 首页与模块化导航骨架。
- **私有云部署样例**：提供 K8s YAML，便于在院内私有云进一步落地。

## 2. 技术架构与私有云部署原则

### 2.1 推荐架构

- **前端层**：Vue3 + TypeScript + Vite
- **后端层**：FastAPI 微服务（网关 / 风险预测 / 中医辨证）
- **AI 层**：风险模型训练骨架 + RAG/LLM 推理骨架
- **数据层**：PostgreSQL / Redis / MinIO / Milvus / Neo4j（部署样例预留）
- **部署层**：Kubernetes（适合本院私有云、内网访问、统一运维）

### 2.2 私有化部署原则

1. **院内部署优先**：服务默认以内网域名、院内对象存储、院内数据库为基础。
2. **数据最小化**：仓库仅保留结构与样例，不存储患者隐私与模型权重。
3. **模型分层管理**：基础代码、配置、模型文件、向量索引分离部署。
4. **合规可扩展**：预留日志审计、权限控制、脱敏、等保三级安全建设位置。
5. **医生审核闭环**：AI 输出仅为辅助建议，不能替代临床医生最终决策。

## 3. 目录结构详解

```text
.
├── README.md
├── backend/
│   ├── api-gateway/
│   ├── risk-predict-service/
│   └── tcm-diagnosis-service/
├── ai-models/
│   ├── risk_model/
│   └── llm_tcm_rag/
├── tcm-knowledge-graph/
├── frontend/
├── deploy/
└── docs/
```

### 3.1 backend

后端微服务骨架，提供最小可运行 FastAPI 示例：

- `api-gateway`：统一入口、文档导航、健康检查。
- `risk-predict-service`：贫血恶性风险预测接口示例。
- `tcm-diagnosis-service`：辨证与经方推荐接口示例。

### 3.2 ai-models

AI 训练与推理骨架：

- `risk_model`：多模态风险模型训练/推理脚本占位。
- `llm_tcm_rag`：RAG 检索与大模型问答骨架。

### 3.3 tcm-knowledge-graph

中医证型—治法—经典方—药物知识图谱的 Cypher Schema 与样例查询。

### 3.4 frontend

前端初版原型，包含首页、模块卡片、系统说明与合规提示。

### 3.5 deploy

本院私有云 K8s 部署样例，包含后端服务与 MinIO / Milvus / Neo4j 等基础组件示例。

### 3.6 docs

提供技术白皮书、架构说明与系统结构图示意。

## 4. 快速上手

> 当前仓库为**骨架代码**，方便后续按院内接口、模型、数据治理流程继续扩展。

### 4.1 后端服务

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --app-dir api-gateway --port 8000
uvicorn main:app --reload --app-dir risk-predict-service --port 8001
uvicorn main:app --reload --app-dir tcm-diagnosis-service --port 8002
```

### 4.2 前端原型

```bash
cd frontend
npm install
npm run dev
```

### 4.3 AI 骨架脚本

```bash
python ai-models/risk_model/train.py
python ai-models/risk_model/infer.py
python ai-models/llm_tcm_rag/build_index.py
python ai-models/llm_tcm_rag/chat.py
```

## 5. 关键依赖说明

- `backend/requirements.txt`：仅包含 FastAPI 与 Uvicorn 的示例依赖。
- `frontend/package.json`：仅包含 Vue3、Vue Router、Vite、TypeScript 的基础依赖。
- `ai-models/`：仅存放训练/推理骨架与说明，不提供任何敏感模型权重。
- `deploy/`：仅为 YAML 样例，实际镜像、密钥、存储类、节点标签需按院内环境调整。

## 6. 合规与安全提示

- **不得提交真实患者数据、隐私信息、账号口令、生产证书**。
- **AI 结果仅供医生参考，不构成自动诊疗结论**。
- 建议后续按**等保三级**建设统一身份认证、审计日志、网络隔离、备份恢复、漏洞治理。
- 建议院内私有云部署时配合 API 网关鉴权、数据库脱敏、对象存储访问策略与模型访问权限控制。

## 7. 后续扩展建议

1. 对接 HIS / LIS / EMR 数据采集接口。
2. 增加统一认证（OIDC / OAuth2 / 院内 SSO）。
3. 引入 Milvus / Neo4j / MinIO 的真实配置与运维脚本。
4. 将样例规则替换为训练后的风险模型与院内审核过的知识库。
5. 增加医生工作站、随访端、统计报表页面。
