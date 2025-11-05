class AlphaOrderbook:
    def __init__(self, threshold=1.2):
        self.threshold = threshold

    def on_book(self, book, send_signal):
        bids = book.get('bids', 1)
        asks = book.get('asks', 1)
        if asks == 0:
            return
        ratio = bids / asks
        if ratio > self.threshold:
            send_signal({
                'timestamp': book.get('timestamp'),
                'symbol': book.get('symbol'),
                'signal': 'LONG',
                'size': 0.1,
                'alpha': 'alpha_orderbook'
            })
        elif ratio < (1 / self.threshold):
            send_signal({
                'timestamp': book.get('timestamp'),
                'symbol': book.get('symbol'),
                'signal': 'SHORT',
                'size': 0.1,
                'alpha': 'alpha_orderbook'
            })

    def on_market(self, ev, send_signal):
        price = ev.data.get('price')
        if price is None:
            return
        book = {
            'timestamp': ev.timestamp,
            'symbol': ev.symbol,
            'bids': price * 1.0,
            'asks': price * 1.0
        }
        self.on_book(book, send_signal)
