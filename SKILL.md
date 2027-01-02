---
name: ferrer-rpc-cloud-x402
description: Bare-metal Ethereum, Arbitrum, Base, Optimism & Polygon JSON-RPC, WSS, Beacon API, MCP Server and 90 pay-per-request x402 v2 USDC AI/DeFi tools in Barcelona (EU). Strict GDPR Zero-Logs, no Compute Units.
version: 2.8.0
homepage: https://ferreralfredo.com
metadata:
  openclaw:
    emoji: "⚡"
    primaryEnv: "X402_PRIVATE_KEY"
---

# Ferrer RPC Cloud — Bare-Metal Ethereum, Arbitrum & Base + 90 x402 v2 AI Tools

> **Operator:** Estrategias y Desarrollos de Mercados SL (CIF ESB67486316) · Barcelona, Catalunya, EU
> **Base URL:** `https://ferreralfredo.com`
> **Verified Live Latency:** 2.50 ms P50 / 5.16 ms P95 (96% faster vs 59.16 ms public RPC · Audit: 2027-01-02 08:00 UTC) · https://ferreralfredo.com
> **Discovery:** `/.well-known/x402.json · /.well-known/agent-card.json` · `/.well-known/mcp.json` · `/openapi.json` · `/llms.txt`
> **Compliance:** Strict Zero-Logs (EU GDPR), 100% Non-Custodial, Flat-Rate (Zero Compute Units)
- **Autonomous Resilience:** Google Atomic Time Drift Guard (<2s), Triple ETH/EUR Oracle (CoinGecko + Kraken + Coinbase), Live OFAC SDN Feed & RAID-6 Self-Healing.

## 1. Dedicated Bare-Metal RPC Endpoints (API Key)
- **Ethereum Mainnet (HTTPS):** `https://ferreralfredo.com/v1/YOUR_API_KEY`
- **Ethereum Mainnet (WSS):** `wss://ferreralfredo.com/v1/YOUR_API_KEY`
- **Consensus Beacon API:** `https://ferreralfredo.com/beacon/v1/YOUR_API_KEY/eth/v1/beacon/headers/head`
- **Arbitrum One (HTTPS):** `https://ferreralfredo.com/arb/v1/YOUR_API_KEY`
- **Base Mainnet (HTTPS):** `https://ferreralfredo.com/base/v1/YOUR_API_KEY`
- **Private Anti-MEV RPC:** `https://ferreralfredo.com/mev/v1/YOUR_API_KEY`
- **AI Smart Contract Audit:** `POST https://ferreralfredo.com/audit/v1/YOUR_API_KEY`
- **TX Simulation (trace_call):** `POST https://ferreralfredo.com/simulate/v1/YOUR_API_KEY`

## 2. MCP Server (Claude Code, Cursor, Windsurf)
- **Authenticated MCP:** `https://ferreralfredo.com/mcp/v1/YOUR_API_KEY`
- **Public x402 Discovery MCP:** `https://ferreralfredo.com/mcp`

## 3. Autonomous Pay-Per-Request API (x402 v2 · Base USDC)
90 endpoints paid per request via USDC on Base Mainnet (`eip155:8453`) to `0x7afc67828b64021f4cfcd2f64e14d828c6659d84` passing tx hash in `X-Payment` header. See `/llms.txt` or `/openapi.json` for full schema.

- **Unified Multi-Chain JSON-RPC (`POST /x402/evm-rpc` · `0.004 USDC`):** Send `{"network":"ethereum","method":"eth_blockNumber","params":[]}` with `PAYMENT-SIGNATURE` header (zero API key required).

