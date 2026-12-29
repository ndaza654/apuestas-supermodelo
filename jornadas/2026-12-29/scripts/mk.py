import sys,json,datetime,re
B="/mnt/project-files/.task-notes/cmsg_01NVVPdywmGUCmr99M2Cn7ZXW3DDHh9GxMUY47gPH9kA7d/dia_2026-12-29/stats/"
lines=[l.rstrip("\n") for l in sys.stdin if l.strip()]
h=dict(x.split("=",1) for x in lines[0].split(";;"))
K={"Expected goals (xG)":"xg","Ball possession":"pos","Total shots":"sh","Shots on target":"sot","Corner kicks":"c","Fouls":"f","Offsides":"off","Throw ins":"ti","Goal kicks":"gk","Goalkeeper saves":"sv","Yellow cards":"y","Red cards":"ro"}
def val(s):
    s=s.strip()
    m=re.fullmatch(r"(-?\d+(?:\.\d+)?)%?",s)
    if m:
        v=float(m.group(1)); return int(v) if v.is_integer() and "." not in m.group(1) else v
    return s
now=datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M")
o={"mid":h["mid"],"fecha":h["fecha"],"comp":h.get("comp") or None,"local":h["local"],"visitante":h["vis"],"marcador":h["m"],"medio":h.get("medio") or None}
if len(lines)==1:
    o["stats"]=None;o["nota"]="sin estadísticas"
else:
    st={k:None for k in K.values()};st["ro"]=[0,0];ot={}
    for l in lines[1:]:
        n,a,b=l.split("|")
        if n in K: st[K[n]]=[val(a),val(b)]
        elif n not in ot: ot[n]=[val(a),val(b)]
    o["stats"]=st;o["otras"]=ot
o["leido_utc"]=now
json.dump(o,open(B+"st_"+h["mid"]+".json","w"),ensure_ascii=False)
print("ok",h["mid"],"stats" if o["stats"] else "NULL")
