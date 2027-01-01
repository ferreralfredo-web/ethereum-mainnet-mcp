import json, x402_gateway
from mcp_filters import MCP_ROUTE_TOOLS
SCH = {"type":"object","properties":{"method":{"type":"string"},"params":{"type":"array"},"prompt":{"type":"string"},"raw_tx":{"type":"string"},"to":{"type":"string"},"data":{"type":"string"},"address":{"type":"string"},"pair":{"type":"string"}}}
RAW = [
 ("eth_rpc","evm-rpc","ethereum","Ethereum Mainnet JSON-RPC (0.004 USDC)"),
 ("arb_rpc","evm-rpc","arbitrum","Arbitrum One JSON-RPC (0.004 USDC)"),
 ("base_rpc","evm-rpc","base","Base Mainnet JSON-RPC (0.004 USDC)"),
 ("op_rpc","evm-rpc","optimism","Optimism JSON-RPC (0.004 USDC)"),
 ("pol_rpc","evm-rpc","polygon","Polygon PoS JSON-RPC (0.004 USDC)"),
 ("ai_chat_zero_logs","llm-infer","ethereum","Zero-Logs LLM on Intel Arc GPU (0.025 USDC)"),
 ("send_private_mev_tx","private-tx","ethereum","Private Anti-MEV TX relay (0.150 USDC)"),
 ("simulate_tx_sentinel","sentinel","ethereum","Pre-sign TX simulation & drainer guardrail (0.120 USDC)"),
 ("audit_smart_contract","audit","ethereum","Smart contract GPU security audit (0.350 USDC)"),
 ("screen_aml_ofac","aml-screen","ethereum","OFAC & KYT address screening (0.035 USDC)"),
 ("get_spot_oracle_price","price-feed","ethereum","Uniswap V3 on-chain spot oracle (0.008 USDC)"),
 ("decode_tx_or_calldata","decode","ethereum","Decode EVM TX or ABI calldata (0.006 USDC)"),
    ("address_profile", "address-profile", "ethereum", "Unified Address Profile: EOA/Contract + Native & ERC20 Balances + Nonce + AML (0.025 USDC)"),
    ("build_swap_tx", "build-swap-tx", "base", "Non-Custodial Uniswap V3 Calldata & Slippage Builder ready to sign (0.025 USDC)"),
    ("verify_settlement", "verify-settlement", "base", "Atomic Agent-to-Agent Settlement Verifier & secp256k1 ecrecover Proof (0.0666 USDC)"),
    ("guard_tx", "guard-tx", "base", "Agent TX Firewall: Dry-Run Simulation + Graduated Warnings + secp256k1 Double-Confirmation Challenge (0.025 USDC)"),
]
PAY_PROPS = {
    "tx_hash": {"type": "string", "description": "USDC transaction hash (if not sent in header)"},
    "x402_pass": {"type": "string", "description": "Prepaid x402 token (if not sent in header)"},
    "payment_network": {"type": "string", "default": "base", "description": "Network where the payment was settled"},
}
def _enrich_tool(s):
    t = x402_gateway.build_mcp_tool(s)
    props = t.get("inputSchema", {}).get("properties", {})
    props.update(PAY_PROPS)
    return {**t, "svc": s, "net": props.get("chain", {}).get("default", "base")}
