import os
import json
from collections import defaultdict
from math import isclose

LOG_DIR = os.getenv("LOG_DIR", "logs")
SANDBOX_FILLS = os.path.join(LOG_DIR, "fills.log")
REPLAY_FILLS = os.path.join(LOG_DIR, "fills_replay.log")
OUT_FILE = os.path.join(LOG_DIR, "results.json")

def load_json_lines(path):
    items = []
    if not os.path.exists(path):
        return items
    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                items.append(json.loads(line))
            except Exception:
                print("warning: failed to parse line in", path)
    return items

def pnl_from_fills(fills):
    total = 0.0
    for f in fills:
        price = f.get("fill_price") or f.get("price") or 0.0
        qty = f.get("qty") or f.get("size") or 0.0
        side = f.get("side", "BUY")
        sign = 1 if str(side).upper() == "BUY" else -1
        total += price * qty * sign
    return total

def per_alpha_stats(fills):
    stats = defaultdict(lambda: {"trades": 0, "pnl": 0.0, "symbols": set()})
    for f in fills:
        alpha = f.get("alpha")
        if not alpha:
            alpha = f.get("symbol", "UNKNOWN")
        price = f.get("fill_price") or f.get("price") or 0.0
        qty = f.get("qty") or f.get("size") or 0.0
        side = f.get("side", "BUY")
        sign = 1 if str(side).upper() == "BUY" else -1

        stats[alpha]["trades"] += 1
        stats[alpha]["pnl"] += price * qty * sign
        stats[alpha]["symbols"].add(f.get("symbol"))

    out = {}
    for alpha, v in stats.items():
        out[alpha] = {
            "trades": int(v["trades"]),
            "pnl": round(v["pnl"], 2),
            "match": "UNKNOWN",
            "analysis": ""
        }
    return out

def compare_and_write(sandbox_fills, replay_fills, out_path=OUT_FILE):
    sandbox_pnl = pnl_from_fills(sandbox_fills)
    replay_pnl = pnl_from_fills(replay_fills)
    pnl_match = "PASS" if isclose(sandbox_pnl, replay_pnl, rel_tol=1e-9, abs_tol=1e-6) else "FAIL"

    sandbox_by_alpha = per_alpha_stats(sandbox_fills)
    replay_by_alpha = per_alpha_stats(replay_fills)

    final_alphas = {}
    keys = set(list(sandbox_by_alpha.keys()) + list(replay_by_alpha.keys()))
    for k in keys:
        s = sandbox_by_alpha.get(k, {"trades":0,"pnl":0.0})
        r = replay_by_alpha.get(k, {"trades":0,"pnl":0.0})
        match = "PASS" if (s["trades"]==r["trades"] and isclose(s["pnl"], r["pnl"], rel_tol=1e-9, abs_tol=1e-6)) else "FAIL"
        final_alphas[k] = {
            "trades": s["trades"],
            "pnl": s["pnl"],
            "match": match,
            "analysis": "" if match=="PASS" else "Mismatch: sandbox vs replay differ in trades or pnl"
        }

    report = {
        "portfolio_pnl": {
            "sandbox_pnl": round(sandbox_pnl, 2),
            "backtest_pnl": round(replay_pnl, 2),
            "pnl_match": pnl_match
        },
        "alphas": final_alphas
    }

    with open(out_path, "w") as f:
        json.dump(report, f, indent=2)

    print("Wrote results ->", out_path)
    return report

if __name__ == "__main__":
    s = load_json_lines(SANDBOX_FILLS)
    r = load_json_lines(REPLAY_FILLS)
    print("Loaded fills: sandbox =", len(s), "replay =", len(r))
    report = compare_and_write(s, r)
    print(json.dumps(report, indent=2))