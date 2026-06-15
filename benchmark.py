import time
def benchmark(fn,*a,**k):
 s=time.time(); fn(*a,**k); return {"latency":round(time.time()-s,3)}
