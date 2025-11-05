import os
try: from ib_insync import IB
except Exception: IB=None
class IBKRAdapter:
    def __init__(self,host=None,port=None,clientId=None):
        self.host=host or os.getenv('IBKR_HOST','127.0.0.1'); self.port=int(port or os.getenv('IBKR_PORT',4002)); self.clientId=int(clientId or os.getenv('IBKR_CLIENT_ID',1)); self.connected=False
        if IB is None: print('ib_insync not installed'); return
        self.ib=IB()
        try: self.ib.connect(self.host,self.port,clientId=self.clientId); self.connected=True
        except Exception as e: print('Could not connect to IB Gateway/TWS:',e)
    def place_order(self,*args,**kwargs): raise NotImplementedError
