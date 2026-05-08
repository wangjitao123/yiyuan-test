from __future__ import annotations

import json
from pathlib import Path

knowledge = [
    {"syndrome": "脾肾气虚", "formula": "归脾汤合左归丸", "keywords": ["乏力", "纳差", "面色少华"]},
    {"syndrome": "气血两虚", "formula": "八珍汤", "keywords": ["心悸", "头晕", "气短"]},
]

output = Path(__file__).resolve().parent / "index.json"
output.write_text(json.dumps(knowledge, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"index written to {output}")
