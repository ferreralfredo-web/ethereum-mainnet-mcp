---
name: ferrer-rpc-cloud
description: Dedicated European Bare-Metal Ethereum & L2 RPC + 20 Autonomous x402 AI Security, MEV, ENS & Simulation Tools (Base USDC · Zero-Logs).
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
12. **`GET https://ferreralfredo.com/x402/token-launch`** (`0.250 USDC`) — New token anti-honeypot & bytecode trap scanner.
13. **`GET https://ferreralfredo.com/x402/audit`** (`0.350 USDC`) — Smart contract bytecode & calldata security audit.
14. **`GET https://ferreralfredo.com/x402/pack`** (`3.50 USDC`) — Instant 24h dedicated multi-chain RPC API key.
15. **`GET https://ferreralfredo.com/x402/whale-watch`** (`9.90 USDC`) — 7-day real-time whale & pool webhook subscription (up to 10 wallets).
16. **`GET https://ferreralfredo.com/x402/credits`** (`15.00 USDC`) — 30-day high-frequency AI bot pass (100 RPS dedicated key).
17. **`GET https://ferreralfredo.com/x402/agent-cluster`** (`99.00 USDC`) — 30-day Autonomous AI Agent Cluster pass (300 RPS).

## Dedicated RPC & MCP Endpoints (Flat-Rate API Key)
- **JSON-RPC HTTPS:** `https://ferreralfredo.com/v1/YOUR_API_KEY`
- **WebSocket WSS:** `wss://://ferreralfredo.com`
- **MCP Server:** `https://ferreralfredo.com/mcp/v1/public/v1/public/v1/YOUR_API_KEY`

- GET /x402/gas-oracle?chain=ethereum (0.008 USDC): BaseFee & PriorityFee percentiles.
- GET /x402/pool-spot?pool=0x...&chain=base (0.015 USDC): Uniswap v2/v3 pool reserves & spot.
- GET /x402/mempool-watch?chain=ethereum (0.050 USDC): Live pending block & mempool telemetry.

## x402 v2 Pay-Per-Request Catalog (21 Endpoints · Base Mainnet USDC)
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
- **POST `/x402/credits` (`15.00 USDC`):** High-Frequency AI Bot Pass (30 Days Dedicated Key · 100 RPS)
- **POST `/x402/token-launch` (`0.080 USDC`):** ERC-20 Token Launchpad & Liquidity Pool Risk Scanner
- **POST `/x402/whale-watch` (`0.050 USDC`):** Real-Time Whale & Smart Money Wallet Flow Tracker
- **POST `/x402/agent-cluster` (`99.00 USDC`):** 30-Day Dedicated Autonomous AI Agent Cluster (300 RPS · Priority Routing)
- **POST `/x402/tx-receipt` (`0.020 USDC`):** Certified On-Chain TX Receipt & Block Finality Verifier
- **POST `/x402/abi-fetch` (`0.030 USDC`):** Contract Proxy (EIP-1967/1167) & Bytecode Selector Extractor
- **POST `/x402/private-tx` (`0.150 USDC`):** Direct Bare-Metal P2P Raw Transaction Broadcaster (Strict Zero-Logs)
- **POST `/x402/gas-oracle` (`0.010 USDC`):** Sub-Millisecond EIP-1559 BaseFee & Priority Fee Oracle
- **POST `/x402/pool-spot` (`0.020 USDC`):** Direct On-Chain Uniswap V2/V3 Pool Reserve & Spot Price Reader
- **POST `/x402/mempool-watch` (`0.040 USDC`):** Live Bare-Metal Pending Block & Mempool Congestion Telemetry
- **POST `/x402/ai-explain-tx` (`0.150 USDC`):** Local Intel Arc GPU (Qwen3-8B) + Bare-Metal On-Chain Transaction & Risk Explainer

### Extended EVM State, Portfolio & Event Telemetry (0.020 - 0.045 USDC)
- GET/POST /x402/tx-nonce-sim (0.020 USDC): Pre-sign nonce (latest vs pending), ETH gas balance & fee estimator.
- GET/POST /x402/erc20-balances (0.025 USDC): Multi-token wallet portfolio reader (ETH + USDC, USDT, WETH, DAI) across Ethereum, Arbitrum & Base.
- GET/POST /x402/contract-storage (0.030 USDC): Direct EVM storage slot reader (eth_getStorageAt) & EIP-1967 proxy implementation detector.
- GET/POST /x402/event-logs (0.045 USDC): Fast bare-metal contract event logs scanner (eth_getLogs) filtered by address & topic0.

### Live DEX Price Oracle & Merchant Checkout Verifier (0.008 - 0.015 USDC)
- GET/POST /x402/price-feed (0.008 USDC): Real-time bare-metal Uniswap V3 spot price oracle (ETH/USDC, WBTC/USDC, ARB/USDC) across Ethereum, Arbitrum & Base.
- GET/POST /x402/verify-payment (0.015 USDC): Merchant crypto checkout & on-chain receipt verifier for ETH and USDC payments.