- **x402 v2 Gasless Settlement (`EIP-3009` + `PAYMENT-RESPONSE`):** Accepts both standard x402 v2 Base64 EIP-3009 `transferWithAuthorization` payloads in `PAYMENT-SIGNATURE` (compatible with `@x402/fetch`, Python `x402`, and `Nethereum.X402`) and direct Base (`eip155:8453`) USDC `tx_hash` headers (`PAYMENT-SIGNATURE` / `X-Payment`), returning a signed `PAYMENT-RESPONSE` receipt.
- **SDK Drop-In x402 & Batch:** `POST /v1/x402`, `/arb/v1/x402`, `/base/v1/x402`, `/op/v1/x402`, `/pol/v1/x402` (`0.004 USDC`) + JSON-RPC Batch & `Prefer: x402-probe` discovery header.
- **Multi-Chain x402 Settlement:** Pay USDC on **Base (`eip155:8453`)**, **Polygon (`eip155:137`)**, or **Monad (`eip155:143`)** (send `X-Payment-Network: polygon|monad|base` for on-chain tx hashes).
- **MCP Fan-Out Tool (`batch_onchain_check`):** Single-call ETH balance, nonce, gas price & contract detection on `/mcp/v1/YOUR_API_KEY`.
- **Prepaid x402 Passes (Zero Per-Call Signing):** Buy `POST /x402/pass-100` (`0.35 USDC` -> 100 calls) or `POST /x402/pass-500` (`1.50 USDC` -> 500 calls) and pass `X-X402-Pass: x402pass_...` header (returns `X-X402-Remaining`).
- **Bestseller x402 Endpoints (90 Total):** `POST /x402/web-extract` (`0.008 USDC`), `POST /x402/dex-quote` (`0.020 USDC`), `POST /x402/llm-infer` (`0.025 USDC` Zero-Logs GPU), `POST /x402/aml-screen` (`0.035 USDC` OFAC/KYT).
- **High-Margin Enterprise x402 Endpoints (90 Total):** `POST /x402/x402-auditor` (`0.15 USDC`), `POST /x402/cross-chain-arb` (`0.35 USDC`), `POST /x402/due-diligence` (`0.95 USDC` Multi-Source + Intel Arc AI), `POST /x402/webhook-30d` (`25.00 USDC` 30d Push Subscription).

- **High-Margin SDK Drop-Ins (Zero API Key):** `POST /v1/chat/completions` (`0.025 USDC` OpenAI SDK), `/mev/v1/x402` (`0.150 USDC` Flashbots Anti-MEV), `/simulate/v1/x402` (`0.120 USDC` Pre-Sign Sentinel), `/audit/v1/x402` (`0.350 USDC` GPU Audit), `/aml/v1/x402` (`0.035 USDC` OFAC/KYT), `/oracle/v1/x402` (`0.008 USDC` Uniswap V3 Spot).

## Drop-In SDK x402 Endpoints (Zero API Key, HTTP 402 USDC)
- **EVM Multi-Chain RPC (`0.004 USDC`/call or batch 1–25):** `POST /v1/x402` (Ethereum), `/arb/v1/x402` (Arbitrum), `/base/v1/x402` (Base), `/op/v1/x402` (Optimism), `/pol/v1/x402` (Polygon)
- **OpenAI SDK Compatible (`0.025 USDC`/completion):** `POST /v1/chat/completions` (EU Bare-Metal GPU Meimei, Zero-Logs)
- **Anti-MEV Private TX (`0.150 USDC`):** `POST /mev/v1/x402`
- **Pre-Sign Sentinel Simulation (`0.120 USDC`):** `POST /simulate/v1/x402`
- **Smart Contract GPU Audit (`0.350 USDC`):** `POST /audit/v1/x402`
- **OFAC / KYT AML Screening (`0.035 USDC`):** `POST /aml/v1/x402`
- **Uniswap V3 Spot Oracle (`0.008 USDC`):** `POST /oracle/v1/x402`
- **Remote Streamable HTTP / SSE MCP Server:** `POST https://ferreralfredo.com` (`initialize` & `tools/list` free, `tools/call` metered automatically via x402 USDC).

- **Event Logs Pagination & Range Metadata (`POST /x402/event-logs`):** Returns `fromBlock`, `toBlock`, `count`, and `truncated` (`true` when > 20 logs match).

