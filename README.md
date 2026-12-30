# Verisq LiveThreat™ plugins for Claude

Three read-only plugins, each backed by a connector at `https://mcp.verisq.ai`:

| Plugin | Connector | What it does |
|---|---|---|
| `verisq-livethreat-intelligence` | `/intelligence/mcp` | Recent breaches, vulnerabilities and advisories, matched to the vendors and products you name |
| `verisq-livethreat-cve-feed` | `/cve/mcp` | What is exploited now, any CVE's record, and a patch order for the products you run |
| `verisq-livethreat-scorecard` | `/scorecard/mcp` | A vendor's outside-in grade by domain, up to ten at a time |

## Try it in Claude Code

```
/plugin marketplace add verisq/verisq-livethreat-claude-plugins
/plugin install verisq-livethreat-cve-feed@verisq-ai
```

In Claude on the web, desktop or mobile, add the connector URL under Customize > Connectors > Add custom connector.

This repository holds no secrets and no data. It must be public before the plugins are listed in the directory.
Each plugin's README carries its example prompts; `LICENSE` in each folder is the Verisq LiveThreat™ Plugin License 1.0: free to install and use with Claude, rights otherwise reserved.
