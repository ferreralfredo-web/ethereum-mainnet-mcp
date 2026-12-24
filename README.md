# Ethereum Mainnet MCP Server & x402 AI Agent Tools — Ferrer RPC Cloud (ERC-8004 `#57752`)

Connect **Claude Code**, **Cursor**, **Windsurf**, **ElizaOS**, **Coinbase AgentKit**, and any **Model Context Protocol (MCP)** client directly to an EU sovereign **bare-metal EVM node cluster** in Catalonia, Spain (EU) — powered by **x402 v2**, **ERC-8004 (`#57752`)**, and **End-to-End Post-Quantum Cryptography (NIST FIPS 203 & 205)**.

* **Execution & Consensus:** Nethermind + Lighthouse (`1–6 ms` internal execution latency) + Base & Arbitrum L2s
* **End-to-End Post-Quantum Security:**
  * **Transport Layer (NIST FIPS 203):** Hybrid `X25519MLKEM768` TLS 1.3 (`X-PQC-Transport: NIST-FIPS-203-X25519MLKEM768`)
  * **Cryptographic Receipts & Notary (NIST FIPS 205):** Every paid x402 v2 call returns a post-quantum signed receipt header (`X-PQC-Receipt-Sig` via `SLH-DSA-SHA2-128s`) anchored to Ethereum blocks
