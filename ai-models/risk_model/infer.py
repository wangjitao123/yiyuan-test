from __future__ import annotations

import json
from pathlib import Path

ARTIFACT = Path(__file__).resolve().parent / "artifacts" / "training_summary.json"

if ARTIFACT.exists():
    metadata = json.loads(ARTIFACT.read_text(encoding="utf-8"))
else:
    metadata = {"model_name": "anemia-risk-scaffold", "status": "no-training-summary"}

sample = {
    "input": {"hemoglobin": 82, "white_cell_count": 13.5, "platelet_count": 95, "tcm_syndrome_score": 68},
    "output": {"score": 0.71, "level": "high"},
    "metadata": metadata,
}
print(json.dumps(sample, ensure_ascii=False, indent=2))
