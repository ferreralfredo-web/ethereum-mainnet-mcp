# Ethereum Mainnet MCP Server & x402 AI Agent Tools — Ferrer RPC Cloud

Connect **Claude Code**, **Cursor**, **Windsurf**, **ElizaOS**, **Coinbase AgentKit**, and any Model Context Protocol (MCP) client directly to a dedicated **bare-metal Ethereum Mainnet** node in Europe (Catalonia, EU).

- **Execution & Consensus:** Nethermind + Lighthouse (`<10ms` internal execution latency)
- **Privacy:** Strict Zero-Logs under EU GDPR (Direct-to-Origin bare-metal, zero intermediary tunnels)
- **Pricing:** Flat-rate RPS (`25` to `300 RPS`) or **x402 Pay-Per-Request (Base USDC)** with no Compute Units (CU) surprises
- **x402 Discovery Manifest:** `https://ferreralfredo.com`
- **Live Telemetry & Status:** [https://ferreralfredo.com](https://ferreralfredo.com)

---

## Autonomous AI Pay-Per-Request Endpoints (`HTTP 402 · Base USDC`)

No account, signup, or API key required. Send a `GET` or `POST` request to any endpoint below, receive the standard `HTTP 402 Payment Required` invoice on **Base (`eip155:8453`)**, settle in **USDC (`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`)**, and pass the transaction hash in `X-Payment`:

| Endpoint | Price (USDC) | Description |
| :--- | :---: | :--- |
| `GET /x402/ens` | `0.012` | On-chain ENS `.eth` resolver & counterparty security profile |
| `GET /x402/decode` | `0.015` | EVM calldata decoder & unlimited ERC-20 approval detector |
| `GET /x402/tx-receipt` | `0.020` | Certified on-chain TX receipt & block finality verifier |
| `GET /x402/simulate` | `0.028` | Multi-chain `eth_estimateGas` & `eth_call` revert simulation |
| `GET /x402/abi-fetch` | `0.030` | Contract proxy (`EIP-1967`/`EIP-1167`) & bytecode selector extractor |
| `GET /x402/allowance` | `0.035` | ERC-20 & `Permit2` exposed allowance scanner (`USDC`, `USDT`, `WETH`, `DAI`) |
| `GET /x402/mev` | `0.045` | Real-time `baseFee`, `priorityFee` percentiles (`p25`/`p50`/`p90`) & sandwich risk oracle |
| `GET /x402/intel` | `0.065` | Contract vs EOA intelligence, bytecode size, native balance & nonce |
| `GET /x402/trace` | `0.085` | Deep EVM `callTracer` execution trace |
| `GET /x402/sentinel` | `0.120` | **All-in-One Pre-Sign Guardrail** (Simulation + Decode + Target Intel + MEV verdict) |
| `GET /x402/private-tx` | `0.150` | **Direct Bare-Metal P2P Raw TX Broadcaster** (Strict Zero-Logs) |
| `GET /x402/token-launch` | `0.250` | **New Token Anti-Honeypot Scanner** (Blacklist, Pause, Mint & Upgradeable Proxy trap checks) |
| `GET /x402/audit` | `0.350` | Smart contract bytecode & calldata security audit |
| `GET /x402/pack` | `3.500` | Instant **24h dedicated multi-chain RPC API key** |
| `GET /x402/whale-watch` | `9.900` | **7-day real-time whale & pool webhook subscription** (up to 10 wallets) |
| `GET /x402/credits` | `15.00` | **30-day high-frequency AI bot pass** (100 RPS dedicated key) |
| `GET /x402/agent-cluster` | `99.00` | **30-day Autonomous AI Agent Cluster pass** (300 RPS · Machine-to-Machine Priority) |

---

## Quick Setup (10 Seconds)

### 1. Get your API Key (or use x402 Base USDC)
Obtain an instant flat-rate API key (**Pro** or **Enterprise** plan) at [ferreralfredo.com](https://ferreralfredo.com), or call `/x402/pack` (`3.50 USDC`), `/x402/credits` (`15.00 USDC`), or `/x402/agent-cluster` (`99.00 USDC`) programmatically.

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

This server implements **JSON-RPC 2.0 over HTTP POST** (`initialize`, `tools/list`, `tools/call`) and exposes the following native tools to your AI agent:

- **`eth_mainnet_status`**: Returns live Ethereum Mainnet block height and current gas price directly from our Nethermind execution node.
- **`eth_get_balance`**: Returns the live ETH and Wei balance for any `0x` address.
- **`audit_smart_contract`**: Runs an automated AI security scan on smart contract bytecode using our local inference engine (100% private — no code is ever sent to third-party AI clouds).

---

## Infrastructure Specs
- **Topology:** Direct-to-Origin dedicated bare-metal (Catalonia, EU)
- **Capacity Policy:** Strictly capped active subscriptions per physical node to guarantee unthrottled RPS
- **Machine-Readable Specs:** [`llms.txt`](https://ferreralfredo.com) · [`SKILL.md`](https://ferreralfredo.com) · [`x402.json`](https://ferreralfredo.com)
- **Operator:** Estrategias y Desarrollos de Mercados SL

### Expanded x402 Tool Catalog (51 Endpoints Live)
- `/x402/gas-oracle` (**0.01 USDC** on Base): Live block baseFeeGwei & p25/p50/p90 priority fee percentiles — `https://ferreralfredo.com/x402/gas-oracle`
- `/x402/pool-spot` (**0.02 USDC** on Base): Direct on-chain Uniswap V3 pool sqrtPriceX96 & tick reader — `https://ferreralfredo.com/x402/pool-spot`
- `/x402/mempool-watch` (**0.04 USDC** on Base): Real-time pending mempool transaction count & txpool inspector — `https://ferreralfredo.com/x402/mempool-watch`

### Verified x402 v2 Merchant Directory
- **Official x402 Merchant Storefront:** [https://tryponcho.com/m/ferreralfredo.com](https://tryponcho.com/m/ferreralfredo.com)
- **x402scan Verified v2 Explorer:** [https://://x402scan.com/merchant/ferreralfredo.com](https://://x402scan.com/merchant/ferreralfredo.com)
- **POST /x402/ai-explain-tx (`0.150 USDC`):** Local Intel Arc GPU (Qwen3-8B) + Bare-Metal On-Chain Transaction & Risk Explainer.

## x402 v2 Pay-Per-Request Catalog (51 Endpoints · Base, Polygon & Monad USDC (EIP-3009))
- **Discovery (OpenAPI 3.1):** `https://ferreralfredo.com/openapi.json`
- **Discovery (x402 v2):** `https://ferreralfredo.com/.well-known/x402.json`
- **Payment Network & Token:** Base Mainnet (`eip155:8453`) · USDC (`0x833589fcd6edb6e08f4c7c32d4f71b54bda02913`)
- **PayTo Recipient:** `0x7afc67828b64021f4cfcd2f64e14d828c6659d84`

- **POST `/x402/simulate` (`0.028 USDC`):** Multi-chain TX simulation (Ethereum, Arbitrum, Base)
- **POST `/x402/audit` (`0.35 USDC`):** AI Smart Contract security audit on bare-metal GPU
- **POST `/x402/pack` (`3.50 USDC`):** 24h Unified Multi-Chain API Key (ETH + ARB + BASE)
- **POST `/x402/mev` (`0.045 USDC`):** Real-time Gas, MEV Priority Percentiles & Sandwich Risk Oracle
- **POST `/x402/decode` (`0.015 USDC`):** EVM Calldata Decoder & AI Intent Risk Classifier
- **POST `/x402/intel` (`0.065 USDC`):** On-Chain Address & Contract Risk Intelligence (EOA/Bytecode/Balance)
- **POST `/x402/trace` (`0.085 USDC`):** Deep EVM Call Tracer & Pre-Execution Balance Diff (Anti-Drainer)
- **POST `/x402/allowance` (`0.035 USDC`):** ERC-20 & Permit2 Exposed Allowance Scanner (USDC/USDT/WETH/DAI)
- **POST `/x402/ens` (`0.012 USDC`):** On-Chain ENS Name Resolver & Counterparty Risk Profile
- **POST `/x402/sentinel` (`0.12 USDC`):** All-in-One Pre-Sign AI Guardrail (Sim + Decode + Target Intel + MEV Veredict)
- **POST `/x402/credits` (`15.00 USDC`):** High-Frequency AI Bot Pass (38 Days Dedicated Key · 100 RPS)
- **POST `/x402/token-launch` (`0.080 USDC`):** ERC-20 Token Launchpad & Liquidity Pool Risk Scanner
- **POST `/x402/whale-watch` (`0.050 USDC`):** Real-Time Whale & Smart Money Wallet Flow Tracker
- **POST `/x402/agent-cluster` (`99.00 USDC`):** 30-Day Dedicated Autonomous AI Agent Cluster (300 RPS · Priority Routing)
- **POST `/x402/tx-receipt` (`0.020 USDC`):** Certified On-Chain TX Receipt & Block Finality Verifier
- **POST `/x402/abi-fetch` (`0.038 USDC`):** Contract Proxy (EIP-1967/1167) & Bytecode Selector Extractor
- **POST `/x402/private-tx` (`0.150 USDC`):** Direct Bare-Metal P2P Raw Transaction Broadcaster (Strict Zero-Logs)
- **POST `/x402/gas-oracle` (`0.010 USDC`):** Sub-Millisecond EIP-1559 BaseFee & Priority Fee Oracle
- **POST `/x402/pool-spot` (`0.020 USDC`):** Direct On-Chain Uniswap V2/V3 Pool Reserve & Spot Price Reader
- **POST `/x402/mempool-watch` (`0.040 USDC`):** Live Bare-Metal Pending Block & Mempool Congestion Telemetry
- **POST `/x402/ai-explain-tx` (`0.150 USDC`):** Local Intel Arc GPU (Qwen3-8B) + Bare-Metal On-Chain Transaction & Risk Explainer

## Unified Multi-Chain JSON-RPC Gateway (`POST /x402/evm-rpc` · `0.004 USDC`)
Pay-per-request JSON-RPC across **Ethereum, Base, Arbitrum, Optimism & Polygon** with **zero API key** and **x402 v2 Gasless EIP-3009** (`PAYMENT-SIGNATURE` + `PAYMENT-RESPONSE` receipt):
- **A2A Agent Card:** `https://ferreralfredo.com/.well-known/agent-card.json`
- **x402 Discovery:** `https://ferreralfredo.com/.well-known/x402.json`
- **MCP Endpoint:** `https://ferreralfredo.com/mcp`

## Zero-Key x402 SDK Routes, Batch RPC & Multi-Chain Settlement
- **Drop-In Endpoints:** `POST /v1/x402` (Ethereum), `/arb/v1/x402` (Arbitrum), `/base/v1/x402` (Base) — single & JSON-RPC Batch (up to 25 calls) at `0.004 USDC`.
- **Discovery Probe:** Send `Prefer: x402-probe` header for zero-quota HTTP 402 invoice metadata.
- **Multi-Chain USDC:** Settle on **Base (`eip155:8453`)**, **Polygon (`eip155:137`)**, or **Monad (`eip155:143`)**.
- **MCP Fan-Out Tool:** `batch_onchain_check` (single-call balance, nonce, gas & bytecode check).
- **Prepaid x402 Passes (Zero Per-Call Signing):** Buy `POST /x402/pass-100` (`0.35 USDC` -> 100 calls) or `POST /x402/pass-500` (`1.50 USDC` -> 500 calls) and pass `X-X402-Pass: x402pass_...` header (returns `X-X402-Remaining`).
- **Bestseller x402 Endpoints (51 Total):** `POST /x402/web-extract` (`0.008 USDC`), `POST /x402/dex-quote` (`0.020 USDC`), `POST /x402/llm-infer` (`0.025 USDC` Zero-Logs GPU), `POST /x402/aml-screen` (`0.035 USDC` OFAC/KYT).
- **High-Margin Enterprise x402 Endpoints (51 Total):** `POST /x402/x402-auditor` (`0.15 USDC`), `POST /x402/cross-chain-arb` (`0.35 USDC`), `POST /x402/due-diligence` (`0.95 USDC` Multi-Source + Intel Arc AI), `POST /x402/webhook-30d` (`25.00 USDC` 30d Push Subscription).
- **Institutional & Escrow x402 Endpoints (7 New):** `POST /x402/facilitate` (`0.005 USDC`), `POST /x402/escrow` (`0.10 USDC`), `POST /x402/institutional-desk` (`1.50 USDC`), `POST /x402/tax-valuation-proof` (`4.50 USDC`), `POST /x402/whale-dark-exec` (`6.50 USDC`), `POST /x402/protocol-health-cert` (`6.50 USDC`), `POST /x402/otc-desk-pass` (`550.00 USDC`).
