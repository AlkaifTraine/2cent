# engine/engine.py
import asyncio
from core.data_handler import DataHandler
from core.execution import ExecutionHandler
from core.portfolio import Portfolio
from core.logger import Logger

class Engine:
    def __init__(self, strategies, execution=None, portfolio=None, logger=None):
        self.data = DataHandler()
        self.execution = execution or ExecutionHandler(logger=logger)
        self.portfolio = portfolio or Portfolio()
        self.logger = logger or Logger()
        self.strategies = strategies

        # keep latest market prices for each symbol
        self.latest_prices = {}

        # subscribe engine to market events
        self.data.subscribe(self._on_market_event)

    def _on_market_event(self, ev):
        # update latest price cache
        price = ev.data.get('price')
        if price is not None:
            self.latest_prices[ev.symbol] = price

        # log raw market event for replication
        try:
            if self.logger:
                self.logger.log_market({'timestamp': ev.timestamp, 'symbol': ev.symbol, 'price': price, 'volume': ev.data.get('volume', '')})
        except Exception:
            pass

        # publish to strategies
        for strat in self.strategies:
            try:
                strat.on_market(ev, self._on_signal)
            except Exception as e:
                print("cb error", repr(e))

    def _on_signal(self, sig):
        # log the signal JSON
        try:
            if self.logger:
                self.logger.log_signal(sig)
        except Exception:
            pass

        order = {
            'timestamp': sig.get('timestamp'),
            'symbol': sig.get('symbol'),
            'side': 'BUY' if sig.get('signal') == 'LONG' else 'SELL',
            'size': sig.get('size'),
            'alpha': sig.get('alpha', None)
        }

        # use last known market price for this symbol
        market_price = self.latest_prices.get(order['symbol'], 0.0)
        fill = self.execution.execute_order(order, market_price)
        self.portfolio.update_fill(fill)

    async def replay(self, csv_path, speed=0.0):
        # replay_from_csv expects CSV with timestamp,symbol,price,volume columns
        await self.data.replay_from_csv(csv_path, speed=speed)
