import json,math
from xml.sax.saxutils import escape as e
rows=json.load(open('data/chart_ready/hosts.json'))['rows']
c=[x for x in rows if x['boost_vs_before_x'] is not None]
short={'Garmisch-Partenkirchen':'Garmisch','Cortina d\'Ampezzo':'Cortina','Salt Lake City':'Salt Lake'}
RED='#C8322B';GOLD='#E2B53E';RING='#A57D16';GREY='#BDB8AF';INK='#14213D';SNOW='#F4F7FB'
W,H=1080,1350
A=(150,540);B=(1040,1000)  # landing hill (straight)
DMAX=8.6
L=math.dist(A,B);ux,uy=(B[0]-A[0])/L,(B[1]-A[1])/L;nx,ny=uy,-ux  # normal pointing up-right? fix
if ny>0: nx,ny=-nx,-ny
def hill(d,off=0):
    t=d/DMAX;return (A[0]+t*(B[0]-A[0])+nx*off, A[1]+t*(B[1]-A[1])+ny*off)
T=(128,470) # takeoff lip
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Ski jump chart: each Olympic host is a jumper; landing distance shows how much its medal share grew at home. Most land between 1 and 2 times, Mexico City 1968 flies furthest at 8.1 times, five land short of 1 times.">']
o.append(f'<rect width="{W}" height="{H}" fill="{SNOW}"/>')
# sky band / hill shape
o.append(f'<path d="M0,{H} L0,560 L{A[0]},{A[1]} L{B[0]},{B[1]} L{W},{B[1]+12} L{W},{H} Z" fill="#FFFFFF"/>')
o.append(f'<path d="M{A[0]},{A[1]} L{B[0]},{B[1]}" stroke="{INK}" stroke-width="3"/>')
# inrun ramp
o.append(f'<path d="M-10,250 C40,330 70,440 {T[0]},{T[1]} L{T[0]},{T[1]+10} C60,450 20,345 -10,275 Z" fill="{INK}"/>')
o.append(f'<rect x="{T[0]-6}" y="{T[1]}" width="12" height="{A[1]-T[1]}" fill="{INK}" opacity="0.25"/>')
# distance ticks
for d in range(0,9):
    p=hill(d);q=hill(d,-16)
    o.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{INK}" stroke-width="2"/>')
    r=hill(d,-34);o.append(f'<text x="{r[0]:.1f}" y="{r[1]+5:.1f}" font-family="Inter" font-size="15" font-weight="700" fill="{INK}" text-anchor="middle">{d}×</text>')
# K-point at 1x
p=hill(1);q=(p[0],p[1]-190)
o.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{RED}" stroke-width="2" stroke-dasharray="4 4"/>')
o.append(f'<text x="{q[0]-4:.1f}" y="{q[1]-8:.1f}" text-anchor="end" font-family="Inter" font-size="13" font-weight="700" fill="{RED}">K-point 1× = normal</text>')
# beeswarm stacks, bin width 0.25
bins={}
for x in sorted(c,key=lambda x:x['boost_vs_before_x']):
    b=x['boost_vs_before_x'];k=round(b/0.25);bins.setdefault(k,[]).append(x)
pos={}
for k,lst in bins.items():
    for j,x in enumerate(lst):
        hx,hy=hill(k*0.25);pos[x['key']]=(hx,hy-9-j*14)
for x in c:
    b=x['boost_vs_before_x'];px,py=pos[x['key']];sw=x['host_country']=='Switzerland'
    fill=GOLD if b>=1 else GREY;st=RED if sw else (RING if b>=1 else '#8E897F')
    o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6.5" fill="{fill}" stroke="{st}" stroke-width="{3 if sw else 1.5}"><title>{e(x["city"])} {x["game_year"]}: {b}×</title></circle>')
# flight arcs for highlights
hl={'Summer 1968':('Mexico City ’68','8.1× · hill record',-1),'Summer 1908':('London ’08','7.3×',-1),'Summer 1992':('Barcelona ’92','4.2×',-1),'Winter 1948':('St. Moritz ’48','3.6× · Switzerland',-1),'Winter 2006':('Turin ’06','0.84× · fell short',1)}
for x in c:
    if x['key'] not in hl: continue
    name,val,side=hl[x['key']];b=x['boost_vs_before_x'];px,py=pos[x['key']]
    sw=x['host_country']=='Switzerland';col=RED if sw else INK
    cx=(T[0]+px)/2;cy=min(T[1],py)-(px-T[0])*0.32
    o.append(f'<path d="M{T[0]},{T[1]} Q{cx:.1f},{cy:.1f} {px:.1f},{py-8:.1f}" fill="none" stroke="{col}" stroke-width="1.4" stroke-dasharray="2 5" opacity="0.55" stroke-linecap="round"/>')
    hx,hy=hill(b);up={'Summer 1968':60,'Summer 1908':60,'Summer 1992':70,'Winter 1948':110,'Winter 2006':120}[x['key']]
    lx,ly=px,hy-up-(14 if x['key'] in('Winter 1948',) else 0)
    anc={'Summer 1968':'end'}.get(x['key'],'middle')
    tx={'Winter 2006':px-30,'Summer 1968':px+24}.get(x['key'],px)
    if x['key'] in ('Summer 1968','Winter 2006'): ly=hy+(70 if x['key']=='Summer 1968' else 95)
    o.append(f'<line x1="{px:.1f}" y1="{py+(7 if ly>py else -9):.1f}" x2="{lx:.1f}" y2="{(ly-18) if ly>py else (ly+22):.1f}" stroke="{col}" stroke-width="1"/>')
    o.append(f'<text x="{tx:.1f}" y="{ly:.1f}" font-family="Fraunces" font-size="20" font-weight="900" fill="{col}" text-anchor="{anc}">{name}</text>')
    o.append(f'<text x="{tx:.1f}" y="{ly+17:.1f}" font-family="Inter" font-size="13" fill="{col}" text-anchor="{anc}">{val}</text>')
