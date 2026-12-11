"""
TradingStocks.ai MCP Server (Model Context Protocol)
Exposes live T+0 EOD Nasdaq-100 macro regime telemetry from https://tradingstocks.ai/v1/ndx/regime.json
to Claude Desktop, Cursor, Windsurf, and custom AI agents.

Requires:
  pip install mcp httpx
  export TRADINGSTOCKS_API_KEY="ts_live_..."
"""

import os
import json
import httpx
from mcp.server.fastmcp import FastMCP

API_URL = os.getenv("TRADINGSTOCKS_API_URL", "https://tradingstocks.ai/v1/ndx/regime.json")
API_KEY = os.getenv("TRADINGSTOCKS_API_KEY", "")

mcp = FastMCP("tradingstocks")


def _fetch_regime() -> dict:
    if not API_KEY:
        raise RuntimeError(
            "TRADINGSTOCKS_API_KEY environment variable is not set. "
            "Get your Bearer key at https://tradingstocks.ai/account"
        )
    resp = httpx.get(
        API_URL,
        headers={"Authorization": f"Bearer {API_KEY}", "Accept": "application/json"},
        timeout=15.0,
    )
    resp.raise_for_status()
    return resp.json()


@mcp.tool()
def get_ndx_regime() -> str:
    """
    Fetch the latest T+0 end-of-day NASDAQ-100 (^NDX) macro regime telemetry
    from TradingStocks.ai (Flagship v11.1): throttle state (NORMAL / NEUTRAL / DEFENSIVE),
    macro_risk_score (0-100), regime_state, reset_gates_armed, and cross-asset factor states.
    """
    data = _fetch_regime()
    return json.dumps(data, indent=2)


@mcp.tool()
def check_risk_off_gate() -> str:
    """
    Return a concise risk-off gate summary for portfolio / factor scripts and AI agents:
    whether the NASDAQ-100 macro regime is currently DEFENSIVE, the current throttle state,
    macro risk score, and reset gate count. Informational telemetry only; not financial advice.
    """
    d = _fetch_regime()
    throttle = str(d.get("throttle", "UNKNOWN")).upper()
    is_defensive = throttle == "DEFENSIVE"
    out = {
        "as_of": d.get("as_of"),
        "benchmark": d.get("benchmark", "NDX"),
        "throttle": throttle,
        "is_defensive": is_defensive,
        "macro_risk_score": d.get("macro_risk_score"),
        "regime_state": d.get("regime_state"),
        "reset_gates_armed": d.get("reset_gates_armed"),
        "reset_gates_total": d.get("reset_gates_total"),
        "disclaimer": d.get("disclaimer"),
    }
    return json.dumps(out, indent=2)


if __name__ == "__main__":
    mcp.run()
