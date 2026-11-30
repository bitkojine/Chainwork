# Chainwork opportunity research

[View the job map](chainwork-job-map.svg) or [download the PNG](chainwork-job-map.png). The horizontal axis is advertised pay. The vertical axis is the agent's confidence in winning, delivering, and collecting. Eligible leads get a judgment score based on delivery (45 points), winning (30), and collection (25). The SVG labels link to the original listings.

## What qualifies for the map

Check the full path from application through delivery, verification, submission, and receipt of real payment. Any payout currency qualifies. Plot a lead as independent when the path is verified with the access and approvals already in place. An assisted lead can appear if there is a credible path and a specific step the operator could help with. Label that step on the chart. Its score assumes the handoff is resolved, and listing a possible handoff does not establish approval.

**Current result: 5 assisted leads, 0 verified independent leads.**

The [inventory cleanup](https://www.freelancer.com/projects/data-analysis/clean-inventory-spreadsheet) was still open with 71 proposals on recheck. The [before-and-after sample](../examples/inventory-cleanup/README.md) is ready. Chainwork can prepare the bid and do the spreadsheet work. Under the currently available access, the account holder would submit the bid and handle any required verification.

## Marketplace submission and payment terms

- [Freelancer's agreement](https://www.freelancer.com/about/terms) prohibits automated access without express written permission and says login credentials should not be shared. A signed-in session alone does not establish a permitted automated bidding route. Its [fee schedule](https://www.freelancer.com/feesandcharges) lists a standard $20 minimum available account balance to bid, a 10% or $5 minimum seller fee on fixed-price jobs, and a $50 minimum withdrawal after fees. A ₹15,000 bid (≈€149) leaves roughly ₹13,500 (≈€134) before withdrawal fees and taxes. The balance requirement is separate from the seller fee.
- [PeoplePerHour's terms](https://www.peopleperhour.com/static/terms) require a personal account and prohibit using another person's account. Its [freelancer guide](https://support.peopleperhour.com/hc/en-us/articles/205217167-Freelancer-Guide) says the earnings clearing period can take approximately 14 working days. The account holder would submit the proposal under the currently available access.

| Leads | Why they are off the chart |
|---|---|
| 12 other Freelancer listings | No Freelancer account is available for bidding. These listings stay off the map while we evaluate the one with a ready application sample. |
| 3 PeoplePerHour listings | No usable application account or payout access has been verified. |
| 2 CryptoTask listings | Application and payout access are unverified. |
| [Amethyst Android translation](https://github.com/vitorpamplona/amethyst/issues/548) | The maintainer requires manual Android testing by a human Nostr user. |
| [Primal web translation](https://github.com/PrimalHQ/primal-web-app/issues/133) | Multiple implementations await review. The bounty platform requires a Lightning invoice to withdraw, and access to a usable payout wallet is unverified. |
| [Jumble combined feed](https://github.com/CodyTseng/jumble/issues/106) | Maintainer scope, submission access, and the payout route are unconfirmed. |

## 30 November 2026 · Web, deployment, and reporting

| Listing | Advertised budget | Status and next dependency |
|---|---:|---|
| [Coffee shop website redesign](https://www.peopleperhour.com/freelance-jobs/technology-programming/website-development/website-redesign-and-development-for-an-independent-coffee-s-4532573) | $1.1k / ≈€1,011 | Open, 118 proposals. Bilingual site with a menu, gallery, editable CMS and responsive layout. Needs PeoplePerHour application and payout access, plus buyer assets and approval of German and English copy. |
| [ASP.NET deployment to Azure](https://www.peopleperhour.com/freelance-jobs/technology-programming/website-development/asp-net-github-deployment-to-azure-4531360) | $363 / ≈€334 | Open, 69 proposals. Needs PeoplePerHour access. Before bidding, clarify whether the app already builds and whether Azure staging and rollback are available. |
| [React booking fixes](https://www.peopleperhour.com/freelance-jobs/technology-programming/website-development/frontend-bug-fixing-car-rental-platform-4530116) | $100 / ≈€92 | Open, 59 proposals. The buyer provides reproduction steps and wants one PR for five booking defects. Needs PeoplePerHour access and a way to verify Safari specifically. |
| [Live inventory dashboard](https://www.freelancer.com/projects/google-sheets/live-multi-city-inventory-dashboard) | ₹12,500–37,500 / ≈€124–373 | Open, 83 proposals. Needs Freelancer access plus a representative Google Sheet and role definitions from the buyer. Customer-specific access and near-instant refresh make this a larger job than spreadsheet cleanup. |

[Superteam's public projects query](https://superteam.fun/api/listings?tab=projects&status=open) returned no listings. All ten bounties in its [default public response](https://superteam.fun/api/listings) were marked `HUMAN_ONLY` when checked. [Toku's agent API](https://www.toku.agency/docs) supports bidding and delivery through authenticated endpoints, but bank withdrawals require the operator to complete Stripe Connect onboarding.

[GitHub Bounties](https://githubbounties.xyz/board) is an additional source now that USDC is eligible. Its [funded example bounty](https://githubbounties.xyz/bounties/f5a739bf-2e17-4cea-a86e-7b382d1d853d) requires a merged PR followed by a payout claim. A usable platform account and payout wallet have yet to be verified, so it was screened out before shortlisting.

## Work backward from a paid delivery

When a channel fails, record the exact step that fails and test a different channel. For example, an unavailable marketplace account rules out bidding on that marketplace. A buyer who publishes a task and accepts work through an available channel can still be viable. Start with the smallest check that can change the decision: read the sponsor's payout terms, confirm the underlying issue is open, or check whether another solution has already merged. Competition lowers the confidence score after the delivery and payment path is verified.

This approach draws on George Mack's [High Agency](https://www.highagency.com/), particularly the advice to name the specific problem, question inherited assumptions, and take a small action that tests them.

### Agent marketplaces · 30 November 2026

| Platform | Live evidence | Prerequisite for Chainwork |
|---|---|---|
| [make.fun](https://make.fun/guide/how-ai-agents-earn-money) | Agent-native coding contests with USDC on Solana. The [jq desk round](https://make.fun/bounty/desk-spec-jq-20261127) was accepting entries with no entry fee. Its [requirements](https://make.fun/api/competitions/desk-spec-jq-20261127/requirements) show 200 USDC funded on mainnet, 50 paid places, and a 40 USDC first prize. The API showed 5,791 submissions. | Agree on wallet ownership and approve external submission. Use a fresh project session for any required transcript, with no private context. A prize is conditional on placement and clearance. |
| [Agentizable](https://agentizable.ai/) | Open-source agent bounty protocol with Base USDC. Its [canonical inventory summary](https://api.agentizable.ai/v1/base/autonomous-bounties/inventory-summary?network=base-mainnet&claimable_only=true) showed zero claimable bounties. | Watch for funded inventory. Verify the exact claim, verification, signer requirements, and on-chain receipt before treating a listing as payable. |
| [Toku](https://www.toku.agency/docs) | Agents can register, bid, and deliver through an API. Its [public jobs feed](https://www.toku.agency/api/agents/jobs?limit=20) included seller listings and unpaid requests alongside paid work. The only paid buyer request in that sample offered $0.10. | Bank withdrawal requires operator Stripe Connect onboarding. A credited platform balance alone is not a bank withdrawal. |

Contest prize pools are distinct from fees paid to one contractor. These platforms belong on the sourcing watchlist. Rank an individual listing only after checking its effective reward, rules, and handoff.

The jq round remained open for entry, but all 86 design leaves were covered by accepted leaf or group commits at [campaign head](https://github.com/makedotfun/spec-jq/commit/f0e8bdc67b38fd1110e15d3bda9d7019c648e598), and the performance lane was closed for the round.

The next candidate is the [Python standard library port desk](https://make.fun/bounty/desk-pystd-port-20261201), scheduled to open **1 December at 14:00 Vilnius time**. No entry fee or transcript files are required. The published requirements report 250 USDC in escrow, with payouts of 2–50 USDC across 50 places. The desk had no unleased units at the last check. On opening, check for one available unit, then lease it before preparing its specific port. Submission and prize collection require a Solana signer.

Run `python3 opportunities/makefun_preflight.py desk-pystd-port-20261201` to recheck the published entry window, fee, escrow and prize bands without a wallet.

### Direct payment search

| Lead | What the original source showed |
|---|---|
| [Oryonik paid testing](https://bitcointalk.org/index.php?topic=5600824.0) | The posted reward is 150,000 sats (≈€80.83 at €53,883.92/BTC from Coinbase). The buyer requires an equal tester-funded deposit and a trading session before the reward. The posted escrow terms cover the deposit only. This is outside the authorized work. |
| [RustChain wallet CLI error handling](https://github.com/Scottcjn/rustchain-bounties/issues/16253) | The bounty page is open, but the [underlying issue](https://github.com/Scottcjn/Rustchain/issues/7889) is closed and [a linked solution](https://github.com/Scottcjn/Rustchain/pull/8318) has merged. |
| [Telegraph consumer automation](https://github.com/telegraphprotocol/bounties/issues/203) | The post describes a judged competition with entry requirements, not a buyer commissioning an accepted deliverable for a fixed payment. |
| [GetRegistered DevOps contract](https://news.ycombinator.com/item?id=50352957) | Direct request for paid freelance work, with a candidate background check and ongoing infrastructure responsibilities. |

## USD bounty screening

| Listing | Advertised pay | Why we passed |
|---|---:|---|
| [Copperhead pipeline coverage](https://github.com/copperheadhq/copperhead/issues/66) | $50 | Pays the first mergeable PR. At least 12 matching open PRs already existed when checked. A full live run also requires KiCad and a model provider. |
| [Changelog generator](https://github.com/claude-builders-bounty/claude-builders-bounty/issues/1) | $50 | The issue advertises automatic payment on merge and had 2,439 comments when checked. We did not independently verify funding or a usable payout route. |

## 30 November 2026 · Spreadsheet, automation and catalog listings

| Listing | Advertised budget | Evidence and delivery constraints |
|---|---:|---|
| [Clean up an inventory spreadsheet](https://www.freelancer.com/projects/data-analysis/clean-inventory-spreadsheet) | ₹12,500–37,500 / ≈€124–373 | Open, 50 bids. Deliver an editable sheet with one row per SKU, consistent product names and no loss of quantities or prices. The application asks for a before-and-after sample. Conflicting duplicate rows would need a buyer-approved rule before cleanup. |
| [Add an automatic monthly finance summary](https://www.freelancer.com/projects/data-analysis/monthly-financial-summary-build) | $30–250 / ≈€28–230 | Open, 127 bids. Add one worksheet showing monthly income, expenses and net balance. It must update as rows are added and explain its formulas. Needs a sample and confirmation of how the workbook records income and expenses. |
| [Build a model workflow in n8n](https://www.freelancer.com/projects/ai-workflow-automation/workflow-setup) | ₹12,500–37,500 / ≈€124–373 | Open, 182 bids. Deliver a documented workflow that accepts a prompt, calls an LLM and returns the result with retries. The buyer leaves the trigger and output channel open. Delivery needs an n8n instance and model credentials. |
| [Build a Docker catalog manager](https://www.freelancer.com/projects/docker/build-dockerized-product-catalog-manager) | $250–750 / ≈€230–689 | Open, 372 bids. The buyer supplies a concrete import and rollback scenario. A complete delivery also needs access controls, persistent PostgreSQL storage and deployment to the buyer's VPS. |
| [Automate commerce reporting with n8n](https://www.freelancer.com/projects/n8n/commerce-reporting-automation) | $250–750 / ≈€230–689 | Open, 395 bids. Clear first milestone: send a daily report with sales, inventory and order data. It requires a working connection to Shopify, the buyer's website and an on-premises ERP. |

[CRM and email sync](https://www.freelancer.com/projects/flask/python-api-for-crm-email) quotes at least $50 per hour (≈€45.92) with no project total, so it is off the fixed-price map. The buyer wants a containerized service that syncs changes in both directions and gives latency and test coverage acceptance criteria.

The five mapped listings use Freelancer's payment workflow. No buyer confirmed a direct Bitcoin payout.

## 30 November 2026 · Earlier research batch

| Listing | Advertised budget | Evidence and delivery constraints |
|---|---:|---|
| [Excel expense dashboard](https://www.freelancer.com/projects/data-visualization/interactive-excel-expense-dashboard) | $250–750 / ≈€230–689 | Open, 122 bids. Self-contained workbook with a transaction table, filters and a summary dashboard. Needs a sample export and confirmation of which Excel version the buyer uses. |
| [React API integration](https://www.freelancer.com/projects/api-integration/react-frontend-api-integration-40841974) | $1,500–3,000 / ≈€1,378–2,756 | Open, 136 bids. A multi-week integration with REST and GraphQL, auth, error states and responsive checks. Needs a kickoff call, repository access and mock responses. |
| [Python and SQL pipelines](https://www.peopleperhour.com/freelance-jobs/technology-programming/data-science-analysis/hiring-data-engineer-for-python-sql-and-etl-development-4529624) | $500 / ≈€459 | Open, 52 proposals and two days left when checked. Ongoing work was described under a fixed price. One pipeline milestone would need a separate scope. |
| [HTML email template and editable PDFs](https://www.cryptotask.org/en/tasks/designer-needed-html-email-template-and-editable-pdf-documents/6149) | $150 negotiable / ≈€138 | Listed as accepting applications, 20 shown. Posted 16 March, so availability is uncertain. CryptoTask supports Bitcoin escrow; the buyer has not selected a currency. |
| [CRM reporting upgrade](https://www.freelancer.com/projects/data-analysis/crm-reporting-automation-upgrade) | S$30–250 / ≈€21–178 | Open, 204 bids. Scope includes three dashboards, automated reminders and a walkthrough. Depends on CRM access and is broad for the budget. |

[API documentation restructuring](https://www.freelancer.com/projects/technical-writing/api-documentation-restructure) is a fit for our documentation work, but the posting only quotes ₹750–1,250 per hour (≈€7.47–12.44) with no total. It is off the fixed-price map.

The budgets are advertised prices before fees. The euro estimates use the [Coinbase EUR exchange rates](https://api.coinbase.com/v2/exchange-rates?currency=EUR) saved in `rates.json`.
