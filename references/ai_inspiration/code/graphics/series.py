import json
from xml.sax.saxutils import escape as e
rows=json.load(open('data/chart_ready/hosts.json'))['rows']
c=sorted([x for x in rows if x['boost_vs_before_x'] is not None],key=lambda x:(x['game_year'],x['game_season']))
W,H=1414,2000;HEAD='#6E1610';CREAM='#F2EDE3';GOLD='#C9A24A';INK='#1C1C1C';RED='#C8322B';GREY='#CFC6B4';ACC='#8E1B14'
PF='Playfair Display';BA='Barlow'
def house(x,y,s,fill,stroke=None,dash=False):
    # house icon in box s×s, top-left x,y
    p=f'M{x+s*0.5:.1f},{y+s*0.06:.1f} L{x+s*0.96:.1f},{y+s*0.46:.1f} L{x+s*0.84:.1f},{y+s*0.46:.1f} L{x+s*0.84:.1f},{y+s*0.94:.1f} L{x+s*0.16:.1f},{y+s*0.94:.1f} L{x+s*0.16:.1f},{y+s*0.46:.1f} L{x+s*0.04:.1f},{y+s*0.46:.1f} Z'
    door=f'<rect x="{x+s*0.41:.1f}" y="{y+s*0.64:.1f}" width="{s*0.18:.1f}" height="{s*0.30:.1f}" fill="{CREAM}"/>' if not dash else ''
    if dash: return f'<path d="{p}" fill="none" stroke="{stroke}" stroke-width="2.5" stroke-dasharray="6 5" stroke-linejoin="round"/>'
    return f'<path d="{p}" fill="{fill}"/>'+door
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Unit chart of 47 Olympic hosts as houses: 42 gold houses won a bigger medal share at home, 5 grey did not.">']
o.append(f'<rect width="{W}" height="{H}" fill="{CREAM}"/><rect width="{W}" height="548" fill="{HEAD}"/><rect y="546" width="{W}" height="3" fill="{GOLD}"/>')
o.append(house(100,72,46,GOLD))
o.append(f'<text x="174" y="108" font-family="{BA}" font-weight="600" font-size="24" letter-spacing="4.5" fill="{GOLD}">THE HOME BONUS · OLYMPIC HOSTS, 1904–2022</text>')
o.append(f'<text x="100" y="246" font-family="{PF}" font-weight="700" font-size="100" fill="#FBF6EC">42 of 47 hosts won</text>')
o.append(f'<text x="100" y="362" font-family="{PF}" font-weight="700" font-size="100" fill="#FBF6EC">more at home</text>')
o.append(house(1140,206,130,GOLD))
o.append(f'<text x="100" y="430" font-family="{BA}" font-size="31" fill="#EADCCB">Hosting the Olympics pays. Almost every host nation won a bigger share</text>')
o.append(f'<text x="100" y="478" font-family="{BA}" font-size="31" fill="#EADCCB">of all medals at its home Games than in the two Games before.</text>')
# stats row
o.append(f'<text x="100" y="690" font-family="{PF}" font-weight="700" font-size="120" fill="{INK}">1.6×</text>')
o.append(f'<text x="100" y="740" font-family="{BA}" font-size="28" fill="#3A3A3A">medal share of a typical host at home</text>')
o.append(f'<text x="560" y="690" font-family="{PF}" font-weight="700" font-size="120" fill="{ACC}">0.8×</text>')
o.append(f'<text x="560" y="740" font-family="{BA}" font-size="28" fill="#3A3A3A">one Games later: the bonus is gone</text>')
o.append(f'<line x1="100" y1="790" x2="{W-100}" y2="790" stroke="{INK}" stroke-width="2"/>')
o.append(f'<text x="100" y="842" font-family="{BA}" font-weight="700" font-size="28" fill="{INK}">47 host nations, one house each</text>')
o.append(house(1000,816,34,GOLD)+f'<text x="1042" y="842" font-family="{BA}" font-weight="700" font-size="24" fill="{INK}">won more</text>')
o.append(house(1160,816,34,GREY)+f'<text x="1202" y="842" font-family="{BA}" font-weight="700" font-size="24" fill="{INK}">won less</text>')
# grid 12 cols x 4 rows
cols=12;S=78;GX=(W-200-cols*S)/(cols-1);x0=100;y0=880;RH=132
for i,x in enumerate(c+[None]):
    cx=x0+(i%cols)*(S+GX);cy=y0+(i//cols)*RH
    if x is None:
        o.append(house(cx,cy,S,None,RED,True)+f'<text x="{cx+S/2:.0f}" y="{cy+S*0.8:.0f}" font-family="{PF}" font-weight="700" font-size="30" fill="{RED}" text-anchor="middle">?</text>')
        o.append(f'<text x="{cx+S/2:.0f}" y="{cy+S+24:.0f}" font-family="{BA}" font-weight="700" font-size="17" fill="{RED}" text-anchor="middle">CH 2038?</text>');continue
    b=x['boost_vs_before_x'];up=b>=1;sw=x['host_country']=='Switzerland'
    o.append(house(cx,cy,S,(RED if sw else GOLD) if up else GREY))
    o.append(f'<text x="{cx+S/2:.0f}" y="{cy+S+24:.0f}" font-family="{BA}" font-size="17" font-weight="{700 if sw else 500}" fill="{RED if sw else ("#555" if up else "#8A8070")}" text-anchor="middle">{x["game_year"]}{" W" if x["game_season"]=="Winter" else ""}</text>')
o.append(f'<text x="100" y="1440" font-family="{BA}" font-size="21" fill="#6A6458">Ordered by year; W = Winter Games. Red = Switzerland, St. Moritz 1948 (3.6×). Dashed = a possible Swiss home Games in 2038.</text>')
# tables
def table(x,title,items,col):
    t=[f'<text x="{x}" y="1540" font-family="{PF}" font-style="italic" font-weight="700" font-size="40" fill="{col}">{title}</text>',
       f'<text x="{x+570}" y="1536" font-family="{BA}" font-size="19" letter-spacing="3" fill="#6A6458" text-anchor="end">HOME BONUS</text>',
       f'<line x1="{x}" y1="1556" x2="{x+570}" y2="1556" stroke="{col}" stroke-width="2"/>']
    for k,(n,v) in enumerate(items):
        y=1600+k*49
        t.append(f'<text x="{x}" y="{y}" font-family="{PF}" font-size="28" fill="{INK}">{e(n)}</text><text x="{x+570}" y="{y}" font-family="{PF}" font-weight="700" font-size="28" fill="{col}" text-anchor="end">{v}</text>')
        t.append(f'<line x1="{x}" y1="{y+16}" x2="{x+570}" y2="{y+16}" stroke="#D9D1C1"/>')
    return ''.join(t)
top=sorted(c,key=lambda x:-x['boost_vs_before_x'])
o.append(table(100,'The biggest jumps',[(f"{x['city']} {x['game_year']}",f"{x['boost_vs_before_x']:.1f}×") for x in top[:6]],'#8A6A1E'))
o.append(table(744,'The five who didn’t',[(f"{x['city']} {x['game_year']}",f"{x['boost_vs_before_x']:.2f}×") for x in top[::-1][:5]],ACC))
o.append(f'<text x="744" y="1862" font-family="{BA}" font-size="21" fill="{INK}"><tspan font-weight="700" fill="{RED}">Switzerland 2038?</tspan> 14 medals in 2022 × 1.6 ≈ 22.</text>')
o.append(f'<text x="100" y="1910" font-family="{BA}" font-size="20" fill="#6A6458">Home bonus = host’s share of all medals at home ÷ its average share in the two previous</text>')
o.append(f'<text x="100" y="1938" font-family="{BA}" font-size="20" fill="#6A6458">Games of the same season. Source: Olympic Games medals dataset (Kaggle), 1896–2022.</text>')
o.append('</svg>')
svg='\n'.join(o);open('outputs/explorations/series_houses.svg','w').write(svg)
