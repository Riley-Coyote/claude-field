import math
def sun(doy, lat):
    g=2*math.pi/365*(doy-1)
    eot=229.18*(0.000075+0.001868*math.cos(g)-0.032077*math.sin(g)-0.014615*math.cos(2*g)-0.040849*math.sin(2*g))
    d=0.006918-0.399912*math.cos(g)+0.070257*math.sin(g)-0.006758*math.cos(2*g)+0.000907*math.sin(2*g)-0.002697*math.cos(3*g)+0.00148*math.sin(3*g)
    la=math.radians(lat)
    c=(math.cos(math.radians(90.833))-math.sin(la)*math.sin(d))/(math.cos(la)*math.cos(d))
    ha=math.degrees(math.acos(c))
    noon=720-eot
    return noon-4*ha, noon+4*ha
import datetime
def date(n): return (datetime.date(2026,1,1)+datetime.timedelta(n-1)).strftime('%b %d')
for lat in [0.0001,10,20,30,40,50,60]:
    days=list(range(300,366))+list(range(1,40))
    rs=[(sun(d,lat),d) for d in days]
    es=min(rs,key=lambda x:x[0][1]); lr=max(rs,key=lambda x:x[0][0])
    f=lambda m:f"{int(m//60)}:{int(m%60):02d}"
    print(f"{lat:>4.0f}°N earliest sunset {date(es[1])} ({f(es[0][1])})  latest sunrise {date(lr[1])} ({f(lr[0][0])})")
