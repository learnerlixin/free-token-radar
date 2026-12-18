# FreeToken Radar - Daily source check

- Checked at (UTC): 2026-12-18T07:02:14.922669+00:00
- Sources: 34
- Content changes: 17
- Access failures: 3
- New baselines: 0

IMPORTANT: Content changes are not proof of quota changes. Human review is required. Candidate excerpts are machine-extracted clues only; never treat them as verified quota values.

## Changed sources - review required

- **阿里云百炼** - https://help.aliyun.com/zh/model-studio/
  - Previous fingerprint: 9ea2d750add4a1d7...
  - Current fingerprint: e1b3125aec8cf162...
- **智谱 BigModel** - https://open.bigmodel.cn/dev/api
  - Previous fingerprint: 568affbf9b7c5702...
  - Current fingerprint: f2547038ece38177...
- **月之暗面 Kimi** - https://platform.moonshot.cn/docs
  - Previous fingerprint: 1b6bd33a3500f7d8...
  - Current fingerprint: 392a98d1a47cbda4...
- **MiniMax** - https://platform.minimaxi.com/document/
  - Previous fingerprint: f02490eb850c7193...
  - Current fingerprint: d60a80413cfa8c65...
- **腾讯混元** - https://cloud.tencent.com/document/product/1729
  - Previous fingerprint: e8c114b83e8d9abc...
  - Current fingerprint: 66d3b0d9ac54580e...
- **百度千帆** - https://cloud.baidu.com/doc/WENXINWORKSHOP/
  - Previous fingerprint: b1ea3a6e501b90d6...
  - Current fingerprint: 65e4ba047206661b...
- **OpenRouter** - https://openrouter.ai/docs/limits
  - Previous fingerprint: 9764b88e31d0802f...
  - Current fingerprint: 9614720e4834e89f...
  - Candidate policy excerpts (verify against source):
    - API Credit & Rate Limits - Handle 402 and 429 Errors Documentation Index Fetch the complete documentation index at: /docs/llms.txt Use this file to discover all available pages before exploring further.
    - We do however have different rate limits for different models, so you can share the load that way if you do run into issues.
    - Does not return total account credit balance.
    - GET /api/v1/credits Account-level Management API key or an org-admin / owner-created personal key Account-wide total_credits purchased and total_usage (remaining balance is total_credits - total_usage ).
    - All monetary values in both responses are in USD ( 1 credit = $1 USD ).
- **Mistral AI** - https://docs.mistral.ai/
  - Previous fingerprint: bb6f430292534c22...
  - Current fingerprint: aaf8ef16724d2b48...
- **OpenAI** - https://platform.openai.com/docs/pricing
  - Previous fingerprint: 1fcf8139c167f6a6...
  - Current fingerprint: e72f246a4c6dfb70...
  - Candidate policy excerpts (verify against source):
    - Check whether you can claim API credits .
- **Anthropic** - https://docs.anthropic.com/en/docs/about-claude/pricing
  - Previous fingerprint: fecfd87377cbc4ef...
  - Current fingerprint: 71666a7f1ecdc8ea...
  - Candidate policy excerpts (verify against source):
    - Rate limits Rate limits vary by usage tier and affect how many requests you can make: Start tier: Entry-level limits for getting started Build tier: Increased limits for growing applications Scale tier: Highest standard limits for production workloads For detailed rate limit information, see Rate limits .
    - Enterprise pricing For enterprise customers with specific needs: Custom rate limits Volume discounts Dedicated support Custom terms To discuss enterprise pricing options, email sales@anthropic.com or contact sales from the Claude Console .
    - Credit card and invoicing options are available.
    - The Claude API has no free tier or self-serve trial, and new accounts don’t include free credits.
    - To get started, do one of the following: Buy credits on the Billing page ( platform.claude.com/spending/billing ) in the Claude Console.
- **Together AI** - https://docs.together.ai/docs/rate-limits
  - Previous fingerprint: 81e7a434080bf785...
  - Current fingerprint: ceb15d4647b0872a...
  - Candidate policy excerpts (verify against source):
    - Rate limits - Together AI docs Documentation Index Fetch the complete documentation index at: /llms.txt Use this file to discover all available pages before exploring further.
    - Navigation SERVERLESS Rate limits Search...
    - Copy page Copy page In most cases, you can use Together AI serverless inference without encountering rate limits.
    - Rate limiting may occasionally occur with high request volumes or large bursts of traffic.
    - Contract and model-specific limits Enterprise and Scale contracts: If you have an active Enterprise or Scale contract, your purchased rate limits stay in place until the contract expires.
- **Fireworks AI** - https://docs.fireworks.ai/
  - Previous fingerprint: ebd4d4ac233fdaa9...
  - Current fingerprint: 7a1edeb8418a8134...
- **SambaNova Cloud** - https://docs.sambanova.ai/
  - Previous fingerprint: 3c7cbf68b3d59612...
  - Current fingerprint: 6f37af39431522c6...
- **DeepInfra** - https://deepinfra.com/docs
  - Previous fingerprint: a8ecad19d8a2c13c...
  - Current fingerprint: 0d882013aca670eb...
