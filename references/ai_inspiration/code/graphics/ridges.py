import json
from collections import defaultdict
from xml.sax.saxutils import escape as e
r=json.load(open('data/chart_ready/timelines.json'))['rows']
hosts={x['key']:x for x in json.load(open('data/chart_ready/hosts.json'))['rows']}
g=defaultdict(dict)
for x in r: g[x['key']][x['games_relative_to_home']]=x['share_pct']
data=[]
for k,d in g.items():
    b=[d.get(-1),d.get(-2)]
    if None in b or sum(b)==0: continue
    base=sum(b)/2;h=hosts[k]
    data.append(dict(key=k,year=h['game_year'],season=h['game_season'],city=h['city'],country=h['host_country'],idx={rel:v/base for rel,v in d.items()}))
data.sort(key=lambda x:(-x['year'],x['season']))  # newest at back (top)
W,H=1080,1350;X0,X1=200,1000;HX=(X0+X1)/2;STEP=(X1-X0)/8
TOP=372;BOT=1150;N=len(data)+1;SP=(BOT-TOP)/(N-1);K=23
GOLD='#F2C14E';RED='#E8463A'
short={'Garmisch-Partenkirchen':'Garmisch','Cortina d\'Ampezzo':'Cortina','Salt Lake City':'Salt Lake','Mexico City':'Mexico City'}
def X(rel): return X0+(rel+4)*STEP
def path(pts):
    s=f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    for i in range(len(pts)-1):
        p0=pts[i-1] if i>0 else pts[i];p1=pts[i];p2=pts[i+1];p3=pts[i+2] if i+2<len(pts) else p2
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6);c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        s+=f' C{c1[0]:.1f},{min(c1[1],max(p1[1],p2[1])):.1f} {c2[0]:.1f},{min(c2[1],max(p1[1],p2[1])):.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return s
def mix(a,b,t):
    a=[int(a[i:i+2],16) for i in (1,3,5)];b=[int(b[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join(f'{round(a[i]+(b[i]-a[i])*t):02x}' for i in range(3))
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Ridgeline chart of 47 Olympic host nations: each line is a nation\'s medal share four Games before to four Games after hosting. The tallest peaks line up on the HOME GAMES line.">']
o.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060C1F"/><stop offset="0.55" stop-color="#0E1C42"/><stop offset="1" stop-color="#1A2F63"/></linearGradient>'
 '<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F2C14E" stop-opacity="0"/><stop offset="0.5" stop-color="#F2C14E" stop-opacity="0.16"/><stop offset="1" stop-color="#F2C14E" stop-opacity="0"/></linearGradient>'
 '<radialGradient id="glow"><stop offset="0" stop-color="#FFE7A3"/><stop offset="0.5" stop-color="#F2C14E" stop-opacity="0.6"/><stop offset="1" stop-color="#F2C14E" stop-opacity="0"/></radialGradient></defs>')
o.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
import random;random.seed(4)
for _ in range(90):
    o.append(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(0,330):.0f}" r="{random.choice([0.6,0.8,1.1]):.1f}" fill="#fff" opacity="{random.uniform(0.25,0.8):.2f}"/>')
o.append(f'<rect x="{HX-70}" y="300" width="140" height="{BOT-300+30}" fill="url(#beam)"/>')
o.append(f'<line x1="{HX}" y1="310" x2="{HX}" y2="{BOT+18}" stroke="{GOLD}" stroke-width="1.2" stroke-dasharray="3 5" opacity="0.8"/>')
o.append(f'<text x="{HX}" y="300" font-family="Inter" font-size="12" font-weight="700" letter-spacing="3" fill="{GOLD}" text-anchor="middle">HOME GAMES</text>')
# 2038 ridge at back
y=TOP
o.append(f'<path d="M{X0},{y} L{HX-60},{y} Q{HX},{y-30} {HX+60},{y} L{X1},{y}" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="4 4"/>')
o.append(f'<text x="{HX}" y="{y-34}" font-family="Fraunces" font-size="18" font-weight="900" fill="{RED}" text-anchor="middle">?</text>')
o.append(f'<text x="{X0-14}" y="{y+4}" font-family="Inter" font-size="10.5" font-weight="700" fill="{RED}" text-anchor="end">2038 SWITZERLAND?</text>')
labels={}
for i,d in enumerate(data):
    y=TOP+SP*(i+1);t=(i+1)/N
    pts=[(X(rel),y-K*min(v,9)) for rel,v in sorted(d['idx'].items())]
    sw=d['country']=='Switzerland'
    stroke=RED if sw else mix('#4C5E8F','#F4F6FB',t**0.8)
    fill=mix('#0B1636','#162A5A',t)
    p=path(pts)
    o.append(f'<path d="{p} L{pts[-1][0]:.1f},{y+6:.1f} L{pts[0][0]:.1f},{y+6:.1f} Z" fill="{fill}"/>')
    o.append(f'<path d="{p}" fill="none" stroke="{stroke}" stroke-width="{2.2 if sw else 1.1+0.7*t:.2f}" stroke-linejoin="round"/>')
    v=d['idx'][0];hy=y-K*v
    if v>=1:
        o.append(f'<circle cx="{HX}" cy="{hy:.1f}" r="{5+min(v,8)*1.2:.1f}" fill="url(#glow)"/><circle cx="{HX}" cy="{hy:.1f}" r="2.6" fill="#FFF2C2"/>')
    else:
        o.append(f'<circle cx="{HX}" cy="{hy:.1f}" r="3" fill="#9AA3B8"/>')
    name=short.get(d['city'],d['city'])
    o.append(f'<text x="{X0-14}" y="{y+3.5:.1f}" font-family="Inter" font-size="9.5" fill="{RED if sw else mix("#6E7DA6","#C9D1E6",t)}" font-weight="{700 if sw else 400}" text-anchor="end">{d["year"]} {e(name)}</text>')
    labels[d['key']]=(hy,y,v)
def ann(key,txt,sub,dx,dy,col='#FFFFFF'):
    hy,y,v=labels[key];tx=HX+dx;ty=hy+dy
    o.append(f'<line x1="{HX+4}" y1="{hy:.1f}" x2="{tx-4:.1f}" y2="{ty-5:.1f}" stroke="{col}" stroke-width="0.8" opacity="0.7"/>')
    o.append(f'<text x="{tx:.1f}" y="{ty:.1f}" font-family="Fraunces" font-size="18" font-weight="900" fill="{col}" paint-order="stroke" stroke="#0B1636" stroke-width="5" stroke-linejoin="round">{txt}</text><text x="{tx:.1f}" y="{ty+16:.1f}" font-family="Inter" font-size="12" fill="{col}" paint-order="stroke" stroke="#0B1636" stroke-width="5" stroke-linejoin="round">{sub}</text>')
ann('Summer 1968','Mexico City 1968','8.1× its usual share',70,-6)
ann('Summer 1908','London 1908','7.3×',-230,-20)
ann('Winter 1948','St. Moritz 1948','3.6× · Switzerland’s home peak',170,-22,RED)
ann('Summer 1992','Barcelona 1992','4.2×',60,-18)
# montreal boycott spike note
yM=[ (i,d) for i,d in enumerate(data) if d['key']=='Summer 1976'][0]
yy=TOP+SP*(yM[0]+1)-K*yM[1]['idx'][2]
o.append(f'<text x="{X(2)+8:.1f}" y="{yy+4:.1f}" font-family="Inter" font-size="10.5" fill="#AFC0E8" font-style="italic" paint-order="stroke" stroke="#0B1636" stroke-width="5" stroke-linejoin="round">← Canada at the 1984 boycott Games</text>')
# axis
for rel,lab in [(-4,'4 Games before'),(-2,'2 before'),(2,'2 after'),(4,'4 Games after')]:
    o.append(f'<text x="{X(rel):.1f}" y="{BOT+40}" font-family="Inter" font-size="11.5" fill="#AFC0E8" text-anchor="middle">{lab}</text>')
# title
o.append(f'<text x="56" y="62" font-family="Inter" font-size="13" font-weight="700" letter-spacing="2.4" fill="{GOLD}">OLYMPICS · DATA</text><text x="{W-56}" y="62" font-family="Inter" font-size="13" font-weight="700" letter-spacing="2.4" fill="{RED}" text-anchor="end">THE HOME BONUS</text>')
o.append(f'<text x="56" y="140" font-family="Fraunces" font-size="74" font-weight="900" fill="#FFFFFF" letter-spacing="-1.5">Every host climbs</text><text x="56" y="214" font-family="Fraunces" font-size="74" font-weight="900" fill="#FFFFFF" letter-spacing="-1.5">the same <tspan fill="{GOLD}">mountain</tspan></text>')
o.append(f'<text x="56" y="252" font-family="Fraunces" font-size="19" fill="#C9D1E6">47 Olympic hosts, 1904–2022. Each ridge is one nation’s share of all medals, Games by Games.</text>')
o.append(f'<text x="56" y="276" font-family="Fraunces" font-size="19" fill="#C9D1E6">The summits line up on one line: the year they hosted.</text>')
fy=BOT+82
o.append(f'<line x1="56" y1="{fy-18}" x2="{W-56}" y2="{fy-18}" stroke="#3A4E86"/>')
o.append(f'<text x="56" y="{fy+8}" font-family="Fraunces" font-size="22" font-weight="900" fill="#FFFFFF">42 of 47 hosts peaked at home. <tspan fill="{GOLD}">The typical summit: 1.6×.</tspan></text>')
o.append(f'<text x="56" y="{fy+34}" font-family="Inter" font-size="14" fill="#C9D1E6">Switzerland’s next climb? With a typical bonus, Beijing 2022’s 14 medals would become about 22 at a 2038 home Games.</text>')
o.append(f'<text x="56" y="{H-44}" font-family="Inter" font-size="10.5" fill="#8C99BD">Ridge height = medal share ÷ the host’s average share in its two previous Games of the same season. Medal share = country’s medals ÷ all medals at those Games.</text>')
o.append(f'<text x="56" y="{H-28}" font-family="Inter" font-size="10.5" fill="#8C99BD">Data: Kaggle, Olympic Summer &amp; Winter Games 1896–2022 (piterfm). Graphic: Divya, HSLU DVN HS26 · AI-assisted draft.</text>')
o.append('</svg>')
svg='\n'.join(o);open('outputs/explorations/ridges.svg','w').write(svg)
tpl=open('src/graphics/medal_wall_template.html').read()
s=tpl.index('<div style="width:1080px');en=tpl.index('</x-dc>')
html=tpl[:s]+svg.replace(' xmlns="http://www.w3.org/2000/svg"','')+'\n'+tpl[en:]
open('outputs/explorations/Ridges.dc.html','w').write(html.replace('<title>The home bonus</title>','<title>The home bonus – mountain</title>'))