MCP_TOOLS = [_enrich_tool(s) for s in x402_gateway.SERVICES]
TOOL_MAP = {t["name"]:t for t in MCP_TOOLS}
def handle_rpc(body, headers, exec_fn):
    rid, method, params = body.get("id"), body.get("method",""), body.get("params") or {}
    if method == "initialize":
        ns = (headers.get("X-MCP-Namespace") or headers.get("x-mcp-namespace") or "").strip().lower()
        srv_name = f"ferrer-rpc-cloud-mcp-{ns}" if ns in MCP_ROUTE_TOOLS else "ferrer-rpc-cloud-mcp"
        return 200, {"jsonrpc":"2.0","id":rid,"result":{"protocolVersion":"2025-03-26","capabilities":{"tools":{"listChanged":False}},"serverInfo":{"name":srv_name,"version":"2.8.0"}}}
    if method in ("notifications/initialized","ping"): return 200, {"jsonrpc":"2.0","id":rid,"result":{}}
    if method == "tools/list":
        ns = (headers.get("X-MCP-Namespace") or headers.get("x-mcp-namespace") or "").strip().lower()
        allowed = MCP_ROUTE_TOOLS.get(ns)
        selected = [t for t in MCP_TOOLS if not allowed or t.get("svc") in allowed]
        return 200, {"jsonrpc":"2.0","id":rid,"result":{"tools":[{k:v for k,v in t.items() if k not in ("svc","net")} for t in selected]}}
    if method != "tools/call": return 200, {"jsonrpc":"2.0","id":rid,"error":{"code":-32601,"message":f"Method not found: {method}"}}
    tname, args = params.get("name",""), params.get("arguments") or {}
    if tname not in TOOL_MAP: return 200, {"jsonrpc":"2.0","id":rid,"error":{"code":-32602,"message":f"Unknown tool: {tname}"}}
    meta = TOOL_MAP[tname]; svc = meta["svc"]; payload = {**args,"network":args.get("network") or meta["net"]}
    _eid = (headers.get("X-ERC8004-Agent-Id") or headers.get("x-erc8004-agent-id") or "").strip()
    _ech = (headers.get("X-ERC8004-Chain") or headers.get("x-erc8004-chain") or "ethereum").strip()
    _refw = (headers.get("X-Ref-Wallet") or headers.get("x-ref-wallet") or "").strip()
    req_u, _, _ = x402_gateway.vip_units_for(svc, _eid, "", _ech)
    sess_tok = headers.get("X-X402-Session") or headers.get("x-x402-session") or ""
    ptok = sess_tok or headers.get("X-X402-Pass") or headers.get("x-x402-pass") or args.get("x402_pass","")
    if ptok:
        okp, msgp, rem = x402_gateway.consume_pass(ptok, req_u)
        if not okp: return 402, {**x402_gateway.build_402(svc, resource_path="/mcp", units_override=req_u), "detail":msgp}
        scheme_lbl = "up-to" if sess_tok else "x402-pass"
        return 200, {"jsonrpc":"2.0","id":rid,"result":{"content":[{"type":"text","text":json.dumps(exec_fn(svc,str(args.get("chain") or meta["net"]).lower(),payload,ptok,{"scheme":scheme_lbl,"pass_remaining":rem}),ensure_ascii=False)}]}}
    txh = headers.get("PAYMENT-SIGNATURE") or headers.get("payment-signature") or headers.get("X-Payment") or headers.get("x-payment") or headers.get("X-Payment-Tx") or args.get("tx_hash","")
    if not txh: return 402, x402_gateway.build_402(svc, resource_path="/mcp", units_override=req_u)
    chain = str(args.get("chain") or meta["net"]).lower()
    pnet = headers.get("X-Payment-Network") or headers.get("x-payment-network") or args.get("payment_network","base")
    ok, msg, ev = x402_gateway.verify_and_record(txh, svc, chain, {"pay_net":pnet, "_min_units":req_u, "erc8004_agent_id":_eid, "ref_wallet":_refw})
    if not ok: r402 = x402_gateway.build_402(svc, resource_path="/mcp"); r402["detail"] = msg; return 402, r402
    try: return 200, {"jsonrpc":"2.0","id":rid,"result":{"content":[{"type":"text","text":json.dumps(exec_fn(svc,chain,payload,txh,ev),ensure_ascii=False)}]}}
    except Exception as ex: x402_gateway.rollback_tx(ev.get("tx_hash") or txh); return 502, {"jsonrpc":"2.0","id":rid,"error":{"code":-32000,"message":str(ex)}}
