class Portfolio:
    def __init__(self, cash=100000.0):
        self.positions = {}   # symbol -> size
        self.cash = cash
        self.trades = []

    def update_fill(self, fill):
        sym = fill['symbol']
        size = fill['qty'] if fill['side'].upper() == 'BUY' else -fill['qty']
        self.positions[sym] = self.positions.get(sym, 0) + size
        self.trades.append(fill)

    def total_pnl(self, market_prices):
        pos_pnl = 0.0
        for s, size in self.positions.items():
            pos_pnl += size * market_prices.get(s, 0.0)
        return self.cash + pos_pnl
