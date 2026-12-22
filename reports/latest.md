# FreeToken Radar - Daily source check

- Checked at (UTC): 2026-12-22T07:51:39.629898+00:00
- Sources: 34
- Content changes: 15
- Access failures: 3
- New baselines: 1

IMPORTANT: Content changes are not proof of quota changes. Human review is required. Candidate excerpts are machine-extracted clues only; never treat them as verified quota values.

## Changed sources - review required

- **智谱 BigModel** - https://open.bigmodel.cn/dev/api
  - Previous fingerprint: b5aff4d485449293...
  - Current fingerprint: 4edb7902da4cc861...
- **月之暗面 Kimi** - https://platform.moonshot.cn/docs
  - Previous fingerprint: df9234a513ea9589...
  - Current fingerprint: c565760dfa651f13...
- **MiniMax** - https://platform.minimaxi.com/document/
  - Previous fingerprint: a693a8f828f1000e...
  - Current fingerprint: 497c00ebc4b44864...
- **腾讯混元** - https://cloud.tencent.com/document/product/1729
  - Previous fingerprint: c6e6b86b4cf42d14...
  - Current fingerprint: 675235b3cafd0746...
- **OpenRouter** - https://openrouter.ai/docs/limits
  - Previous fingerprint: a8c3411ccb42129c...
  - Current fingerprint: 05df10390216f2a8...
  - Candidate policy excerpts (verify against source):
    - API Credit & Rate Limits - Handle 402 and 429 Errors Documentation Index Fetch the complete documentation index at: /docs/llms.txt Use this file to discover all available pages before exploring further.
    - We do however have different rate limits for different models, so you can share the load that way if you do run into issues.
    - Does not return total account credit balance.
    - GET /api/v1/credits Account-level Management API key or an org-admin / owner-created personal key Account-wide total_credits purchased and total_usage (remaining balance is total_credits - total_usage ).
    - All monetary values in both responses are in USD ( 1 credit = $1 USD ).
- **Mistral AI** - https://docs.mistral.ai/
  - Previous fingerprint: aaf8ef16724d2b48...
  - Current fingerprint: 0fbcf3e6bee055ec...
- **OpenAI** - https://platform.openai.com/docs/pricing
  - Previous fingerprint: cbe343eb2ee8f8e8...
  - Current fingerprint: 0c7a8394ffb5943c...
  - Candidate policy excerpts (verify against source):
    - Check whether you can claim API credits .
- **Anthropic** - https://docs.anthropic.com/en/docs/about-claude/pricing
  - Previous fingerprint: cb30cb6ca4303070...
  - Current fingerprint: 1a3fb4b4886ed3a6...
  - Candidate policy excerpts (verify against source):
    - Rate limits Rate limits vary by usage tier and affect how many requests you can make: Start tier: Entry-level limits for getting started Build tier: Increased limits for growing applications Scale tier: Highest standard limits for production workloads For detailed rate limit information, see Rate limits .
    - Enterprise pricing For enterprise customers with specific needs: Custom rate limits Volume discounts Dedicated support Custom terms To discuss enterprise pricing options, email sales@anthropic.com or contact sales from the Claude Console .
    - Credit card and invoicing options are available.
    - The Claude API has no free tier or self-serve trial, and new accounts don’t include free credits.
    - To get started, do one of the following: Buy credits on the Billing page ( platform.claude.com/spending/billing ) in the Claude Console.
- **Together AI** - https://docs.together.ai/docs/rate-limits
  - Previous fingerprint: 2752d05ef74d81fa...
  - Current fingerprint: 08a59a12f2c10c4a...
  - Candidate policy excerpts (verify against source):
    - Rate limits - Together AI docs Documentation Index Fetch the complete documentation index at: /llms.txt Use this file to discover all available pages before exploring further.
    - Navigation SERVERLESS Rate limits Search...
    - Copy page Copy page In most cases, you can use Together AI serverless inference without encountering rate limits.
    - Rate limiting may occasionally occur with high request volumes or large bursts of traffic.
    - Contract and model-specific limits Enterprise and Scale contracts: If you have an active Enterprise or Scale contract, your purchased rate limits stay in place until the contract expires.
- **Fireworks AI** - https://docs.fireworks.ai/
  - Previous fingerprint: 89456f7499adc9f8...
  - Current fingerprint: 44a5a51e45e414ad...
- **SambaNova Cloud** - https://docs.sambanova.ai/
  - Previous fingerprint: 262563813ee4f197...
  - Current fingerprint: 0de49bc2cef644e6...
- **DeepInfra** - https://deepinfra.com/docs
  - Previous fingerprint: fe6a5e2c129c0213...
  - Current fingerprint: b250a28515ebe346...
- **Novita AI** - https://novita.ai/docs
  - Previous fingerprint: 142ebf5cce31e996...
  - Current fingerprint: 9fb389b7a142a6ae...
  - Candidate policy excerpts (verify against source):
    - Confirm that your account has enough credit for the product you want to use.
    - Your agent still needs a valid API key and available credit when it makes a request.
    - Billing Check credit, usage, and payment settings.
- **AI21 Labs** - https://docs.ai21.com/
  - Previous fingerprint: 02578f428a787dc0...
  - Current fingerprint: a328608b94923157...
- **Perplexity** - https://docs.perplexity.ai/
  - Previous fingerprint: 4e265a247fd57a4a...
  - Current fingerprint: 2a71d68fb99685e5...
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

## Initial baseline created

硅基流动
