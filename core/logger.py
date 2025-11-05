# core/logger.py
import os
import json
from datetime import datetime

class Logger:
    def __init__(self, outdir='logs', suffix=''):
        os.makedirs(outdir, exist_ok=True)
        s = ('_' + suffix) if suffix else ''

        # JSON logs for signals/orders/fills
        self.signal_log = open(os.path.join(outdir, f'signals{s}.log'), 'a', encoding='utf-8')
        self.order_log  = open(os.path.join(outdir, f'orders{s}.log'), 'a', encoding='utf-8')
        self.fill_log   = open(os.path.join(outdir, f'fills{s}.log'), 'a', encoding='utf-8')

        # Raw market events CSV for replication (always write to market_events or market_events_replay)
        self.market_csv_path = os.path.join(outdir, f'market_events{s}.csv')
        # If file doesn't exist yet, write header
        if not os.path.exists(self.market_csv_path):
            with open(self.market_csv_path, 'w', encoding='utf-8') as f:
                f.write('timestamp,symbol,price,volume\\n')
        # open for appending market lines
        self.market_log = open(self.market_csv_path, 'a', encoding='utf-8')

    def log_market(self, ev):
        """
        ev: dict-like with keys timestamp (ISO str), symbol, price, volume (optional)
        We'll write a CSV line; quotes not used (simple numeric+ISO timestamp)
        """
        try:
            ts = ev.get('timestamp')
            symbol = ev.get('symbol')
            price = ev.get('price', '')
            volume = ev.get('volume', '')
            line = f"{ts},{symbol},{price},{volume}\\n"
            self.market_log.write(line)
            self.market_log.flush()
        except Exception:
            # do not raise; best-effort logging
            pass

    def log_signal(self, signal):
        self.signal_log.write(json.dumps(signal) + '\\n')
        self.signal_log.flush()

    def log_order(self, order):
        self.order_log.write(json.dumps(order) + '\\n')
        self.order_log.flush()

    def log_fill(self, fill):
        self.fill_log.write(json.dumps(fill) + '\\n')
        self.fill_log.flush()

    def log_info(self, msg):
        print(f"[INFO {datetime.utcnow().isoformat()}] {msg}")
