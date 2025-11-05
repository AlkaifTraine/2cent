import json, os, sys
def load(path):
    if not os.path.exists(path): return []
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]
def main():
    logdir = os.getenv('LOG_DIR','logs')
    sandbox = sys.argv[1] if len(sys.argv)>1 else os.path.join(logdir,'fills.log')
    replay = sys.argv[2] if len(sys.argv)>2 else os.path.join(logdir,'replay_fills.log')
    s = load(sandbox); r = load(replay)
    s_pnl = sum([x.get('fill_price',0)*x.get('qty',0) for x in s])
    r_pnl = sum([x.get('fill_price',0)*x.get('qty',0) for x in r])
    out = {'portfolio_pnl': {'sandbox_pnl': round(s_pnl,2), 'backtest_pnl': round(r_pnl,2), 'pnl_match': 'PASS' if abs(s_pnl-r_pnl)<1e-6 else 'FAIL'}, 'alphas': {}}
    with open(os.path.join(logdir,'results.json'),'w') as f:
        json.dump(out,f,indent=2)
    print('Wrote', os.path.join(logdir,'results.json'))
if __name__=='__main__': main()
