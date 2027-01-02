import json,subprocess as sp,time,urllib.parse as u
B=[(39.8165,21.4262,39.8235,21.4215),(39.8165,21.4215,39.8235,21.4165),(39.8235,21.4200,39.8275,21.4165),(39.8260,21.4225,39.8310,21.4165),(39.8225,21.4285,39.8310,21.4240)]
H={}
def q(s,b,ex=''):
    r=sp.run(['curl','-s','-m','12','-A','generic-client',f'https://nominatim.openstreetmap.org/search?q={u.quote(s)}&format=json&limit=40&namedetails=1&accept-language=ar&viewbox={b[0]},{b[1]},{b[2]},{b[3]}&bounded=1{ex}'],capture_output=True,text=True).stdout;time.sleep(1.1)
    try:return json.loads(r)
    except Exception:return []
for b in B:
    for s in('hotel','فندق'):
        ex=''
        for k in range(2):
            J=q(s,b,ex)
            for d in J:
                if d.get('type') in('hotel','apartment','apartments','yes','building','motel','guest_house') or d.get('class')=='tourism':
                    n=d.get('namedetails') or {};H[d['place_id']]=(round(float(d['lat']),6),round(float(d['lon']),6),n.get('name:ar') or n.get('name'),n.get('name:en'),d['type'])
            if len(J)<30:break
            ex='&exclude_place_ids='+','.join(str(d['place_id']) for d in J)
L=sorted(H.values());json.dump(L,open('aer/hot.json','w'),ensure_ascii=False)
for h in L:print(*h,sep=' | ')
