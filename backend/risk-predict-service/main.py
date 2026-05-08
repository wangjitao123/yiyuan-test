from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Risk Predict Service",
    description="贫血恶性风险预测接口骨架。",
    version="0.1.0",
)


class RiskRequest(BaseModel):
    age: int = Field(..., ge=0, le=120)
    hemoglobin: float = Field(..., gt=0)
    white_cell_count: float = Field(..., gt=0)
    platelet_count: float = Field(..., gt=0)
    tcm_syndrome_score: int = Field(0, ge=0, le=100)


class RiskResponse(BaseModel):
    score: float
    level: Literal["low", "medium", "high"]
    recommendation: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "risk-predict-service"}


@app.post("/predict", response_model=RiskResponse)
def predict(payload: RiskRequest) -> RiskResponse:
    raw_score = 0.0
    raw_score += max(0.0, (120 - payload.hemoglobin) / 120)
    raw_score += 0.25 if payload.white_cell_count > 12 else 0.0
    raw_score += 0.20 if payload.platelet_count < 100 else 0.0
    raw_score += payload.tcm_syndrome_score / 200
    raw_score += 0.10 if payload.age >= 60 else 0.0

    score = round(min(raw_score, 0.99), 2)
    if score >= 0.55:
        level = "high"
        recommendation = "建议尽快转诊血液专科，完善骨髓相关检查。"
    elif score >= 0.15:
        level = "medium"
        recommendation = "建议结合病因进一步评估，并在 1-3 月内复查。"
    else:
        level = "low"
        recommendation = "建议营养评估与常规随访。"

    return RiskResponse(score=score, level=level, recommendation=recommendation)
