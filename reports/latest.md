# FreeToken Radar - Daily source check

- Checked at (UTC): 2027-01-01T08:50:07.342032+00:00
- Sources: 34
- Content changes: 16
- Access failures: 3
- New baselines: 0

IMPORTANT: Content changes are not proof of quota changes. Human review is required. Candidate excerpts are machine-extracted clues only; never treat them as verified quota values.

## Changed sources - review required

- **阿里云百炼** - https://help.aliyun.com/zh/model-studio/
  - Previous fingerprint: 9ea2d750add4a1d7...
  - Current fingerprint: 27474ee688783b29...
- **DeepSeek** - https://api-docs.deepseek.com/
  - Previous fingerprint: 28fcacac9846ccf0...
  - Current fingerprint: fe9fabfd569c9c7d...
- **智谱 BigModel** - https://open.bigmodel.cn/dev/api
  - Previous fingerprint: a30671b0b189b04d...
  - Current fingerprint: aa9d0d360abb516c...
- **月之暗面 Kimi** - https://platform.moonshot.cn/docs
  - Previous fingerprint: 04bba57bd68f6b9e...
  - Current fingerprint: b7c5b65b667e6bad...
- **MiniMax** - https://platform.minimaxi.com/document/
  - Previous fingerprint: 34da577d7b1e083d...
  - Current fingerprint: 4795faff3b68d597...
- **腾讯混元** - https://cloud.tencent.com/document/product/1729
  - Previous fingerprint: 858de05a8b07b1fb...
  - Current fingerprint: f03010b7ca34e5a4...
- **OpenRouter** - https://openrouter.ai/docs/limits
  - Previous fingerprint: 0c96fda056a70a85...
  - Current fingerprint: bbecb25032479abe...
  - Candidate policy excerpts (verify against source):
    - API Credit & Rate Limits - Handle 402 and 429 Errors Documentation Index Fetch the complete documentation index at: /docs/llms.txt Use this file to discover all available pages before exploring further.
    - We do however have different rate limits for different models, so you can share the load that way if you do run into issues.
    - Does not return total account credit balance.
    - GET /api/v1/credits Account-level Management API key or an org-admin / owner-created personal key Account-wide total_credits purchased and total_usage (remaining balance is total_credits - total_usage ).
    - All monetary values in both responses are in USD ( 1 credit = $1 USD ).
- **GitHub Models** - https://docs.github.com/en/github-models
  - Previous fingerprint: 05ef36bace052d2b...
  - Current fingerprint: 2ed305786fb1b3e9...
- **OpenAI** - https://platform.openai.com/docs/pricing
  - Previous fingerprint: 2f1c1224f46860d4...
  - Current fingerprint: fa3922ff16180a59...
  - Candidate policy excerpts (verify against source):
    - Check whether you can claim API credits .
- **Together AI** - https://docs.together.ai/docs/rate-limits
  - Previous fingerprint: 8b2a98dfe04af78f...
  - Current fingerprint: 42cb746e227800c8...
  - Candidate policy excerpts (verify against source):
    - Rate limits - Together AI docs Documentation Index Fetch the complete documentation index at: /llms.txt Use this file to discover all available pages before exploring further.
    - Navigation SERVERLESS Rate limits Search...
    - Copy page Copy page In most cases, you can use Together AI serverless inference without encountering rate limits.
    - Rate limiting may occasionally occur with high request volumes or large bursts of traffic.
    - Contract and model-specific limits Enterprise and Scale contracts: If you have an active Enterprise or Scale contract, your purchased rate limits stay in place until the contract expires.
- **Fireworks AI** - https://docs.fireworks.ai/
  - Previous fingerprint: 4f5610fb78574067...
  - Current fingerprint: 25d3b68b86ae9677...
- **SambaNova Cloud** - https://docs.sambanova.ai/
  - Previous fingerprint: 7e3164eef14f4ddd...
  - Current fingerprint: ae735039fda681ba...
- **DeepInfra** - https://deepinfra.com/docs
  - Previous fingerprint: 11ba226778f7a35a...
  - Current fingerprint: b2b51ca1a582ea96...
- **Novita AI** - https://novita.ai/docs
  - Previous fingerprint: 0ed5c7a5c58dba9b...
  - Current fingerprint: 75df5b2233e1ecd8...
  - Candidate policy excerpts (verify against source):
    - Confirm that your account has enough credit for the product you want to use.
    - Your agent still needs a valid API key and available credit when it makes a request.
    - Billing Check credit, usage, and payment settings.
- **AI21 Labs** - https://docs.ai21.com/
  - Previous fingerprint: 83235494f57b013f...
  - Current fingerprint: 15ab66c208addc4d...
- **Perplexity** - https://docs.perplexity.ai/
  - Previous fingerprint: 715565daaf734cf0...
  - Current fingerprint: 52ee8ffe6b476a43...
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

- **火山方舟** - https://www.volcengine.com/docs/ - HTTP N/A - <urlopen error _ssl.c:994: The handshake operation timed out>
- **讯飞星火** - https://www.xfyun.cn/doc/spark/ - HTTP 403 - HTTP 403
- **Lepton AI** - https://www.lepton.ai/docs - HTTP N/A - <urlopen error [Errno -2] Name or service not known>
