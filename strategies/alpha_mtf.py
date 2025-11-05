import collections

class AlphaMTF:
    def __init__(self, short=5, long=20):
        self.short = short
        self.long = long
        self.prices = collections.deque(maxlen=long)

    def on_market(self, ev, send_signal):
        p = ev.data.get('price')
        self.prices.append(p)

        if len(self.prices) < self.long:
            return

        arr = list(self.prices)
        sma_short = sum(arr[-self.short:]) / self.short
        sma_long = sum(arr) / self.long

        if sma_short > sma_long:
            send_signal({
                'timestamp': ev.timestamp,
                'symbol': ev.symbol,
                'signal': 'LONG',
                'size': 1,
                'alpha': 'alpha_mtf'
            })
        elif sma_short < sma_long:
            send_signal({
                'timestamp': ev.timestamp,
                'symbol': ev.symbol,
                'signal': 'SHORT',
                'size': 1,
                'alpha': 'alpha_mtf'
            })
