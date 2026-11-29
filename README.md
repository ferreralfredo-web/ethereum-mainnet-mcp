# ethereum-mainnet-mcp
MCP Server &amp; Direct-to-Origin Bare-Metal Ethereum Mainnet RPC (Nethermind + Lighthouse, EU GDPR Zero-Logs) for Claude Code, Cursor &amp; Windsurf.
# Ethereum Mainnet MCP Server — Ferrer RPC Cloud

Connect **Claude Code**, **Cursor**, **Windsurf**, and any Model Context Protocol (MCP) client directly to a dedicated **bare-metal Ethereum Mainnet** node in Europe (Catalonia, EU).

- **Execution & Consensus:** Nethermind + Lighthouse (`<10ms` internal execution latency)
- **Privacy:** Strict Zero-Logs under EU GDPR (Direct-to-Origin bare-metal, zero intermediary tunnels)
- **Pricing:** Flat-rate RPS (`25` to `300 RPS`) with no Compute Units (CU) surprises
- **Live Telemetry & Status:** [https://ferreralfredo.com](https://ferreralfredo.com)

---

## Quick Setup (10 Seconds)

### 1. Get your API Key
Obtain an instant flat-rate API key at [ferreralfredo.com](https://ferreralfredo.com).

### 2. Configure your MCP Client
Add the following block to your MCP configuration file:

- **Claude Code / Claude Desktop:** `claude_desktop_config.json`
- **Cursor:** `.cursor/mcp.json`
- **Windsurf:** `~/.codeium/windsurf/mcp_config.json`

```json
{
  "mcpServers": {
    "ethereum-mainnet-ferrer": {
      "url": "https://ferreralfredo.com"
    }
  }
}
```

*(Note: Verify the exact `/mcp/v1/` path format from your dashboard email or the "10-Second Integration" tab on [ferreralfredo.com](https://ferreralfredo.com)).*

---

## What You Can Ask Your AI Agent
Once connected, your AI assistant can query live Ethereum Mainnet state directly without rate-limit bottlenecks:
- *"Check the latest finalized block and current base fee on Ethereum Mainnet."*
- *"Inspect the bytecode and recent logs for contract `0x...`."*
- *"Simulate a transaction or check wallet balance and nonce before broadcasting."*

---

## Infrastructure Specs
- **Topology:** Direct-to-Origin dedicated bare-metal (Catalonia, Spain, EU)
- **Capacity Policy:** Strictly capped active subscriptions per physical node to guarantee unthrottled RPS
- **Operator:** Estrategias y Desarrollos de Mercados SL
