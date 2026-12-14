# FreeToken Radar - Daily source check

- Checked at (UTC): 2026-12-14T16:14:40.889150+00:00
- Sources: 34
- Content changes: 14
- Access failures: 2
- New baselines: 0

IMPORTANT: Content changes are not proof of quota changes. Human review is required. Candidate excerpts are machine-extracted clues only; never treat them as verified quota values.

## Changed sources - review required

- **DeepSeek** - https://api-docs.deepseek.com/
  - Previous fingerprint: d6210cf0a9c4c2dd...
  - Current fingerprint: 719838d0cf82ae72...
- **月之暗面 Kimi** - https://platform.moonshot.cn/docs
  - Previous fingerprint: 8a9ba4ca7909677a...
  - Current fingerprint: 251d0a83850feb5c...
- **火山方舟** - https://www.volcengine.com/docs/
  - Previous fingerprint: a103559e79c19f2d...
  - Current fingerprint: a88d7e353ec0fba6...
- **MiniMax** - https://platform.minimaxi.com/document/
  - Previous fingerprint: af04c9851328f3e6...
  - Current fingerprint: 0f7f55fcb8426fa4...
- **腾讯混元** - https://cloud.tencent.com/document/product/1729
  - Previous fingerprint: b390a34e12f1428c...
  - Current fingerprint: e458e4027219b7d6...
- **GroqCloud** - https://console.groq.com/docs/rate-limits
  - Previous fingerprint: 31538e28945e17e0...
  - Current fingerprint: 7c634b29e8e63bc4...
  - Candidate policy excerpts (verify against source):
    - Understanding Rate Limits Rate limits are measured in: RPM: Requests per minute RPD: Requests per day TPM: Tokens per minute TPD: Tokens per day ASH: Audio seconds per hour ASD: Audio seconds per day ITPM: Input tokens per minute OTPM: Output tokens per minute Cached tokens do not count towards your rate limits.
    - Rate limits apply at the organization level, not individual users.
    - Example: Let's say your RPM = 50 and your TPM = 200K.
    - Input and Output Token Rate Limits (ITPM / OTPM) In addition to the combined TPM limit, some organizations are also subject to separate per-minute limits on input tokens (ITPM) and output tokens (OTPM).
    - For example, an OTPM limit caps how many completion tokens your organization can generate per minute, regardless of how many input tokens are sent.
- **OpenRouter** - https://openrouter.ai/docs/limits
  - Previous fingerprint: 13c61c490cf5713f...
  - Current fingerprint: 2fbfe2321cdee14d...
  - Candidate policy excerpts (verify against source):
    - API Credit & Rate Limits - Handle 402 and 429 Errors Documentation Index Fetch the complete documentation index at: /docs/llms.txt Use this file to discover all available pages before exploring further.
    - We do however have different rate limits for different models, so you can share the load that way if you do run into issues.
    - (current UTC month) byok_usage: float # Same for external BYOK usage byok_usage_daily: float byok_usage_weekly: float byok_usage_monthly: float is_free_tier: bool # Whether the user has paid for credits before free_model_daily_requests: FreeModelDailyRequests # rate_limit: { ...
    - They come from three places: Account balance , your available credits across the account.
    - If your account has a negative credit balance, you may see 402 errors, including for free models.
- **Cloudflare Workers AI** - https://developers.cloudflare.com/workers-ai/platform/pricing/
  - Previous fingerprint: 20c34c10946019d3...
  - Current fingerprint: 4f7d6311d29bc2db...
  - Candidate policy excerpts (verify against source):
    - Docs Directory API SDKs Changelog Search Ctrl K Log in Dashboard Home / Workers AI / Platform / Pricing Pricing Last updated Dec 14, 2026 | Copy as Markdown | View as Markdown | Agent setup Overview Pay with AI Gateway credits What are Neurons?
    - You can access these models with either the Workers Paid plan or prepaid AI Gateway credits .
    - Pay with AI Gateway credits You can use prepaid AI Gateway credits to pay for Workers AI inference.
    - Requests to frontier models that use prepaid credits receive higher rate limits .
    - Yes No Edit page Report issue On this page Overview Pay with AI Gateway credits What are Neurons?
- **Hugging Face** - https://huggingface.co/docs/inference-providers/
  - Previous fingerprint: 50e7f6c792cbb300...
  - Current fingerprint: 214072f9eb559175...
  - Candidate policy excerpts (verify against source):
    - Routing is powered by OpenRouter , the unified interface for LLMs trusted by millions: each request goes to a provider serving the model, and switches to another one automatically if it’s down or rate limited.
    - PRO, Team and Enterprise include monthly credits to spend on compute and inference.
- **OpenAI** - https://platform.openai.com/docs/pricing
  - Previous fingerprint: 94a0ec22c38c8a48...
  - Current fingerprint: 25ef44f88efa403b...
  - Candidate policy excerpts (verify against source):
    - Check whether you can claim API credits .
- **Together AI** - https://docs.together.ai/docs/rate-limits
  - Previous fingerprint: 006096b0f57cea71...
  - Current fingerprint: a77d338ba367157c...
  - Candidate policy excerpts (verify against source):
    - Rate limits - Together AI docs Documentation Index Fetch the complete documentation index at: /llms.txt Use this file to discover all available pages before exploring further.
    - Navigation SERVERLESS Rate limits Search...
    - Copy page Copy page In most cases, you can use Together AI serverless inference without encountering rate limits.
    - Rate limiting may occasionally occur with high request volumes or large bursts of traffic.
    - Contract and model-specific limits Enterprise and Scale contracts: If you have an active Enterprise or Scale contract, your purchased rate limits stay in place until the contract expires.
- **Fireworks AI** - https://docs.fireworks.ai/
  - Previous fingerprint: 271ec588d09b31d5...
  - Current fingerprint: 45ac2ad9edd67a04...
- **SambaNova Cloud** - https://docs.sambanova.ai/
  - Previous fingerprint: 42e8fe6e7540d2de...
  - Current fingerprint: e6647bc498b03931...
- **Perplexity** - https://docs.perplexity.ai/
  - Previous fingerprint: be1cde07e453ef6c...
  - Current fingerprint: 87ac9ed2dfcd15c3...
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
- (current UTC month) byok_usage: float # Same for external BYOK usage byok_usage_daily: float byok_usage_weekly: float byok_usage_monthly: float is_free_tier: bool # Whether the user has paid for credits before free_model_daily_requests: FreeModelDailyRequests # rate_limit: { ...
- They come from three places: Account balance , your available credits across the account.
- If your account has a negative credit balance, you may see 402 errors, including for free models.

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

- **讯飞星火** - https://www.xfyun.cn/doc/spark/ - HTTP 403 - HTTP 403
- **Lepton AI** - https://www.lepton.ai/docs - HTTP N/A - <urlopen error [Errno -2] Name or service not known>