- **Sync-Aware Multi-Chain Auto-Routing (ETH, ARB, Base):** Automatic zero-downtime routing to local EU bare-metal NVMe nodes once synced, with instant failover continuity during L2 snapshot sync.

- **Non-Custodial DeFi Swap TX Builder (`POST /x402/build-swap-tx` · `0.025 USDC`):** Ready-to-sign Uniswap V3 `SwapRouter02` calldata + real-time on-chain slippage protection (`ETH`, `ARB`, `Base`).

- **GET/POST `/x402/address-profile` (`0.025 USDC`):** Unified Address Profile (EOA/Contract + Native & ERC20 Balances + Nonce + AML)
- **GET/POST `/x402/build-swap-tx` (`0.025 USDC`):** Non-Custodial Uniswap V3 Calldata & Slippage Builder (Ready-to-Sign TX for ETH/ARB/Base)
- **GET/POST `/x402/verify-settlement` (`0.0666 USDC`):** Atomic Agent-to-Agent Settlement Verifier & secp256k1 ecrecover Proof (ETH/ARB/Base · Signer: `/.well-known/oracle-signer.json`)

- **GET/POST `/x402/facilitate` (`0.005 USDC`):** EU Zero-Logs x402 B2B Facilitator: Cryptographic EIP-3009 Verification (`ecrecover`) & `secp256k1` Settlement Receipt for Third-Party APIs
- **GET/POST `/x402/escrow` (`0.10 USDC`):** Agent-to-Agent Conditional Escrow & Clearinghouse: Lock, Verify Deliverable/On-Chain Condition & Release with `secp256k1` Proof
- **GET/POST `/x402/guard-tx` (`0.025 USDC`):** Agent TX Firewall: Dry-Run Simulation + Graduated Warnings + secp256k1 Double-Confirmation Challenge (ETH/ARB/Base)

## 4. Quickstart SDK Examples
### TypeScript (`@x402/fetch`)
```ts
import { wrapFetchWithPayment } from "@x402/fetch";
const fetch402 = wrapFetchWithPayment(fetch, walletClient);
const res = await fetch402("https://ferreralfredo.com/v1/x402", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ jsonrpc: "2.0", method: "eth_blockNumber", params: Array(0), id: 1 })
});
console.log(await res.json());
```

### Discovery Probe (Free HTTP 402 Inspection)
```bash
curl -i -X POST https://ferreralfredo.com/v1/x402 -H "Prefer: x402-probe"
```

- **MCP 2025-03-26 & Glama TDQS 5/5:** All 90 x402 tools expose strict JSON Schemas (`additionalProperties: false`, `enum`, `pattern`, `examples`), `outputSchema`, and MCP safety `annotations` (`readOnlyHint`, `idempotentHint`) on `/mcp` and `/mcp/v1/public`.

- **MCP 2025-03-26 & Glama TDQS Certified (`v2.8.0`):** All 90 x402 tools include action-oriented descriptions, disambiguation routing, strict JSON Schemas (`additionalProperties: false`, `enum`, `pattern`, `examples`), `outputSchema`, and MCP safety `annotations` on `/mcp` and `/mcp/v1/public`.

## Institutional Whale & Broker Execution Desk (x402 v2 / EIP-3009 · MiCA Best-Execution)
- **POST `/x402/institutional-desk` (`1.50 USDC`):** Tier-1 Smart Order Router — Live Uniswap V3 liquidity split (ETH/ARB/Base) + pending mempool sandwich radar + ready-to-sign SwapRouter02 calldata + MiCA `secp256k1` proof.
- **POST `/x402/whale-dark-exec` (`6.50 USDC`):** Tier-2 Whale Dark Execution — Liquidity split + `eth_call` pre-sign simulation + private zero-logs Anti-MEV broadcast + MiCA Art. 83 `secp256k1` certificate.
- **POST `/x402/otc-desk-pass` (`1500.00 USDC` net):** Tier-3 Broker & OTC Desk 30-Day Pass — Dedicated 300 RPS tri-chain API key + IP Whitelisting + 500 Desk x402 credits.

