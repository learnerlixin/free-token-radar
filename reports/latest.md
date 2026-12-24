# FreeToken Radar - Daily source check

- Checked at (UTC): 2026-12-24T07:47:07.057071+00:00
- Sources: 34
- Content changes: 13
- Access failures: 3
- New baselines: 0

IMPORTANT: Content changes are not proof of quota changes. Human review is required. Candidate excerpts are machine-extracted clues only; never treat them as verified quota values.

## Changed sources - review required

- **智谱 BigModel** - https://open.bigmodel.cn/dev/api
  - Previous fingerprint: d5e1a2668c1f8ce2...
  - Current fingerprint: 313302968eb260b9...
- **月之暗面 Kimi** - https://platform.moonshot.cn/docs
  - Previous fingerprint: ea77d7669a1cd03e...
  - Current fingerprint: bdccb4d9cd862bb4...
- **MiniMax** - https://platform.minimaxi.com/document/
  - Previous fingerprint: 3181b7dae7391b81...
  - Current fingerprint: cf7531bdc11131ab...
- **腾讯混元** - https://cloud.tencent.com/document/product/1729
  - Previous fingerprint: 14e6a11e5c63c20f...
  - Current fingerprint: c86cab065efc8006...
- **OpenRouter** - https://openrouter.ai/docs/limits
  - Previous fingerprint: a92f3f56a65a9082...
  - Current fingerprint: 4bd26f47d6927fce...
  - Candidate policy excerpts (verify against source):
    - API Credit & Rate Limits - Handle 402 and 429 Errors Documentation Index Fetch the complete documentation index at: /docs/llms.txt Use this file to discover all available pages before exploring further.
    - We do however have different rate limits for different models, so you can share the load that way if you do run into issues.
    - Does not return total account credit balance.
    - GET /api/v1/credits Account-level Management API key or an org-admin / owner-created personal key Account-wide total_credits purchased and total_usage (remaining balance is total_credits - total_usage ).
    - All monetary values in both responses are in USD ( 1 credit = $1 USD ).
- **Cloudflare Workers AI** - https://developers.cloudflare.com/workers-ai/platform/pricing/
  - Previous fingerprint: 4f7d6311d29bc2db...
  - Current fingerprint: 211486d7e16ca38c...
  - Candidate policy excerpts (verify against source):
    - Docs Directory API SDKs Changelog Search Ctrl K Log in Dashboard Home / Workers AI / Platform / Pricing Pricing Last updated Dec 23, 2026 | Copy as Markdown | View as Markdown | Agent setup Overview Pay with AI Gateway credits What are Neurons?
    - You can access these models with either the Workers Paid plan or prepaid AI Gateway credits .
    - Pay with AI Gateway credits You can use prepaid AI Gateway credits to pay for Workers AI inference.
    - Requests to frontier models that use prepaid credits receive higher rate limits .
    - Yes No Edit page Report issue On this page Overview Pay with AI Gateway credits What are Neurons?
- **Mistral AI** - https://docs.mistral.ai/
  - Previous fingerprint: 0fbcf3e6bee055ec...
  - Current fingerprint: 6d4f1e688336314c...
- **Together AI** - https://docs.together.ai/docs/rate-limits
  - Previous fingerprint: 3cd06602661233fe...
  - Current fingerprint: 0ba67ddfd9723e04...
  - Candidate policy excerpts (verify against source):
    - Rate limits - Together AI docs Documentation Index Fetch the complete documentation index at: /llms.txt Use this file to discover all available pages before exploring further.
    - Navigation SERVERLESS Rate limits Search...
    - Copy page Copy page In most cases, you can use Together AI serverless inference without encountering rate limits.
    - Rate limiting may occasionally occur with high request volumes or large bursts of traffic.
    - Contract and model-specific limits Enterprise and Scale contracts: If you have an active Enterprise or Scale contract, your purchased rate limits stay in place until the contract expires.
- **Fireworks AI** - https://docs.fireworks.ai/
  - Previous fingerprint: a791747844846e0f...
  - Current fingerprint: c849505f1b9f0996...
- **DeepInfra** - https://deepinfra.com/docs
  - Previous fingerprint: c41b0489c9586a7e...
  - Current fingerprint: 464ddcfd52ef885b...
- **Novita AI** - https://novita.ai/docs
  - Previous fingerprint: b747ac22ea0cb08e...
  - Current fingerprint: 22698b6f578a3b53...
  - Candidate policy excerpts (verify against source):
    - Confirm that your account has enough credit for the product you want to use.
    - Your agent still needs a valid API key and available credit when it makes a request.
    - Billing Check credit, usage, and payment settings.
- **AI21 Labs** - https://docs.ai21.com/
  - Previous fingerprint: 7f24ff8f33e575a7...
  - Current fingerprint: 4e84d93a6a9ace6c...
- **Perplexity** - https://docs.perplexity.ai/
  - Previous fingerprint: e43728219b9711f8...
  - Current fingerprint: 3ce05282bdb084cb...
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
- Docs Directory API SDKs Changelog Search Ctrl K Log in Dashboard Home / Workers AI / Platform / Pricing Pricing Last updated Dec 23, 2026 | Copy as Markdown | View as Markdown | Agent setup Overview Pay with AI Gateway credits What are Neurons?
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
- **SambaNova Cloud** - https://docs.sambanova.ai/ - HTTP 403 - HTTP 403
- **Lepton AI** - https://www.lepton.ai/docs - HTTP N/A - <urlopen error [Errno -2] Name or service not known>
