from dataclasses import dataclass
from typing import Any, Dict
@dataclass
class MarketEvent:
    timestamp: str
    symbol: str
    data: Dict[str, Any]
