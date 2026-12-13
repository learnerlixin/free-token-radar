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

## 数据准确性与维护说明

免费权益不是统一概念：免费 API、免费模型、试用 credits、云平台赠金、网页端免费聊天和开源模型权重不能混为一谈。RPM、TPM、RPD、TPD、Neurons 等计量单位也不能互相换算。

本项目目前是**官方入口索引与政策类型目录**，不是实时额度 API。平台免费政策会随地区、账号等级、模型、活动和风控变化；页面不对未核实的 RPM/TPM/RPD/TPD 数字作猜测。使用前请打开官方文档和账号控制台核实当期配额、有效期、账单规则及是否需要绑定支付方式。

## 如何更新平台

当前平台数据位于 `index.html` 中的 `platforms` 数组。每条记录包含：

- `name`：平台名称
- `short`：卡片标识
- `region`：国内 / 海外
- `kind`：free / trial / limited / none
- `type`：权益类型说明
- `desc`：政策摘要
- `tags`：检索标签
- `url`：官方入口

建议修改权益分类前先核对官方定价、速率限制及免费层级文档，并在描述中注明适用范围。

## 免责声明

FreeToken Radar 是非官方信息索引，与所列平台没有隶属或背书关系。商标和产品名称归各自权利人所有。额度和政策以平台官方实时信息为准。
