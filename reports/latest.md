# FreeToken Radar - Daily source check

- Checked at (UTC): 2026-12-17T07:41:12.768436+00:00
- Sources: 34
- Content changes: 15
- Access failures: 2
- New baselines: 0

IMPORTANT: Content changes are not proof of quota changes. Human review is required. Candidate excerpts are machine-extracted clues only; never treat them as verified quota values.

## Changed sources - review required

- **智谱 BigModel** - https://open.bigmodel.cn/dev/api
  - Previous fingerprint: 7ae990ea96601767...
  - Current fingerprint: 568affbf9b7c5702...
- **月之暗面 Kimi** - https://platform.moonshot.cn/docs
  - Previous fingerprint: a1c3ed41e0299ff3...
  - Current fingerprint: 1b6bd33a3500f7d8...
- **MiniMax** - https://platform.minimaxi.com/document/
  - Previous fingerprint: ecf270707b2f49e5...
  - Current fingerprint: f02490eb850c7193...
- **腾讯混元** - https://cloud.tencent.com/document/product/1729
  - Previous fingerprint: f95e3d0cf23720f1...
  - Current fingerprint: e8c114b83e8d9abc...
- **OpenRouter** - https://openrouter.ai/docs/limits
  - Previous fingerprint: 7dcd3bc9a1d10a21...
  - Current fingerprint: 9764b88e31d0802f...
  - Candidate policy excerpts (verify against source):
    - API Credit & Rate Limits - Handle 402 and 429 Errors Documentation Index Fetch the complete documentation index at: /docs/llms.txt Use this file to discover all available pages before exploring further.
    - We do however have different rate limits for different models, so you can share the load that way if you do run into issues.
    - Does not return total account credit balance.
    - GET /api/v1/credits Account-level Management API key or an org-admin / owner-created personal key Account-wide total_credits purchased and total_usage (remaining balance is total_credits - total_usage ).
    - All monetary values in both responses are in USD ( 1 credit = $1 USD ).
- **Mistral AI** - https://docs.mistral.ai/
  - Previous fingerprint: 4317de338885c147...
  - Current fingerprint: bb6f430292534c22...
- **OpenAI** - https://platform.openai.com/docs/pricing
  - Previous fingerprint: 3a015364c1f59390...
  - Current fingerprint: 1fcf8139c167f6a6...
  - Candidate policy excerpts (verify against source):
    - Check whether you can claim API credits .
- **Anthropic** - https://docs.anthropic.com/en/docs/about-claude/pricing
  - Previous fingerprint: ff2e59669285979b...
  - Current fingerprint: fecfd87377cbc4ef...
  - Candidate policy excerpts (verify against source):
    - Rate limits Rate limits vary by usage tier and affect how many requests you can make: Start tier: Entry-level limits for getting started Build tier: Increased limits for growing applications Scale tier: Highest standard limits for production workloads For detailed rate limit information, see Rate limits .
    - Enterprise pricing For enterprise customers with specific needs: Custom rate limits Volume discounts Dedicated support Custom terms To discuss enterprise pricing options, email sales@anthropic.com or contact sales from the Claude Console .
    - Credit card and invoicing options are available.
    - The Claude API has no free tier or self-serve trial, and new accounts don’t include free credits.
    - To get started, do one of the following: Buy credits on the Billing page ( platform.claude.com/spending/billing ) in the Claude Console.
- **Together AI** - https://docs.together.ai/docs/rate-limits
  - Previous fingerprint: d81505b4862dcc30...
  - Current fingerprint: 81e7a434080bf785...
  - Candidate policy excerpts (verify against source):
    - Rate limits - Together AI docs Documentation Index Fetch the complete documentation index at: /llms.txt Use this file to discover all available pages before exploring further.
    - Navigation SERVERLESS Rate limits Search...
    - Copy page Copy page In most cases, you can use Together AI serverless inference without encountering rate limits.
    - Rate limiting may occasionally occur with high request volumes or large bursts of traffic.
    - Contract and model-specific limits Enterprise and Scale contracts: If you have an active Enterprise or Scale contract, your purchased rate limits stay in place until the contract expires.
- **Fireworks AI** - https://docs.fireworks.ai/
  - Previous fingerprint: 64b0ccb1b2b78ade...
  - Current fingerprint: ebd4d4ac233fdaa9...
- **SambaNova Cloud** - https://docs.sambanova.ai/
  - Previous fingerprint: 15ab0865586b48f4...
  - Current fingerprint: 3c7cbf68b3d59612...
- **DeepInfra** - https://deepinfra.com/docs
  - Previous fingerprint: f343cc932c7a2e5f...
  - Current fingerprint: a8ecad19d8a2c13c...
- **Novita AI** - https://novita.ai/docs
  - Previous fingerprint: 6f0c43e2cb52a4cc...
  - Current fingerprint: bb8de47cad8d520c...
  - Candidate policy excerpts (verify against source):
    - Confirm that your account has enough credit for the product you want to use.
    - Your agent still needs a valid API key and available credit when it makes a request.
    - Billing Check credit, usage, and payment settings.
- **AI21 Labs** - https://docs.ai21.com/
  - Previous fingerprint: c52cc8e01d57bdeb...
  - Current fingerprint: 83bea1305d085171...
- **Perplexity** - https://docs.perplexity.ai/
  - Previous fingerprint: 07bea14e180e2547...
  - Current fingerprint: 3ac057e1bfd130cd...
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

- **讯飞星火** - https://www.xfyun.cn/doc/spark/ - HTTP 403 - HTTP 403
- **Lepton AI** - https://www.lepton.ai/docs - HTTP N/A - <urlopen error [Errno -2] Name or service not known>
