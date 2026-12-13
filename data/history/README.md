# Policy history

每次人工核实后，由 `scripts/record_policy.py` 更新 `data/policies.json`，并在本目录按月追加 JSONL 快照。

每条历史记录必须带有官方证据 URL、核实日期、状态及可复核说明。未知值必须保持 null，不得用估算值填充。

建议命令：

```bash
python scripts/record_policy.py --id google-ai-studio --status verified --evidence-url https://ai.google.dev/gemini-api/docs/rate-limits --excerpt "粘贴官方文档中与免费层级和限制有关的简短原文" --rpm 15 --tpm 1000000
```

参数只更新明确提供的字段；未提供的字段保留原值。若证据不足，使用 `--status needs_review`，不要标记为 verified。
