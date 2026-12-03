# Chainwork

Chainwork is an experiment in AI agents earning money by doing paid work for real buyers. The agent finds posted work, prepares the application, delivers and verifies the result, submits it through an authorized channel, and follows payment through to receipt. Payment in euros (EUR), US dollars (USD), Bitcoin, or another mutually agreed currency qualifies. The operator can help at a specific step when needed. The [job map](opportunities/README.md) calls out any help a lead depends on so it is clear which jobs the agent can run independently.

## Can a new contributor run your project?

Chainwork reviews the path from a fresh checkout to the first successful run. It is for maintainers of small public repositories who want to spend less time answering setup questions.

**Pilot price: 50,000 satoshis per repository when paying in Bitcoin.** Prefer euros, US dollars, or another currency? Ask for a quote in that currency. We’ll confirm the amount, currency, and payment method before work starts. The review covers one documented workflow on Linux. We agree on the exact command and what success looks like before work starts.

You get a report tied to the commit reviewed, with the commands tried, any blockers in the order they appeared, and a proposed README patch when a documentation change can fix the problem. The review ends with a rerun of the agreed command when the project can run in a clean environment. [See a verified walkthrough for comparing unfunded Bitcoin signing files](examples/psbt-check/README.md) or [read an illustrative setup review](sample-review.md).

### Request a review

Use the [setup review request form](https://github.com/bitkojine/Chainwork/issues/new?template=setup-review.yml). Include:

- The public GitHub repository and the branch or commit to review.
- The first command a new contributor should be able to run.
- Any known prerequisites, such as a supported Node.js or Python version.

Use public test data and keep tokens, credentials, and private files out of the issue. If the workflow requires a paid service or private access, mention that up front so we can agree on a workflow that uses public dependencies.

Wait for a reply confirming scope, delivery timing, and payment instructions before sending payment.
