class AlphaRotation:
    def __init__(self, universe):
        self.universe = universe
        self.latest_prices = {}

    def rebalance(self, market_prices, send_signal):
        if not market_prices:
            return
        best = max(market_prices.items(), key=lambda x: x[1])[0]
        for s in self.universe:
            if s == best:
                send_signal({
                    'timestamp': 'now',
                    'symbol': s,
                    'signal': 'LONG',
                    'size': 1,
                    'alpha': 'alpha_rotation'
                })
            else:
                send_signal({
                    'timestamp': 'now',
                    'symbol': s,
                    'signal': 'EXIT',
                    'size': 1,
                    'alpha': 'alpha_rotation'
                })

    def on_market(self, ev, send_signal):
        price = ev.data.get('price')
        if price is None:
            return
        self.latest_prices[ev.symbol] = price
        self.rebalance(self.latest_prices, send_signal)