# typical marker
hx,hy=hill(1.5);p=(hx+16,hy-170)
o.append(f'<text x="{p[0]+10:.1f}" y="{p[1]:.1f}" font-family="Inter" font-size="14" fill="{INK}"><tspan font-weight="700">Most hosts land here</tspan><tspan x="{p[0]+10:.1f}" dy="18">typical jump: 1.6×</tspan></text>')
# Swiss 2038 on the start bar
o.append(f'<circle cx="22" cy="268" r="9" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="4 3"/>')
o.append(f'<text x="38" y="262" font-family="Inter" font-size="13" font-weight="700" fill="{RED}">Switzerland 2038?</text><text x="38" y="278" font-family="Inter" font-size="13" fill="{RED}">waiting on the start bar</text>')
# header
o.append(f'<text x="56" y="62" font-family="Inter" font-size="13" font-weight="700" fill="{INK}" letter-spacing="1.8">OLYMPICS · DATA</text><text x="{W-56}" y="62" font-family="Inter" font-size="13" font-weight="700" fill="{RED}" letter-spacing="1.8" text-anchor="end">THE HOME BONUS</text>')
o.append(f'<line x1="56" y1="74" x2="{W-56}" y2="74" stroke="{INK}" stroke-width="2"/>')
o.append(f'<text x="{W-56}" y="150" font-family="Fraunces" font-size="68" font-weight="900" fill="{INK}" text-anchor="end" letter-spacing="-1.3">Home makes you</text><text x="{W-56}" y="218" font-family="Fraunces" font-size="68" font-weight="900" fill="{INK}" text-anchor="end" letter-spacing="-1.3">fly further</text>')
for k,l in enumerate(['Every dot is an Olympic host nation, launched off the same ramp.','How far it lands = how much its share of all medals grew at home,','compared with its two previous Games. 42 of 47 cleared the K-point.']):
    o.append(f'<text x="{W-56}" y="{262+k*25}" font-family="Fraunces" font-size="19" fill="#333" text-anchor="end">{l}</text>')
# legend
o.append(f'<g font-family="Inter" font-size="13" fill="#333"><circle cx="{W-300}" cy="355" r="6.5" fill="{GOLD}" stroke="{RING}" stroke-width="1.5"/><text x="{W-288}" y="360">better at home</text><circle cx="{W-170}" cy="355" r="6.5" fill="{GREY}" stroke="#8E897F" stroke-width="1.5"/><text x="{W-158}" y="360">worse at home</text></g>')
# bottom-left text block under hill
by=1060
o.append(f'<text x="56" y="{by}" font-family="Fraunces" font-size="26" font-weight="900" fill="{RED}">Switzerland has jumped before.</text>')
for k,l in enumerate(['At St. Moritz 1948 the Swiss flew to 3.6×.','A typical 1.6× jump on Beijing 2022’s 14 medals','would mean about 22 at a 2038 home Games.']):
    o.append(f'<text x="56" y="{by+30+k*22}" font-family="Inter" font-size="16" fill="{INK}">{l}</text>')
fy=1250
o.append(f'<line x1="56" y1="{fy-24}" x2="{W-56}" y2="{fy-24}" stroke="{INK}" stroke-width="1"/>')
for k,l in enumerate(['Distance = host’s medal share at home ÷ its average share in the two previous Games of the same season (47 hosts have both). Medal share = a country’s medals ÷ all medals at those Games;','team events counted once. Dots stacked in steps of 0.25×. Data: Kaggle, “Olympic Summer &amp; Winter Games, 1896–2022” (piterfm). Graphic: Divya, HSLU DVN HS26 · AI-assisted draft.']):
    o.append(f'<text x="56" y="{fy+k*16}" font-family="Inter" font-size="10.5" fill="#555">{l}</text>')
o.append('</svg>')
svg='\n'.join(o)
open('outputs/explorations/skijump_preview.svg','w').write(svg)
tpl=open('src/graphics/medal_wall_template.html').read()
start=tpl.index('<div style="width:1080px');end=tpl.index('</x-dc>')
html=tpl[:start]+svg.replace(' xmlns="http://www.w3.org/2000/svg"','')+'\n'+tpl[end:]
html=html.replace('<title>The home bonus</title>','<title>The home bonus – ski jump</title>')
open('outputs/explorations/SkiJump.dc.html','w').write(html)
print(len(html))
