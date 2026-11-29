# Ethereum Mainnet MCP Server — Ferrer RPC Cloud

Connect **Claude Code**, **Cursor**, **Windsurf**, and any Model Context Protocol (MCP) client directly to a dedicated **bare-metal Ethereum Mainnet** node in Europe (Catalonia, EU).

- **Execution & Consensus:** Nethermind + Lighthouse (`<10ms` internal execution latency)
- **Privacy:** Strict Zero-Logs under EU GDPR (Direct-to-Origin bare-metal, zero intermediary tunnels)
- **Pricing:** Flat-rate RPS (`25` to `300 RPS`) with no Compute Units (CU) surprises
- **Live Telemetry & Status:** [https://ferreralfredo.com](https://ferreralfredo.com)

---

## Quick Setup (10 Seconds)

### 1. Get your API Key
Obtain an instant flat-rate API key (**Pro** or **Enterprise** plan) at [ferreralfredo.com](https://ferreralfredo.com).

### 2. Configure your MCP Client
Add the following block to your MCP configuration file (or copy [mcp-config.example.json](./mcp-config.example.json)):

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

---

## Available MCP Tools (Pro & Enterprise Plans)

This server implements **JSON-RPC 2.0 over HTTP POST** (`initialize`, `tools/list`, `tools/call`) at `POST https://ferreralfredo.com<API_KEY>` and exposes the following native tools to your AI agent:

- **`eth_mainnet_status`**: Returns live Ethereum Mainnet block height and current gas price directly from our Nethermind execution node.
- **`eth_get_balance`**: Returns the live ETH and Wei balance for any `0x` address.
- **`audit_smart_contract`**: Runs an automated AI security scan on smart contract bytecode using our local GPU inference engine (informational analysis, 100% private — no code is ever sent to third-party AI clouds).

---

## Infrastructure Specs
- **Topology:** Direct-to-Origin dedicated bare-metal (Catalonia, EU)
- **Capacity Policy:** Strictly capped active subscriptions per physical node to guarantee unthrottled RPS
- **Machine-Readable Specs:** [`llms.txt`](https://ferreralfredo.com) · [`SKILL.md`](https://ferreralfredo.com)
- **Operator:** Estrategias y Desarrollos de Mercados SL

