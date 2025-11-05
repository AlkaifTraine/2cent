import collections

class AlphaBreakout:
    def __init__(self, lookback=20):
        self.lookback = lookback
        self.prices = collections.deque(maxlen=lookback)

    def on_market(self, ev, send_signal):
        p = ev.data.get('price')
        self.prices.append(p)

        if len(self.prices) < self.lookback:
            return

        high = max(self.prices)
        low = min(self.prices)

        if p >= high:
            send_signal({
                'timestamp': ev.timestamp,
                'symbol': ev.symbol,
                'signal': 'LONG',
                'size': 1,
                'alpha': 'alpha_breakout'
            })
        elif p <= low:
            send_signal({
                'timestamp': ev.timestamp,
                'symbol': ev.symbol,
                'signal': 'SHORT',
                'size': 1,
                'alpha': 'alpha_breakout'
            })
