from __future__ import annotations

import json
from pathlib import Path

index_path = Path(__file__).resolve().parent / "index.json"
if not index_path.exists():
    raise SystemExit("请先运行 build_index.py 生成 index.json")

knowledge = json.loads(index_path.read_text(encoding="utf-8"))
query = "乏力 纳差"
matches = [item for item in knowledge if any(keyword in query for keyword in item["keywords"])]
response = matches[0] if matches else {"syndrome": "待定", "formula": "待专家审核"}

print(
    json.dumps(
        {
            "query": query,
            "retrieved": response,
            "notice": "仅演示 RAG 骨架，生产环境需接入受控知识库、权限和审计。",
        },
        ensure_ascii=False,
        indent=2,
    )
)