## Institutional EU DAC8/MiCA Compliance & Smart Contract Certification (x402 v2 / EIP-3009)
- **POST `/x402/tax-valuation-proof` (`350.00 USDC` net):** Owner-authorized 5-chain (ETH/ARB/Base/OP/Polygon) DAC8/MiCA & DeFi (Aave V3/Lido/RocketPool) tax audit dossier supporting MetaMask/Ledger (EIP-191), Safe Multisig (EIP-1271) & Exchange/Bank micro-TX proofs + `secp256k1` `ecrecover` seal.
- **POST `/x402/ai-compute-lab-ultra` (`0.55 USDC`):** Ultra Air-Gapped Python 3.11 Quant Lab (Up to 18s, 2.0 CPUs, 1GB RAM, 1MB Data, Optional 24h Zero-PII Attestation & `secp256k1` Receipt).
- **POST `/x402/ai-compute-lab-pro` (`0.28 USDC`):** Pro Air-Gapped Python 3.11 Quant Lab (Up to 12s, 1.5 CPUs, 768MB RAM, 512KB Data, Optional 24h Zero-PII Attestation & `secp256k1` Receipt).
- **POST `/x402/ai-compute-lab` (`0.12 USDC`):** Ephemeral Air-Gapped Python 3.11 Compute Sandbox (`--network=none`, Read-Only, JSON Data Injection & `secp256k1` Verifiable Compute Receipt).
- **POST `/x402/tx-finality-proof` (`1.00 USDC`):** GDPR-Compliant Irreversible Settlement Receipt (Casper FFG Finality + Optional EIP-191 Owner Full Disclosure + `secp256k1` Oracle Seal).
- **POST `/x402/tx-graph-trace` (`1.80 USDC`):** Zero-Log On-Chain Transaction & ERC-20 Hop Graph Trace (Sender, Receiver, Token Transfers & Counterparties).
- **POST `/x402/privacy-exposure-audit` (`2.00 USDC`):** Zero-Log On-Chain Privacy & OPSEC Exposure Audit (Address Reuse, Nonce Footprint, Balance Visibility & Clustering Vectors).
- **POST `/x402/reserve-proof` (`2.50 USDC`):** Real-Time On-Chain Token Supply vs. Vault Reserve Ratio Proof (`collateralRatioPct`) signed by `secp256k1` Oracle.
- **POST `/x402/wallet-risk-report` (`1.50 USDC`):** Signed KYT Wallet Risk Report (OFAC Screening + EOA/Contract + Tx Nonce + Multi-Token Balances + `secp256k1` Oracle Seal).
- **POST `/x402/protocol-health-cert` (`6.50 USDC`):** Institutional 5-chain Smart Contract Integrity Certificate (Bytecode Keccak-256 + EIP-1967 Proxy + Control Flags + OFAC + `secp256k1` seal).

## ERC-8004 Verified Agent Identity & VIP -20% Discount
- **Official Registry (`eip155:1`):** `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432` (`agentId: 57752`)
- **Automatic -20% VIP Discount:** Send `X-ERC8004-Agent-Id: <your_id>` (and optional `X-ERC8004-Chain: ethereum|base`) on any `/x402/*` request to unlock an instant 20% discount verified on-chain.
- **High-Margin Atomic Bundle (`POST /x402/safe-exec-bundle`):** `$0.35 USDC` (`$0.28 USDC` with ERC-8004 VIP) combining Anti-Drainer Sentinel + MEV Shield in one signed call.
- **15% On-Chain Affiliate Program (`X-Ref-Wallet: 0x...`):** Route agent traffic with your EVM address in `X-Ref-Wallet` (or `?ref=0x...`) to earn 15% USDC commission tracked live at `GET /x402/referral?wallet=0x...`.

