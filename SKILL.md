---
name: ferrer-rpc-cloud
description: Dedicated European Bare-Metal Ethereum & L2 RPC + 17 Autonomous x402 AI Security, MEV, ENS & Simulation Tools (Base USDC · Zero-Logs).
homepage: https://ferreralfredo.com
---

# Ferrer RPC Cloud — Bare-Metal RPC & x402 AI Agent Skill

Use this skill to interact with Ethereum Mainnet (Nethermind + Lighthouse, <10ms EU latency) or execute autonomous pay-per-request on-chain checks using **x402 micropayments (Base USDC)** with zero registration.

- **Discovery Manifest:** `https://ferreralfredo.com/.well-known/x402.json`
- **LLM Index:** `https://ferreralfredo.com/llms.txt`
- **GitHub MCP Repo:** https://github.com/ferreralfredo-web/ethereum-mainnet-mcp
- **Payment Network:** Base Mainnet (`eip155:8453`) · **USDC:** `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`

## Autonomous x402 Endpoints (GET or POST · Pass Base TX hash in `X-Payment`)

1. **`GET https://ferreralfredo.com/x402/ens`** (`0.012 USDC`) — On-chain ENS `.eth` resolver & counterparty risk profile.
2. **`GET https://ferreralfredo.com/x402/decode`** (`0.015 USDC`) — EVM calldata decoder & unlimited ERC-20 approval detector.
3. **`GET https://ferreralfredo.com/x402/tx-receipt`** (`0.020 USDC`) — Certified on-chain TX receipt & block finality verifier.
4. **`GET https://ferreralfredo.com/x402/simulate`** (`0.028 USDC`) — Multi-chain `eth_estimateGas` & `eth_call` revert simulation.
5. **`GET https://ferreralfredo.com/x402/abi-fetch`** (`0.030 USDC`) — EIP-1967 proxy resolver & bytecode function selector extractor.
6. **`GET https://ferreralfredo.com/x402/allowance`** (`0.035 USDC`) — ERC-20 & `Permit2` exposed allowance scanner (`USDC`, `USDT`, `WETH`, `DAI`).
7. **`GET https://ferreralfredo.com/x402/mev`** (`0.045 USDC`) — Live `baseFee`, `priorityFee` percentiles (`p25`/`p50`/`p90`) & sandwich risk oracle.
8. **`GET https://ferreralfredo.com/x402/intel`** (`0.065 USDC`) — Contract vs EOA intelligence, bytecode size, balance & nonce.
9. **`GET https://ferreralfredo.com/x402/trace`** (`0.085 USDC`) — Deep EVM `callTracer` execution trace.
10. **`GET https://ferreralfredo.com/x402/sentinel`** (`0.120 USDC`) — All-in-one pre-sign guardrail (Simulation + Decode + Target Intel + MEV verdict).
11. **`GET https://ferreralfredo.com/x402/private-tx`** (`0.150 USDC`) — Direct bare-metal P2P raw TX broadcaster (`eth_sendRawTransaction`, Zero-Logs).
12. **`GET https://ferreralfredo.com/x402/token-launch`** (`0.080 USDC`) — New token anti-honeypot & bytecode trap scanner.
13. **`GET https://ferreralfredo.com/x402/audit`** (`0.350 USDC`) — Smart contract bytecode & calldata security audit.
14. **`GET https://ferreralfredo.com/x402/pack`** (`3.50 USDC`) — Instant 24h dedicated multi-chain RPC API key.
15. **`GET https://ferreralfredo.com/x402/whale-watch`** (`0.050 USDC`) — 7-day real-time whale & pool webhook subscription (up to 10 wallets).
16. **`GET https://ferreralfredo.com/x402/credits`** (`15.00 USDC`) — 30-day high-frequency AI bot pass (100 RPS dedicated key).
17. **`GET https://ferreralfredo.com/x402/agent-cluster`** (`99.00 USDC`) — 30-day Autonomous AI Agent Cluster pass (300 RPS).

## Dedicated RPC & MCP Endpoints (Flat-Rate API Key)
- **JSON-RPC HTTPS:** `https://ferreralfredo.com/v1/YOUR_API_KEY`
- **WebSocket WSS:** `wss://://ferreralfredo.com`
- **MCP Server:** `https://ferreralfredo.com/mcp/v1/YOUR_API_KEY`

### Additional x402 Endpoints
- `/x402/gas-oracle` (0.01 USDC): Live block baseFeeGwei & p25/p50/p90 priority fee percentiles — `https://ferreralfredo.com/x402/gas-oracle`
- `/x402/pool-spot` (0.02 USDC): Direct on-chain Uniswap V3 pool sqrtPriceX96 & tick reader — `https://ferreralfredo.com/x402/pool-spot`
- `/x402/mempool-watch` (0.04 USDC): Real-time pending mempool transaction count & txpool inspector — `https://ferreralfredo.com/x402/mempool-watch`
- **POST /x402/ai-explain-tx (`0.150 USDC`):** Local Intel Arc GPU (Qwen3-8B) + Bare-Metal On-Chain Transaction & Risk Explainer.
