# Deployment scaffold (BINANCE + IBKR only). Does NOT place orders.
from dotenv import load_dotenv
import os, time
load_dotenv()
from adapters.binance_adapter import BinanceAdapter
from adapters.ibkr_adapter import IBKRAdapter
def init_binance():
    try:
        b = BinanceAdapter(); print('Binance adapter initialized.'); return b
    except Exception as e:
        print('Binance init error:', e); return None
def init_ibkr():
    try:
        ib = IBKRAdapter(); print('IBKR adapter initialized.'); return ib
    except Exception as e:
        print('IBKR init error:', e); return None
def main():
    print('Initializing (Zerodha skipped).'); binance=init_binance(); ibkr=init_ibkr()
    print('Status: Binance=', 'OK' if binance else 'NOT OK', ' IBKR=', getattr(ibkr,'connected',False) if ibkr else 'NOT OK')
    try: time.sleep(2)
    except KeyboardInterrupt: pass
if __name__=='__main__': main()
