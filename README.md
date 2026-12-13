# FreeToken Radar · 全球 AI 免费额度雷达

纯静态国内外 AI API 免费权益目录，支持本地运行和 GitHub Pages 部署。

## 功能
- 34 家国内外 AI 平台，支持搜索、地区/权益筛选和排序。
- 区分免费 API、免费模型、试用赠金、需核实权益和无常驻免费 API。
- 结构化政策数据库，包含 RPM、TPM、RPD、TPD、赠金、有效期、模型/地区范围、账号条件和证据字段。
- 页面监控仪表盘展示核实状态、来源可访问性和最近巡检时间。
- 每日官方来源巡检、SHA-256 内容指纹、异常报告和 GitHub Issue 复核提醒。
- 人工核实记录工具，按月保存历史快照。
- 无第三方前端运行依赖。

## 本地运行
在项目目录运行：

```bash
python -m http.server 8000
```

访问 http://localhost:8000 。由于监控面板需要读取 JSON 文件，建议使用 HTTP 服务，而不是双击打开 HTML。


如果 Actions 可以运行但无法把监测快照提交回仓库，请在 **Settings → Actions → General → Workflow permissions** 中允许 **Read and write permissions**。若仓库规则禁止 Actions 推送到 `main`，请允许该工作流写入，或从 Actions 下载 90 天有效的监测快照 artifact。

## GitHub Pages
在仓库 Settings → Pages 中选择 Deploy from a branch，分支选 `main`，目录选 `/(root)`。

## 自动巡检
GitHub Actions 工作流 `.github/workflows/daily-policy-check.yml` 默认每天 UTC 01:30 运行，也支持手动触发。它检查 34 个官方来源，记录访问状态和页面内容指纹；变化或异常会生成报告并创建复核 Issue。

**监控边界：**网页变化不等于免费额度变化；HTTP 成功也不等于免费权益有效。当前自动程序不将网页任意数字直接当作 RPM/TPM 等额度。政策数据只有在官方证据核对后，才能标记为 verified。当前 34 条初始数据均为 unverified，不能把目录分类当作实时承诺。

## 记录人工核实
例如：

```bash
python scripts/record_policy.py --id google-ai-studio --status verified --evidence-url https://ai.google.dev/gemini-api/docs/rate-limits --excerpt "粘贴官方文档中有关免费层级与限制的简短原文" --rpm 15 --tpm 1000000
```

仅传入实际核实的字段；未知值保持 null。记录工具会更新 `data/policies.json` 并追加 `data/history/YYYY-MM.jsonl`。参数说明可查看 `data/history/README.md`。

## 数据校验
运行 `python scripts/validate_data.py` 检查平台条数、来源对应关系、重复 ID、额度负值和已核实记录的证据完整性。

## 目录
- `index.html`：静态网站
- `data/sources.json`：官方来源登记
- `data/policies.json`：结构化免费政策/额度数据库
- `data/monitor-state.json`：自动巡检状态（首次运行后生成）
- `data/history/`：按月保存的核实历史
- `scripts/check_sources.py`：每日来源监控
- `scripts/record_policy.py`：人工核实和历史记录
- `scripts/validate_data.py`：数据校验
- `reports/latest.md`：最近巡检报告

## 免责声明
FreeToken Radar 是非官方信息索引，与所列平台无隶属或背书关系。平台政策可能随地区、账号、模型和时间变化；使用前请核对官方实时信息。

