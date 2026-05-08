from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="TCM Diagnosis Service",
    description="中医辨证与经方推荐接口骨架。",
    version="0.1.0",
)


class DiagnosisRequest(BaseModel):
    fatigue: bool = True
    poor_appetite: bool = False
    cold_limbs: bool = False
    dry_mouth: bool = False
    syndrome_score: int = Field(50, ge=0, le=100)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "tcm-diagnosis-service"}


@app.post("/diagnose")
def diagnose(payload: DiagnosisRequest) -> dict:
    if payload.cold_limbs:
        syndrome = "脾肾阳虚"
        formula = "右归丸合补中益气汤"
    elif payload.dry_mouth:
        syndrome = "气阴两虚"
        formula = "生脉散合归脾汤"
    elif payload.poor_appetite:
        syndrome = "脾肾气虚"
        formula = "归脾汤合左归丸"
    else:
        syndrome = "气血两虚"
        formula = "八珍汤"

    return {
        "syndrome": syndrome,
        "confidence": round(0.55 + payload.syndrome_score / 200, 2),
        "formula": formula,
        "modifications": ["乏力明显可加黄芪", "纳差可加焦三仙"],
        "warning": "结果仅供医师参考，不替代临床辨证处方。",
    }
