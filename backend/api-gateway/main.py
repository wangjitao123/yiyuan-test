from fastapi import FastAPI

app = FastAPI(
    title="Hospital Private Cloud API Gateway",
    description="院内私有云 API 网关骨架，聚合内部微服务文档与健康检查。",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "api-gateway"}


@app.get("/")
def index() -> dict:
    return {
        "project": "anemia-ai-platform-scaffold",
        "deployment": "private-cloud",
        "docs": {
            "gateway": "/docs",
            "risk_predict_service": "http://risk-predict-service:8001/docs",
            "tcm_diagnosis_service": "http://tcm-diagnosis-service:8002/docs",
        },
        "notice": "当前为骨架代码，生产环境需接入鉴权、日志、熔断和配置中心。",
    }
