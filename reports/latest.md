# FreeToken Radar - Daily source check

- Checked at (UTC): 2026-12-30T08:25:52.427102+00:00
- Sources: 34
- Content changes: 14
- Access failures: 2
- New baselines: 0

IMPORTANT: Content changes are not proof of quota changes. Human review is required. Candidate excerpts are machine-extracted clues only; never treat them as verified quota values.

## Changed sources - review required

- **智谱 BigModel** - https://open.bigmodel.cn/dev/api
  - Previous fingerprint: 55832f3864cd3240...
  - Current fingerprint: a30671b0b189b04d...
- **月之暗面 Kimi** - https://platform.moonshot.cn/docs
  - Previous fingerprint: 4e02ad5fa7101180...
  - Current fingerprint: c0fb37c28ada151b...
- **MiniMax** - https://platform.minimaxi.com/document/
  - Previous fingerprint: d1d140e92457d001...
  - Current fingerprint: 34da577d7b1e083d...
- **腾讯混元** - https://cloud.tencent.com/document/product/1729
  - Previous fingerprint: c5b040d48cb6f547...
  - Current fingerprint: ad2786d9c0cdeb80...
- **硅基流动** - https://docs.siliconflow.cn/
  - Previous fingerprint: 7ca0139dc1985204...
  - Current fingerprint: 1f4870b3b3cde739...
- **OpenRouter** - https://openrouter.ai/docs/limits
  - Previous fingerprint: df1f00a94d3008db...
  - Current fingerprint: 465d8b289ed603d2...
  - Candidate policy excerpts (verify against source):
    - API Credit & Rate Limits - Handle 402 and 429 Errors Documentation Index Fetch the complete documentation index at: /docs/llms.txt Use this file to discover all available pages before exploring further.
    - We do however have different rate limits for different models, so you can share the load that way if you do run into issues.
    - Does not return total account credit balance.
    - GET /api/v1/credits Account-level Management API key or an org-admin / owner-created personal key Account-wide total_credits purchased and total_usage (remaining balance is total_credits - total_usage ).
    - All monetary values in both responses are in USD ( 1 credit = $1 USD ).
- **OpenAI** - https://platform.openai.com/docs/pricing
  - Previous fingerprint: cf06e90d15c78e9d...
  - Current fingerprint: 2f1c1224f46860d4...
  - Candidate policy excerpts (verify against source):
    - Check whether you can claim API credits .
- **Together AI** - https://docs.together.ai/docs/rate-limits
  - Previous fingerprint: ea4220cf3aa7ecc1...
  - Current fingerprint: f23db88e4dc68739...
  - Candidate policy excerpts (verify against source):
    - Rate limits - Together AI docs Documentation Index Fetch the complete documentation index at: /llms.txt Use this file to discover all available pages before exploring further.
    - Navigation SERVERLESS Rate limits Search...
    - Copy page Copy page In most cases, you can use Together AI serverless inference without encountering rate limits.
    - Rate limiting may occasionally occur with high request volumes or large bursts of traffic.
    - Contract and model-specific limits Enterprise and Scale contracts: If you have an active Enterprise or Scale contract, your purchased rate limits stay in place until the contract expires.
- **Fireworks AI** - https://docs.fireworks.ai/
  - Previous fingerprint: 2951eec5eb9f90a1...
  - Current fingerprint: 98adcd397b033785...
- **SambaNova Cloud** - https://docs.sambanova.ai/
  - Previous fingerprint: 6fe02a19caf5dd10...
  - Current fingerprint: 7e3164eef14f4ddd...
- **DeepInfra** - https://deepinfra.com/docs
  - Previous fingerprint: 719248e9e7b1f554...
  - Current fingerprint: cc39ec30eb85b519...
- **Novita AI** - https://novita.ai/docs
  - Previous fingerprint: 51ac62e2110af45a...
  - Current fingerprint: 0ed5c7a5c58dba9b...
  - Candidate policy excerpts (verify against source):
    - Confirm that your account has enough credit for the product you want to use.
    - Your agent still needs a valid API key and available credit when it makes a request.
    - Billing Check credit, usage, and payment settings.
- **AI21 Labs** - https://docs.ai21.com/
  - Previous fingerprint: 8a9343f448183c6e...
  - Current fingerprint: 83235494f57b013f...
- **Perplexity** - https://docs.perplexity.ai/
  - Previous fingerprint: 74f3bff5f113e5d2...
  - Current fingerprint: cf4db7dda8485a89...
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
- **Lepton AI** - https://www.lepton.ai/docs - HTTP N/A - <urlopen error [Errno -2] Name or service not known>
