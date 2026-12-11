import json, x402_gateway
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
]
MCP_TOOLS = [{"name":n,"svc":s,"net":c,"description":d,"inputSchema":SCH} for n,s,c,d in RAW]
TOOL_MAP = {t["name"]:t for t in MCP_TOOLS}
def handle_rpc(body, headers, exec_fn):
    rid, method, params = body.get("id"), body.get("method",""), body.get("params") or {}
    if method == "initialize": return 200, {"jsonrpc":"2.0","id":rid,"result":{"protocolVersion":"2024-11-05","capabilities":{"tools":{"listChanged":False}},"serverInfo":{"name":"ferrer-rpc-cloud-mcp","version":"2.0.0"}}}
    if method in ("notifications/initialized","ping"): return 200, {"jsonrpc":"2.0","id":rid,"result":{}}
    if method == "tools/list": return 200, {"jsonrpc":"2.0","id":rid,"result":{"tools":[{"name":t["name"],"description":t["description"],"inputSchema":t["inputSchema"]} for t in MCP_TOOLS]}}
    if method != "tools/call": return 200, {"jsonrpc":"2.0","id":rid,"error":{"code":-32601,"message":f"Method not found: {method}"}}
    tname, args = params.get("name",""), params.get("arguments") or {}
    if tname not in TOOL_MAP: return 200, {"jsonrpc":"2.0","id":rid,"error":{"code":-32602,"message":f"Unknown tool: {tname}"}}
    meta = TOOL_MAP[tname]; svc = meta["svc"]; payload = {**args,"network":args.get("network") or meta["net"]}
    ptok = headers.get("X-X402-Pass") or args.get("x402_pass","")
    if ptok:
        okp, msgp, rem = x402_gateway.consume_pass(ptok, x402_gateway.SERVICES[svc]["units"])
        if not okp: return 402, {**x402_gateway.build_402(svc, resource_path="/mcp"), "detail":msgp}
        return 200, {"jsonrpc":"2.0","id":rid,"result":{"content":[{"type":"text","text":json.dumps(exec_fn(svc,str(args.get("chain","base")).lower(),payload,ptok,{"scheme":"x402-pass","pass_remaining":rem}),ensure_ascii=False)}]}}
    txh = headers.get("PAYMENT-SIGNATURE") or headers.get("X-Payment") or headers.get("X-Payment-Tx") or args.get("tx_hash","")
    if not txh: return 402, x402_gateway.build_402(svc, resource_path="/mcp")
    chain, pnet = str(args.get("chain","base")).lower(), headers.get("X-Payment-Network") or args.get("payment_network","base")
    ok, msg, ev = x402_gateway.verify_and_record(txh, svc, chain, {"pay_net":pnet})
    if not ok: r402 = x402_gateway.build_402(svc, resource_path="/mcp"); r402["detail"] = msg; return 402, r402
    try: return 200, {"jsonrpc":"2.0","id":rid,"result":{"content":[{"type":"text","text":json.dumps(exec_fn(svc,chain,payload,txh,ev),ensure_ascii=False)}]}}
    except Exception as ex: x402_gateway.rollback_tx(ev.get("tx_hash") or txh); return 502, {"jsonrpc":"2.0","id":rid,"error":{"code":-32000,"message":str(ex)}}
