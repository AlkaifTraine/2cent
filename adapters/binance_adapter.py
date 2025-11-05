import os,ccxt
class BinanceAdapter:
    def __init__(self,api_key=None,api_secret=None,testnet=True):
        api_key=api_key or os.getenv('BINANCE_API_KEY'); api_secret=api_secret or os.getenv('BINANCE_API_SECRET')
        cfg={'enableRateLimit':True}
        self.exchange=ccxt.binance(cfg)
        if api_key and api_secret: self.exchange.apiKey=api_key; self.exchange.secret=api_secret
        try: self.exchange.set_sandbox_mode(testnet)
        except Exception: pass
    def fetch_ticker(self,symbol): return self.exchange.fetch_ticker(symbol)
    def fetch_order_book(self,symbol,limit=100): return self.exchange.fetch_order_book(symbol,limit=limit)
    def create_market_order(self,symbol,side,amount): return self.exchange.create_order(symbol,'market',side.lower(),amount)
