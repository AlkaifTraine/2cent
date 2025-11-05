import asyncio, pandas as pd
from core.event import MarketEvent
class DataHandler:
    def __init__(self): self.subscribers=[]
    def subscribe(self,cb): self.subscribers.append(cb)
    def publish(self,ev):
        for cb in self.subscribers:
            try: cb(ev)
            except Exception as e: print('cb error',e)
    async def replay_from_csv(self,path,speed=0.0):
        df=pd.read_csv(path,parse_dates=['timestamp']).sort_values('timestamp')
        prev=None
        for _,row in df.iterrows():
            ev=MarketEvent(timestamp=row['timestamp'].isoformat(),symbol=row['symbol'],data={'price':row['price'],'volume':row.get('volume',0)})
            self.publish(ev)
            if speed>0 and prev is not None:
                delta=(row['timestamp']-prev).total_seconds();
                await asyncio.sleep(min(1.0,delta/speed))
            prev=row['timestamp']
