# Verisq LiveThreat™ Intelligence

Ask Claude about recent breaches, vulnerabilities and security advisories, and check them against the vendors and products you use.

## Install

In Claude Code:

```
/plugin install verisq-livethreat-intelligence --marketplace verisq/verisq-livethreat-claude-plugins
```

In Claude, add it from the directory, or add the connector under Customize > Connectors with the address below.

## Try it

- "Which breaches were reported this week?"
- "Do any of these vendors appear in recent breach reports? Vodafone, Rogers, Contoso"
- "Any critical vulnerabilities in ActiveMQ, Cacti or Vim?"

## What's included

- **breach-watch:** recent breaches and ransomware, and vendor list checks
- **vulnerability-watch:** news on recent flaws, and whether your products are named
- **advisory-watch:** advisories, threat research and briefings
- **Connector:** `https://mcp.verisq.ai/intelligence/mcp`. Read-only. No account needed.

## Data

The connector receives only what Claude puts in a request: the period, severity, item limit, and any company or product names you ask about. Names are used to filter results and are not stored. To enforce usage limits, it also holds your network address in memory for up to a day and does not log it. The plugin runs no code on your computer and contacts no other service. See the [privacy policy](https://verisq.ai/privacy-policy).

Results cover the most recent items in each feed, and each answer states how far back that reaches. A vendor that isn't named has not been cleared.

Support: [verisq.ai/contact](https://verisq.ai/contact)
