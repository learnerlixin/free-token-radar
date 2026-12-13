# FreeToken Radar · 全球 AI 免费额度雷达

一个纯静态、无需后端的国内外 AI API 免费额度目录。使用原生 HTML / CSS / JavaScript，可本地直接打开，也可部署到 GitHub Pages。

## 功能

- 收录国内外 AI 平台，支持搜索、地区筛选、权益类型筛选和排序。
- 区分免费 API、免费模型、试用/赠金、有限免费权益，以及网页端免费但 API 另行计费的情况。
- 每个平台链接到官方控制台或官方文档。
- 响应式布局，适配桌面和手机；无第三方运行时依赖。

## 本地运行

下载或克隆仓库后，直接用浏览器打开 `index.html` 即可。也可以在项目目录运行：

```bash
python -m http.server 8000
```

然后访问 http://localhost:8000 。

## 部署到 GitHub Pages

1. 打开仓库 **Settings → Pages**。
2. 在 **Build and deployment** 中选择 **Deploy from a branch**。
3. Branch 选择 `main`，目录选择 `/(root)`，保存。
4. 等待 GitHub Pages 发布完成，访问页面中显示的站点地址。

## 每日自动巡检

仓库新增 GitHub Actions 工作流：`.github/workflows/daily-policy-check.yml`。默认每天 UTC 01:30 执行，也可以在 Actions 页面手动触发。

- `data/sources.json`：34 个平台对应的官方文档、定价或控制台来源。
- `scripts/check_sources.py`：使用 Python 标准库检查来源可访问性，并为页面可见文本生成 SHA-256 指纹。
- `data/monitor-state.json`：每次运行保存的来源状态与指纹。
- `reports/latest.md`：最近一次巡检报告。
- 首次运行建立基线；后续发现内容变化或访问失败时，自动创建 GitHub Issue，提示人工复核；已有未关闭复核 Issue 时不会重复创建。

**准确性边界：**这是来源变化检测器，不是自动额度识别器。页面变化可能来自公告、导航或样式调整，不等于免费额度变化；HTTP 访问成功也不代表免费权益仍然有效。系统不会自动推断或改写 RPM / TPM / RPD / TPD 数值。必须核对官方原文后，才能人工更新权益描述和额度数据。

## 如何更新平台

当前网站展示数据仍位于 `index.html` 的 `platforms` 数组。每条记录包含：

- `name`：平台名称
- `short`：卡片标识
- `region`：国内 / 海外
- `kind`：free / trial / limited / none
- `type`：权益类型说明
- `desc`：政策摘要
- `tags`：检索标签
- `url`：官方入口

监控来源独立维护在 `data/sources.json`。建议调整权益分类前先核对官方定价、速率限制、有效期、地区和账号资格。

## 免责声明

FreeToken Radar 是非官方信息索引，与所列平台没有隶属或背书关系。商标和产品名称归各自权利人所有。额度和政策以平台官方实时信息为准。