- **Novita AI** - https://novita.ai/docs
  - Previous fingerprint: bb8de47cad8d520c...
  - Current fingerprint: 3dd2b9c8b885d5fa...
  - Candidate policy excerpts (verify against source):
    - Confirm that your account has enough credit for the product you want to use.
    - Your agent still needs a valid API key and available credit when it makes a request.
    - Billing Check credit, usage, and payment settings.
- **AI21 Labs** - https://docs.ai21.com/
  - Previous fingerprint: 83bea1305d085171...
  - Current fingerprint: 8c854551913f5e03...
- **Perplexity** - https://docs.perplexity.ai/
  - Previous fingerprint: 3ac057e1bfd130cd...
  - Current fingerprint: 79c8042d760627a3...
  - Candidate policy excerpts (verify against source):
    - Compare API pricing and check rate limits and usage tiers .

## Candidate policy excerpts (not verified)

### Google AI Studio
- Rate limits - Gemini API | Google AI Studio

### GroqCloud
- Understanding Rate Limits Rate limits are measured in: RPM: Requests per minute RPD: Requests per day TPM: Tokens per minute TPD: Tokens per day ASH: Audio seconds per hour ASD: Audio seconds per day ITPM: Input tokens per minute OTPM: Output tokens per minute Cached tokens do not count towards your rate limits.
- Rate limits apply at the organization level, not individual users.
- Example: Let's say your RPM = 50 and your TPM = 200K.
- Input and Output Token Rate Limits (ITPM / OTPM) In addition to the combined TPM limit, some organizations are also subject to separate per-minute limits on input tokens (ITPM) and output tokens (OTPM).
- For example, an OTPM limit caps how many completion tokens your organization can generate per minute, regardless of how many input tokens are sent.

### OpenRouter
- API Credit & Rate Limits - Handle 402 and 429 Errors Documentation Index Fetch the complete documentation index at: /docs/llms.txt Use this file to discover all available pages before exploring further.
- We do however have different rate limits for different models, so you can share the load that way if you do run into issues.
- Does not return total account credit balance.
- GET /api/v1/credits Account-level Management API key or an org-admin / owner-created personal key Account-wide total_credits purchased and total_usage (remaining balance is total_credits - total_usage ).
- All monetary values in both responses are in USD ( 1 credit = $1 USD ).

### Cloudflare Workers AI
- Docs Directory API SDKs Changelog Search Ctrl K Log in Dashboard Home / Workers AI / Platform / Pricing Pricing Last updated Dec 14, 2026 | Copy as Markdown | View as Markdown | Agent setup Overview Pay with AI Gateway credits What are Neurons?
- You can access these models with either the Workers Paid plan or prepaid AI Gateway credits .
- Pay with AI Gateway credits You can use prepaid AI Gateway credits to pay for Workers AI inference.
- Requests to frontier models that use prepaid credits receive higher rate limits .
- Yes No Edit page Report issue On this page Overview Pay with AI Gateway credits What are Neurons?

### Hugging Face
- Routing is powered by OpenRouter , the unified interface for LLMs trusted by millions: each request goes to a provider serving the model, and switches to another one automatically if it’s down or rate limited.
- PRO, Team and Enterprise include monthly credits to spend on compute and inference.

### OpenAI
- Check whether you can claim API credits .

### Anthropic
- Rate limits Rate limits vary by usage tier and affect how many requests you can make: Start tier: Entry-level limits for getting started Build tier: Increased limits for growing applications Scale tier: Highest standard limits for production workloads For detailed rate limit information, see Rate limits .
- Enterprise pricing For enterprise customers with specific needs: Custom rate limits Volume discounts Dedicated support Custom terms To discuss enterprise pricing options, email sales@anthropic.com or contact sales from the Claude Console .
- Credit card and invoicing options are available.
- The Claude API has no free tier or self-serve trial, and new accounts don’t include free credits.
- To get started, do one of the following: Buy credits on the Billing page ( platform.claude.com/spending/billing ) in the Claude Console.

### Together AI
- Rate limits - Together AI docs Documentation Index Fetch the complete documentation index at: /llms.txt Use this file to discover all available pages before exploring further.
- Navigation SERVERLESS Rate limits Search...
- Copy page Copy page In most cases, you can use Together AI serverless inference without encountering rate limits.
- Rate limiting may occasionally occur with high request volumes or large bursts of traffic.
- Contract and model-specific limits Enterprise and Scale contracts: If you have an active Enterprise or Scale contract, your purchased rate limits stay in place until the contract expires.

### Novita AI
- Confirm that your account has enough credit for the product you want to use.
- Your agent still needs a valid API key and available credit when it makes a request.
- Billing Check credit, usage, and payment settings.

### Perplexity
- Compare API pricing and check rate limits and usage tiers .

## Unreachable sources

- **火山方舟** - https://www.volcengine.com/docs/ - HTTP N/A - <urlopen error _ssl.c:994: The handshake operation timed out>
- **讯飞星火** - https://www.xfyun.cn/doc/spark/ - HTTP 403 - HTTP 403
- **Lepton AI** - https://www.lepton.ai/docs - HTTP N/A - <urlopen error [Errno -2] Name or service not known>
