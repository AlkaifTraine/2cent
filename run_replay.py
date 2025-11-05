# run_replay.py
import asyncio, sys, argparse
from engine.engine import Engine
from core.logger import Logger
from strategies.alpha_mtf import AlphaMTF
from strategies.alpha_breakout import AlphaBreakout
from strategies.alpha_pairs import AlphaPairs
from strategies.alpha_rotation import AlphaRotation
from strategies.alpha_orderbook import AlphaOrderbook

async def main(csv, mode):
    # mode: 'sandbox' -> writes fills.log ; 'replay' -> writes fills_replay.log
    suffix = '' if mode == 'sandbox' else 'replay'
    logger = Logger(outdir='logs', suffix=suffix)

    # aggressive params so small sample_data triggers signals
    alphas = [
        AlphaPairs(lookback=3, z_thresh=0.5),
        AlphaBreakout(lookback=3),
        AlphaMTF(short=2, long=3),
        AlphaRotation(['BTC/USDT','AAPL']),
        AlphaOrderbook()
    ]
    eng = Engine(strategies=alphas, logger=logger)
    await eng.replay(csv, speed=1000.0)
    print(f'Replay finished in mode={mode}. Check logs/ for outputs.')

if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('csv', nargs='?', default='sample_data/market.csv')
    p.add_argument('--mode', choices=['sandbox','replay'], default='replay', help='Run mode: sandbox or replay')
    args = p.parse_args()
    asyncio.run(main(args.csv, args.mode))
