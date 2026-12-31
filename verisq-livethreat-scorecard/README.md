# Verisq LiveThreat™ Vendor Scorecard

Look up a vendor's outside-in security grade in Claude, and compare up to ten vendors at once.

## Install

In Claude Code:

```
/plugin install verisq-livethreat-scorecard --marketplace verisq/verisq-livethreat-claude-plugins
```

In Claude, add it from the directory, or add the connector under Customize > Connectors with the address below.

## Try it

- "What's the security grade for example.com?"
- "Compare these three payroll vendors by domain."
- "Which of these vendors should we review first?"

## What's included

- **vendor-grade:** one vendor's grade, rating, scoring date and change since an earlier score, where available
- **vendor-comparison:** a side-by-side view for shortlists and review planning
- **Connector:** `https://mcp.verisq.ai/scorecard/mcp`. Read-only. No account needed.

## What a grade means

Every grade is built from publicly available internet data (OSINT). Nothing is scanned, tested or logged into, and linking addresses and findings to a company is unconfirmed until that company validates it. Each answer carries this disclaimer.

Ratings run from 250 to 900 and map to grades A to F. They reflect internet-facing signals on the scoring date. They work alongside questionnaires and evidence review, and a low grade does not mean a breach happened. This plugin shows the summary only, not findings, and does not start scans.

## Data

The connector receives only the domains you ask about. It keeps recent results in memory to answer repeat lookups faster. To enforce usage limits, it also holds your network address in memory for up to a day and does not log it. The plugin runs no code on your computer and contacts no other service. See the [privacy policy](https://verisq.ai/privacy-policy).

Support, or to question a grade: [verisq.ai/contact](https://verisq.ai/contact)