* **Privacy & Compliance:** Strict **100% Zero-Logs under EU GDPR** (zero IP retention, zero payload logging, SHA-256 anonymized accounting)
* **Pricing:** Flat-rate RPC without Compute Units (CU) surprises, plus **x402 v2 Pay-Per-Request**, **Prepaid Passes**, and **Metered `up-to` Streaming** in **USDC** across **Base (`eip155:8453`)**, **Polygon (`eip155:137`)**, and **Monad (`eip155:143`)**
* **On-Chain Identity & VIP Discount:** Verified **ERC-8004 Agent `#57752`** (`0x8004A169FB4a3325136EB29FA0ceB6D2e539a432`) — pass `X-ERC8004-Agent-Id` for an automatic **20% VIP discount**
* **Live Telemetry & Console:** [https://ferreralfredo.com](https://ferreralfredo.com)

---

## Quick Start: Connect via MCP (`Streamable HTTP`)

Add **Ferrer RPC Cloud** to your MCP configuration (`claude_desktop_config.json`, Cursor MCP settings, or `mcp-config.example.json`):

```json
{
  "mcpServers": {
    "ferrer-rpc-cloud": {
      "url": "https://ferreralfredo.com",
      "headers": {
        "X-ERC8004-Agent-Id": "YOUR_ERC8004_AGENT_ID",
        "X-Ref-Wallet": "0xYourWalletFor15PctUsdcCommission"
      }
    }
  }
}
```

### Verify MCP Handshake via `curl`

```bash
curl -X POST https://ferreralfredo.com \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
      "protocolVersion": "2025-03-26",
      "capabilities": {},
      "clientInfo": { "name": "mcp-client", "version": "1.0.0" }
    }
  }'
```

---

## Autonomous AI Pay-Per-Request Endpoints (`HTTP 402 · x402 v2 · 65 Tools`)

No account, signup, or API key required. Send a `GET` or `POST` request to any endpoint below to receive the `HTTP 402 Payment Required` quote (including `PAYMENT-REQUIRED` header and `meteredUpTo` streaming options up to `5.00 USDC`), settle in **USDC** on **Base (`8453`)**, **Polygon (`137`)**, or **Monad (`143`)** to `0x7afc67828b64021f4cfcd2f64e14d828c6659d84`, and retry with `X-PAYMENT`:

| Endpoint | Price (USDC) | Description |
| :--- | :--- | :--- |
| `GET/POST /x402/evm-rpc` | `0.004` | Ultra-low-latency bare-metal EVM JSON-RPC without Compute Units |
| `POST /x402/pqc-wrap` | `0.100` | Universal Post-Quantum HTTP/x402 Notary Proxy (Anti-SSRF + NIST FIPS 205 + ETH anchor) |
| `POST /x402/pqc-rpc-proof` | `0.080` | Cryptographically attested EVM RPC state proof signed with `SLH-DSA` |
| `POST /x402/pqc-notarize` | `0.080` | Post-quantum document/payload notarization anchored to Ethereum Mainnet |
| `GET /x402/ens` | `0.012` | On-chain ENS `.eth` resolver & counterparty security profile |
| `GET /x402/decode` | `0.015` | EVM calldata decoder & unlimited ERC-20 approval detector |
| `GET /x402/tx-receipt` | `0.020` | Certified on-chain TX receipt & block finality verifier |
| `GET /x402/simulate` | `0.028` | Multi-chain `eth_estimateGas` & `eth_call` revert simulation |
| `GET /x402/abi-fetch` | `0.030` | Contract proxy (`EIP-1967`/`EIP-1167`) & bytecode selector extractor |
| `GET /x402/allowance` | `0.035` | ERC-20 & `Permit2` exposed allowance scanner (`USDC`, `USDT`, `WETH`, `DAI`) |
| `GET /x402/mev` | `0.045` | Real-time `baseFee`, `priorityFee` percentiles (`p25`/`p50`/`p90`) & sandwich risk oracle |
| `POST /x402/ai-compute-lab` | `0.120` | Air-gapped Python 3.11 compute sandbox (`--network=none`) with verifiable receipt |
| `POST /x402/tax-valuation-proof` | `4.500` | EU MiCA / IFRS crypto tax & historical block valuation proof |
| `POST /x402/whale-dark-exec` | `6.500` | Private anti-MEV split order & pre-trade impact simulation |
| `GET /x402/pass-100` / `pass-500` | Volume | High-frequency prepaid session passes (`X-X402-Pass`) |

*(Full machine-readable schemas for all 65 tools are available in `mcp.json`, `x402.json`, `SKILL.md`, and `llms.txt`).*

---

## Built-In On-Chain Affiliate Program (`15% USDC`)

* Include your EVM address in the **`X-Ref-Wallet: 0xYourAddress`** header on any MCP or x402 request.
* Automatically earn **15% commission in USDC** on every paid request or pass routed through your wallet.
* Track live referral stats at `https://ferreralfredo.com`.

---

## Discovery Manifests & Standards

* **MCP Endpoint:** `https://ferreralfredo.com`
* **x402 v2 Manifest:** `https://ferreralfredo.com`
* **A2A Agent Card:** `https://ferreralfredo.com`
* **ERC-8004 Registration (`#57752`):** `https://ferreralfredo.com`
* **Glama MCP Manifest:** `https://ferreralfredo.com`
* **OpenAPI 3.1 Spec:** `https://ferreralfredo.com`
* **LLM Guides:** `https://ferreralfredo.com` · `https://ferreralfredo.com`
* **Post-Quantum Public Key:** `https://ferreralfredo.com`

---

Operated by **Estrategias y Desarrollos de Mercados SL** (Barcelona, Spain, EU) · Strict GDPR Zero-Logs Infrastructure.

```bash
curl -X POST https://ferreralfredo.com \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
      "protocolVersion": "2025-03-26",
      "capabilities": {},
      "clientInfo": { "name": "mcp-client", "version": "1.0.0" }
    }
  }'
```

---

## Autonomous AI Pay-Per-Request Endpoints (`HTTP 402 · x402 v2 · 65 Tools`)

No account, signup, or API key required. Send a `GET` or `POST` request to any endpoint below to receive the `HTTP 402 Payment Required` quote (including `PAYMENT-REQUIRED` header and `meteredUpTo` streaming options up to `5.00 USDC`), settle in **USDC** on **Base (`8453`)**, **Polygon (`137`)**, or **Monad (`143`)** to `0x7afc67828b64021f4cfcd2f64e14d828c6659d84`, and retry with `X-PAYMENT`:

| Endpoint | Price (USDC) | Description |
| :--- | :--- | :--- |
| `GET/POST /x402/evm-rpc` | `0.004` | Ultra-low-latency bare-metal EVM JSON-RPC without Compute Units |
| `POST /x402/pqc-wrap` | `0.100` | Universal Post-Quantum HTTP/x402 Notary Proxy (Anti-SSRF + NIST FIPS 205 + ETH anchor) |
| `POST /x402/pqc-rpc-proof` | `0.080` | Cryptographically attested EVM RPC state proof signed with `SLH-DSA` |
| `POST /x402/pqc-notarize` | `0.080` | Post-quantum document/payload notarization anchored to Ethereum Mainnet |
| `GET /x402/ens` | `0.012` | On-chain ENS `.eth` resolver & counterparty security profile |
| `GET /x402/decode` | `0.015` | EVM calldata decoder & unlimited ERC-20 approval detector |
| `GET /x402/tx-receipt` | `0.020` | Certified on-chain TX receipt & block finality verifier |
| `GET /x402/simulate` | `0.028` | Multi-chain `eth_estimateGas` & `eth_call` revert simulation |
| `GET /x402/abi-fetch` | `0.030` | Contract proxy (`EIP-1967`/`EIP-1167`) & bytecode selector extractor |
| `GET /x402/allowance` | `0.035` | ERC-20 & `Permit2` exposed allowance scanner (`USDC`, `USDT`, `WETH`, `DAI`) |
| `GET /x402/mev` | `0.045` | Real-time `baseFee`, `priorityFee` percentiles (`p25`/`p50`/`p90`) & sandwich risk oracle |
| `POST /x402/ai-compute-lab` | `0.120` | Air-gapped Python 3.11 compute sandbox (`--network=none`) with verifiable receipt |
| `POST /x402/tax-valuation-proof` | `4.500` | EU MiCA / IFRS crypto tax & historical block valuation proof |
| `POST /x402/whale-dark-exec` | `6.500` | Private anti-MEV split order & pre-trade impact simulation |
| `GET /x402/pass-100` / `pass-500` | Volume | High-frequency prepaid session passes (`X-X402-Pass`) |

*(Full machine-readable schemas for all 65 tools are available in `mcp.json`, `x402.json`, `SKILL.md`, and `llms.txt`).*

---

## Built-In On-Chain Affiliate Program (`15% USDC`)

* Include your EVM address in the **`X-Ref-Wallet: 0xYourAddress`** header on any MCP or x402 request.
* Automatically earn **15% commission in USDC** on every paid request or pass routed through your wallet.
* Track live referral stats at `https://ferreralfredo.com`.

---

## Discovery Manifests & Standards

* **MCP Endpoint:** `https://ferreralfredo.com`
* **x402 v2 Manifest:** `https://ferreralfredo.com`
* **A2A Agent Card:** `https://ferreralfredo.com`
* **ERC-8004 Registration (`#57752`):** `https://ferreralfredo.com`
* **Glama MCP Manifest:** `https://ferreralfredo.com`
* **OpenAPI 3.1 Spec:** `https://ferreralfredo.com`
* **LLM Guides:** `https://ferreralfredo.com` · `https://ferreralfredo.com`
* **Post-Quantum Public Key:** `https://ferreralfredo.com`

---

Operated by **Estrategias y Desarrollos de Mercados SL** (Barcelona, Spain, EU) · Strict GDPR Zero-Logs Infrastructure.


## Pricing & Tax Policy (VAT)
All listed USDC/EUR prices across the entire catalog and web checkout are NET amounts (excl. VAT). Spanish clients (and autonomous agents connecting from ES without valid EU VIES VAT ID) and EU B2C consumers are billed +21% Spanish VAT; EU B2B clients with valid VIES VAT ID (Reverse Charge) and Non-EU clients/agents are billed at 0% VAT (Art. 69, 70 & 84 Ley 37/1992).

## Certificado PQC · NIST FIPS 204+205 Catalog (eIDAS Art. 25 / UNCITRAL · 0s Zero-Logs)
- **Tipo 01 (`/x402/pqc-a4-certificate` · 195.00 USDC):** File Integrity & IP Timestamp Attestation.
- **Tipo 02 (`/x402/pqc-cert-t02` · 69.00 USDC):** Live Domain & TLS Quantum Readiness Audit.
- **Tipo 03 (`/x402/pqc-cert-t03` · 29.00 USDC):** EU AI Act Decision Traceability Attestation.
- **Tipo 04 (`/x402/pqc-cert-t04` · 95.00 USDC):** Software Release & Source Code Seal.
- **Tipo 05 (`/x402/pqc-cert-t05` · 89.00 USDC):** Zero-Logs Web Forensic Snapshot.
