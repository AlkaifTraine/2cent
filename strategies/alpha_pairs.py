import numpy as np
from collections import deque

class AlphaPairs:
    def __init__(self, lookback=60, z_thresh=2.0):
        self.lookback = lookback
        self.z_thresh = z_thresh
        self.spread = deque(maxlen=lookback)

    def on_market(self, ev, send_signal):
        p = ev.data.get('price')
        self.spread.append(p)

        if len(self.spread) < self.lookback:
            return

        arr = np.array(self.spread)
        std = arr.std()
        z = (p - arr.mean()) / std if std > 0 else 0.0

        if z > self.z_thresh:
            send_signal({
                'timestamp': ev.timestamp,
                'symbol': ev.symbol,
                'signal': 'SHORT',
                'size': 1,
                'alpha': 'alpha_pairs'
            })
        elif z < -self.z_thresh:
            send_signal({
                'timestamp': ev.timestamp,
                'symbol': ev.symbol,
                'signal': 'LONG',
                'size': 1,
                'alpha': 'alpha_pairs'
            })