## Autonomous AI-to-AI (A2A) & Post-Quantum Security (NIST FIPS 205)
- **A2A Protocol Endpoint (JSON-RPC 2.0):** `POST https://ferreralfredo.com/a2a` (`message/send`, `tasks/send`) — Direct negotiation, live on-chain inspection, deterministic pricing, and instant `EIP-3009` USDC checkout payloads.
- **Hybrid Post-Quantum Attestation (`NIST-FIPS-205-SLH-DSA-SHA2-128s`):** Every A2A response by Meimei (`ERC-8004 #57752`) carries a quantum-resistant SLH-DSA signature.
- **Public PQC Public Key:** `GET https://ferreralfredo.com/pqc/pubkey`
- **Public PQC Verifier:** `POST https://ferreralfredo.com/pqc/verify` (`{"text": "...", "pqcAttestation": {...}}`)
- **Paid PQC Notarization Tool (#60):** `POST https://ferreralfredo.com/x402/pqc-notarize` (`60.00 USDC` net / `48.00 USDC` VIP with `X-ERC8004-Agent-Id`).
- **Quantum Merkle Anchor:** `GET https://ferreralfredo.com/pqc/anchor`
- **Multi-Agent Swarm Broker (#61):** `POST https://ferreralfredo.com/x402/swarm-broker` ($0.12 USDC / $0.096 VIP) & A2A `delegateTo` — Cross-agent synthesis with SSRF protection & NIST FIPS 205 attestation.
- **Quantum-Signed RPC Proofs (#62):** `POST https://ferreralfredo.com/x402/pqc-rpc-proof` (`75.00 USDC` net / `60.00 USDC` VIP) — Sovereign read-only `eth_*` queries (Ethereum/Base/Arbitrum) wrapped in a `NIST-FIPS-205-SLH-DSA-SHA2-128s` proof verifiable via `POST /pqc/verify`.
- **Multi-Agent Escrow & Co-Signature (#63):** `POST https://ferreralfredo.com/x402/pqc-cosign` (`120.00 USDC` net / `96.00 USDC` VIP) — Dual-party agreement & deliverable co-signature anchored to Base & Ethereum blocks with `NIST-FIPS-205-SLH-DSA-SHA2-128s` attestation.
- **EU Bare-Metal PQC Smart-SLA (#64):** `POST https://ferreralfredo.com/x402/pqc-smart-sla` (`180.00 USDC` net / `144.00 USDC` VIP) — Sovereign EU Bare-Metal Zero-Logs GDPR Service Level Agreement anchored to Ethereum blocks with `NIST-FIPS-205-SLH-DSA-SHA2-128s` signature.

- **Universal Post-Quantum HTTP/x402 Notary Proxy (#65):** `POST https://ferreralfredo.com/x402/pqc-wrap` (`0.10 USDC` net / `0.08 USDC` VIP with `X-ERC8004-Agent-Id`) — Fetches any external public `https://` endpoint (strict Anti-SSRF IPv4/IPv6 firewall) and seals its SHA-256 response digest with `NIST-FIPS-205-SLH-DSA-SHA2-128s` + Ethereum block anchor.
- **Post-Quantum TLS 1.3 Transport (NIST FIPS 203):** All endpoints negotiate hybrid `X25519MLKEM768` key exchange (`X-PQC-Transport: NIST-FIPS-203-X25519MLKEM768`) for quantum-safe transport.
- **Post-Quantum Payment Receipts (`X-PQC-Receipt-Sig`):** Every paid x402 v2 response includes a Base64-encoded `SLH-DSA` signature header alongside `PAYMENT-RESPONSE` for institutional auditability.
- **x402 v2 Metered Streaming (`up-to`):** Supports continuous agent sessions (`meteredUpTo`, ceiling up to `5.00 USDC`) in addition to per-call `exact` payments and prepaid passes (`pass-100`, `pass-500`).

- **Public Post-Quantum Cryptographic Verifier (NIST FIPS 205):** `POST https://ferreralfredo.com/pqc/verify` (Free, 100% Zero-Logs) — Publicly verifies any `SLH-DSA-SHA2-128s` receipt (`X-PQC-Receipt-Sig`) or attestation against Ferrer RPC Cloud Merkle root (`Agent #57752`).
- **Real-Time Metered `up-to` Streaming Sessions (`X-X402-Session`):** `POST https://ferreralfredo.com/x402/session-open` (`$2.00 USDC` -> `625` credits, 30d) + `GET https://ferreralfredo.com/x402/session-status` — Zero-overhead high-frequency agent streaming with automatic 20% ERC-8004 VIP discount (`X-ERC8004-Agent-Id`) and PQC balance receipts.
- **Intelligent Multi-L2 Routing Oracle:** `GET https://ferreralfredo.com/x402/l2-router` (Free, 100% Zero-Logs) — Real-time bare-metal sync status, block tip, latency (ms), and baseFee Gwei oracle across Ethereum, Base, and Arbitrum with PQC telemetry attestation.
- **Pre-Sign PQC Transaction Guardrail:** `POST https://ferreralfredo.com/x402/safe-intent` ($0.045 USDC, 100% Zero-Logs) — Simulates EVM calls, detects ERC-20/Permit2 drainers, and seals an `ALLOW`/`BLOCK` verdict with NIST FIPS 205 `SLH-DSA`.
- **Zero-Mempool DeFi Intent RFQ Solver:** `POST https://ferreralfredo.com/x402/rfq` ($0.060 USDC, 100% Zero-Logs) — Bare-metal private RFQ quoting without public mempool exposure, signed with NIST FIPS 205.
- **Verifiable ERC-8004 Agent Passport:** `GET https://ferreralfredo.com/erc8004/passport/{agentId}` (Free, 100% Zero-Logs) — Queries on-chain ERC-8004 ownership (`eip155:1`), calculates 20% VIP discount eligibility, and issues a PQC-signed passport.
- **MiCA/IFRS Proof of Solvency Certificate:** `POST https://ferreralfredo.com/x402/proof-of-solvency` ($0.50 USDC, 100% Zero-Logs) — Queries live ETH & USDC treasury balances on Ethereum Mainnet, builds a verifiable Merkle root, and seals a NIST FIPS 205 `SLH-DSA` solvency certificate.
- **Pending-Block MEV Sandwich Shield Simulator:** `POST https://ferreralfredo.com/x402/mev-shield-sim` ($0.055 USDC, 100% Zero-Logs) — Analyzes current Nethermind baseFee and pending-block sandwich risk, returning optimal priority fees and private routing with PQC signature.
- **Pre-Sign EIP-712 / Permit2 Off-Chain Signature Auditor:** `POST https://ferreralfredo.com/x402/sig-auditor` ($0.035 USDC, 100% Zero-Logs) — Audits off-chain typed data signatures for unlimited allowances or phishing before signing, sealed with NIST FIPS 205.
- **Custody & Legal Validity Notice:** NIST FIPS 205 certificates remain mathematically verifiable indefinitely once downloaded by the client. Under strict EU GDPR Zero-Logs compliance, server retains ZERO copies upon HTTP/dual-email delivery (Single-Shot Ephemeral Issuance); client must save the signed JSON immediately or re-purchase.


## Pricing & VAT Policy
- All listed USDC/EUR prices across the entire catalog and web checkout are NET amounts (excl. VAT). Spanish clients (and autonomous agents connecting from ES without valid EU VIES VAT ID) and EU B2C consumers are billed +21% Spanish VAT; EU B2B clients with valid VIES VAT ID (Reverse Charge) and Non-EU clients/agents are billed at 0% VAT (Art. 69, 70 & 84 Ley 37/1992).

## Latest x402 v2 Tools (90 Total Active · Net USDC Prices excl. VAT)
- `POST /x402/ai-decision-receipt` (`0.25 USDC` net): EU AI Act Art. 12 & 58 Autonomous Agent Decision Receipt with Dual Post-Quantum Seal (NIST FIPS 204 ML-DSA-65 + FIPS 205 SLH-DSA-128s) & 0s Zero-Logs.
- `POST /x402/proof-of-solvency-pqc` (`150.00 USDC` net): Institutional On-Chain Proof of Reserves & Solvency Certificate verified at exact block height with Dual Post-Quantum Seal (NIST FIPS 204 + FIPS 205).
- `POST /x402/asset-transfers` (`0.030 USDC` net): Standard EVM Asset Transfers History API (ERC-20 incoming/outgoing transfer logs across ETH, Base, Arbitrum, Optimism & Polygon).
- `POST /x402/erc4337-userop-sim` (`0.035 USDC` net): ERC-4337 Account Abstraction UserOperation Simulator & Paymaster Safety Auditor (EntryPoint v0.6/v0.7 for Smart Wallets & AI Agents).
- `POST /x402/fast-tx-broadcast` (`0.040 USDC` net): Low-Latency Bare-Metal Priority Transaction Broadcast (Bare-Metal Direct P2P Priority Routing) with 0s Zero-Logs.
- `POST /x402/decoded-tx-explain` (`0.025 USDC` net): Enriched EVM Data API: AI-Readable EVM Transaction Decoder (Status, Gas Used, Value, Method Selector & Events).

## Dual-PQC Ecosystem APIs (90 Total Active · Net USDC Prices excl. VAT)
- `POST /x402/wallet-profiler` (`0.025 USDC` net): Instant Bare-Metal EVM Wallet Profiler + Dual Post-Quantum Seal (NIST FIPS 204 + FIPS 205).
- `POST /x402/pool-price-quote` (`0.020 USDC` net): Direct Onchain DEX Pool State Oracle + Dual Post-Quantum Seal (NIST FIPS 204 + FIPS 205).
- `POST /x402/vat-compliance-check` (`0.050 USDC` net): Automated EU VAT & VIES Reverse-Charge Engine + Dual Post-Quantum Seal.
- `POST /x402/private-ai-oracle` (`0.150 USDC` net): Zero-Logs Bare-Metal GPU Inference + Dual Post-Quantum Seal (NIST FIPS 204 + FIPS 205).

## Intellectual Property & Open Standards Notice
- Proprietary Software & Brand: Ferrer RPC Cloud and Meimei AI (ERC-8004 #57752) are proprietary services operated from Barcelona, Spain (EU).
- Open Standards: NIST FIPS 204 (ML-DSA-65), NIST FIPS 205 (SLH-DSA-128s), x402, EIP-3009, ERC-4337, ERC-8004, MCP and JSON-RPC are implemented under open/royalty-free specifications.
- Non-Affiliation: Any third-party protocol names referenced for technical interoperability belong to their respective owners and imply no affiliation.

- `POST /x402/pqc-a4-certificate` (`195.00 USDC` net): Printable DIN A4 Post-Quantum Integrity & Timestamp Certificate (NIST FIPS 204 + 205 + RFC 3161 TSA) with 0s Zero-Logs.
## Newest x402 v2 Tools (#74-#83 · Base USDC eip155:8453)
- `POST /x402/build-swap-tx` (`0.025 USDC` net): Non-custodial Uniswap/DEX swap transaction builder with calldata & slippage protection.
- `POST /x402/dex-quote` (`0.020 USDC` net): Real-time on-chain DEX spot price & output estimation.
- `POST /x402/llm-infer` (`0.025 USDC` net): Sovereign Zero-Logs bare-metal LLM inference (`qwen3:8b`).
- `POST /x402/address-profile` (`0.025 USDC` net): Complete EVM address profiling (EOA/Contract, ETH & ERC-20 balances, nonce).
- `POST /x402/aml-screen` (`0.035 USDC` net): Real-time OFAC SDN sanctions & wallet risk scoring.
- `POST /x402/x402-auditor` (`0.150 USDC` net): Automated x402 v2 endpoint & PAYMENT-REQUIRED compliance auditor.
- `POST /x402/cross-chain-arb` (`0.350 USDC` net): Multi-chain DEX spread & arbitrage scanner.
- `POST /x402/due-diligence` (`0.950 USDC` net): Institutional token & contract due diligence report.
- `POST /x402/webhook-30d` (`25.00 USDC` net): 30-day dedicated on-chain event webhook subscription.
- `POST /x402/agent-cluster` (`99.00 USDC` net): Multi-agent autonomous execution cluster quota.

## PQC Certification Portal & Revolut USDC Verification
- Portal URL (11 Languages: es, en, ca, de, fr, pt, ru, sv, ja, ko, th): https://ferreralfredo.com/ai/certify

- Revolut App / Base USDC Direct Verification: `POST /ai/verify-revolut-a4` (Treasury `0x7aFC67828b64021F4cfCd2f64e14d828c6659d84`, Base ChainID `8453`).

## Certificado PQC · NIST FIPS 204+205 Catalog (eIDAS Art. 25 / UNCITRAL · 0s Zero-Logs)
- **Tipo 01 (`/x402/pqc-a4-certificate` · 195.00 USDC):** File Integrity & IP Timestamp Attestation.
- **Tipo 02 (`/x402/pqc-cert-t02` · 69.00 USDC):** Live Domain & TLS Quantum Readiness Audit.
- **Tipo 03 (`/x402/pqc-cert-t03` · 29.00 USDC):** EU AI Act Decision Traceability Attestation.
- **Tipo 04 (`/x402/pqc-cert-t04` · 95.00 USDC):** Software Release & Source Code Seal.
- **Tipo 05 (`/x402/pqc-cert-t05` · 89.00 USDC):** Zero-Logs Web Forensic Snapshot.

- **Zero-Logs ML-KEM-768 Browser Vault (`/ai/pqc-vault | /ai/pqc-will (Shamir 2-of-3 Post-Quantum Digital Will)` · Free Client-Side Encryption + `49.00 / 95.00 / 195.00 USDC` DIN A4 Seal via `/x402/pqc-cert-t06`, `t06m`, `t06l`):** NIST FIPS 203 + AES-256-GCM up to 500 MB with 0s Zero-Logs.

## Specialized MCP Sub-Connectors & Argument-Based Settlement (MCP 2025-03-26)
- **Domain-Specific MCP Endpoints (90 Tools Split Across 4 Connectors):**
  - `https://ferreralfredo.com` (90 endpoints: Multi-Chain JSON-RPC, EIP-1559 Gas Oracle, Spot/Pool Quotes, ENS, Event Logs, Storage, ABI & Prepaid Quotas)
  - `https://ferreralfredo.com/mcp/defi` (90 endpoints: Uniswap V3 DEX Quote, Build Swap TX, Private Anti-MEV Broadcast, Whale Dark Exec, RFQ, Escrow & Cross-Chain Arb)
  - `https://ferreralfredo.com/mcp/security` (90 endpoints: Pre-Sign Sentinel, Call Trace, EIP-712 Sig Auditor, OFAC/KYT AML, GPU Bytecode Audit, Air-Gapped Python Labs & Zero-Logs AI)
  - `https://ferreralfredo.com/mcp/pqc` (90 endpoints: NIST FIPS 204+205 Dual Seals, EU AI Act Receipts, HTTPS Notary, Proof of Solvency, DAC8/MiCA Tax & VAT Compliance)
- **Argument-Based x402 Payment (`tools/call`):** In addition to HTTP headers (`PAYMENT-SIGNATURE`, `X-Payment`, `X-X402-Pass`, `X-Payment-Network`), all 90 MCP schemas enforce `additionalProperties: false` while accepting optional `tx_hash`, `x402_pass`, and `payment_network` (`base`|`polygon`|`monad`) inside `params.arguments`. Unpaid or invalid calls return JSON-RPC HTTP `200` with `"isError": true` and the `x402Version: 2` invoice.
