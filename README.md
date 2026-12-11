# `tradingstocks-mcp` — Macro Regime Filter MCP Server

Plug **TradingStocks.ai (Flagship v11.1)** end-of-day NASDAQ-100 macro regime telemetry directly into **Claude Desktop, Cursor, Windsurf, or any MCP-compatible AI agent**.

## Why Plug a Regime Filter Into Your Strategy?
From our causal Nasdaq-100 factor research ([tradingstocks.ai/research](https://tradingstocks.ai/research)):

| Basic Nasdaq-100 Factor (Top-10) | 2026 YTD (Raw → **+ v11.1**) | 2026 Max DD | 2022 Bear |
|---|---:|---:|---:|
| **3-Month Momentum** | `+20.9%` → **`+66.0%`** | `-33.5%` → **`-18.4%`** | `-3.3%` → **`+22.9%`** |
| **High-Beta Leaders** | `-1.0%` → **`+56.8%`** | `-48.0%` → **`-19.7%`** | `-47.2%` → **`+0.5%`** |
| **20D Mean Reversion** | `-25.2%` → **`+1.2%`** | `-31.0%` → **`-11.6%`** | `-17.2%` → **`+13.8%`** |
| **Risk-Adj 3M Momentum** | `-1.5%` → **`+18.0%`** | `-31.6%` → **`-14.5%`** | `-2.8%` → **`+20.0%`** |

## Quick Setup
1. Subscribe at [tradingstocks.ai/pricing](https://tradingstocks.ai/pricing) to get your personal `ts_live_...` Bearer API key.
2. Install dependencies:
   ```bash
   pip install mcp httpx
   ```
3. Add to your `claude_desktop_config.json` or `.cursor/mcp.json`:
   ```json
   {
     "mcpServers": {
       "tradingstocks": {
         "command": "python3",
         "args": ["/path/to/tradingstocks_mcp/server.py"],
         "env": {
           "TRADINGSTOCKS_API_KEY": "ts_live_YOUR_KEY_HERE"
         }
       }
     }
   }
   ```

## Tools Exposed
- `get_ndx_regime()` — Full T+0 EOD Nasdaq-100 macro regime JSON (`throttle`, `macro_risk_score`, `regime_state`, `reset_gates_armed`, `factors`).
- `check_risk_off_gate()` — Compact risk-off gate check (`is_defensive`, `throttle`, `macro_risk_score`).

*Informational quantitative telemetry only — not financial advice.*
