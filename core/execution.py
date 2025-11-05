import uuid

class ExecutionHandler:
    def __init__(self, logger=None):
        self.logger = logger

    def execute_order(self, order, market_price):
        fill = {
            'timestamp': order.get('timestamp'),
            'symbol': order.get('symbol'),
            'side': order.get('side'),
            'qty': order.get('size', order.get('qty', 0)),
            'fill_price': market_price,
            'fill_id': str(uuid.uuid4()),
            'alpha': order.get('alpha')
        }
        if self.logger:
            self.logger.log_order(order)
            self.logger.log_fill(fill)
        return fill
