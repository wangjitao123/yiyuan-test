from __future__ import annotations

import json
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent / "artifacts"
OUTPUT.mkdir(exist_ok=True)

summary = {
    "model_name": "anemia-risk-scaffold",
    "status": "skeleton-only",
    "features": [
        "hemoglobin",
        "white_cell_count",
        "platelet_count",
        "tcm_syndrome_score",
    ],
    "note": "请在院内脱敏数据集基础上替换为真实训练流程。",
}

artifact = OUTPUT / "training_summary.json"
artifact.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"training summary saved to: {artifact}")
