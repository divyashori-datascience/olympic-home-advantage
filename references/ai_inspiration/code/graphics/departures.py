import json
from xml.sax.saxutils import escape as e
rows=json.load(open('data/chart_ready/hosts.json'))['rows']
c=sorted([x for x in rows if x['boost_vs_before_x'] is not None],key=lambda x:(x['game_year'],x['game_season']))
short={'Garmisch-Partenkirchen':'GARMISCH-PARTENK.','Cortina d\'Ampezzo':'CORTINA D\'AMPEZZO'}
W,H=1080,1350;BG='#0E0F11';AMB='#F6B93B';DIM='#5B4A22';RED='#E5483D';WHT='#F2F2F2';M='JetBrains Mono'
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Departure board listing 47 Olympic hosts by year with their home medal bonus; 42 boosted, 5 dropped; Switzerland 2038 awaiting decision.">',f'<rect width="{W}" height="{H}" fill="#1B1D21"/>',f'<rect x="28" y="28" width="{W-56}" height="{H-56}" rx="10" fill="{BG}"/>']
o.append(f'<text x="60" y="84" font-family="Inter" font-size="13" font-weight="700" fill="{AMB}" letter-spacing="2">OLYMPICS · DATA</text><text x="{W-60}" y="84" font-family="Inter" font-size="13" font-weight="700" fill="{RED}" letter-spacing="2" text-anchor="end">THE HOME BONUS</text>')
o.append(f'<text x="60" y="150" font-family="Fraunces" font-size="58" font-weight="900" fill="{WHT}" letter-spacing="-1">Departures: the home bonus</text>')
o.append(f'<text x="60" y="186" font-family="Inter" font-size="17" fill="#B9BCC2">47 Olympic hosts, 1904–2022. The bar = how much each one’s share of all medals grew at home.</text>')
o.append(f'<text x="60" y="210" font-family="Inter" font-size="17" fill="#B9BCC2"><tspan fill="{AMB}" font-weight="700">42 boosted</tspan>, <tspan fill="{RED}" font-weight="700">5 dropped</tspan>. One train is still waiting on the platform. Bars compare each host with its two previous Games.</text>')
cols=[('YEAR',60),('DESTINATION',140),('',398),('HOME BONUS',430),('',870),('STATUS',920)]
y0=252
for t,x in cols: o.append(f'<text x="{x}" y="{y0}" font-family="Inter" font-size="11" font-weight="700" fill="#8A8D93" letter-spacing="1.5">{t}</text>')
o.append(f'<line x1="60" y1="{y0+8}" x2="{W-60}" y2="{y0+8}" stroke="#33363C"/>')
RH=19.8;y=y0+28;CELL=8;GAP=2;MAXC=41
def cells(n,col,y):
    return ''.join(f'<rect x="{430+i*(CELL+GAP)}" y="{y-11}" width="{CELL}" height="13" rx="1.5" fill="{col if i<n else "#1F2126"}"/>' for i in range(MAXC))
for x in c+[None]:
    if x is None:
        o.append(f'<rect x="52" y="{y-16}" width="{W-104}" height="{RH+2}" fill="#2A1513"/>')
        o.append(f'<text x="60" y="{y}" font-family="{M}" font-size="15" font-weight="700" fill="{RED}">2038</text><text x="140" y="{y}" font-family="{M}" font-size="15" font-weight="700" fill="{RED}">SWITZERLAND</text><text x="398" y="{y}" font-family="{M}" font-size="13" fill="{RED}">W</text>')
        n=round(1.6*5);o.append(''.join(f'<rect x="{430+i*(CELL+GAP)}" y="{y-11}" width="{CELL}" height="13" rx="1.5" fill="none" stroke="{RED}" stroke-dasharray="2 2"/>' for i in range(n)))
        o.append(f'<text x="870" y="{y}" font-family="{M}" font-size="15" font-weight="700" fill="{RED}">1.6?</text><text x="920" y="{y}" font-family="{M}" font-size="12" font-weight="700" fill="{RED}">AWAITING VOTE</text>')
        y+=RH;continue
    b=x['boost_vs_before_x'];up=b>=1;sw=x['host_country']=='Switzerland'
    col=AMB if up else RED;txtc=WHT if not sw else '#FFD9D5'
    name=short.get(x['city'],x['city'].upper())
    if sw: o.append(f'<rect x="52" y="{y-16}" width="{W-104}" height="{RH}" fill="#24201A" stroke="{RED}" stroke-width="1"/>')
    o.append(f'<text x="60" y="{y}" font-family="{M}" font-size="15" fill="{AMB}">{x["game_year"]}</text>')
    o.append(f'<text x="140" y="{y}" font-family="{M}" font-size="15" fill="{txtc}">{e(name)}</text>')
    o.append(f'<text x="398" y="{y}" font-family="{M}" font-size="13" fill="#8A8D93">{x["game_season"][0]}</text>')
    o.append(cells(round(b*5),col,y))
    o.append(f'<text x="870" y="{y}" font-family="{M}" font-size="15" font-weight="700" fill="{col}">{b:.1f}×</text>' if up else f'<text x="870" y="{y}" font-family="{M}" font-size="15" font-weight="700" fill="{col}">{b:.2f}</text>')
    o.append(f'<text x="920" y="{y}" font-family="{M}" font-size="13" font-weight="700" fill="{col}">{"BOOSTED" if up else "DROPPED"}</text>')
    y+=RH
fy=y+18
o.append(f'<line x1="60" y1="{fy-8}" x2="{W-60}" y2="{fy-8}" stroke="#33363C"/>')
o.append(f'<text x="60" y="{fy+12}" font-family="Inter" font-size="12" fill="#B9BCC2">5 lit cells = 1× (no change). The typical host leaves at 1.6×. Switzerland last departed home in 1948 (St. Moritz, 3.6×).</text>')
o.append(f'<text x="60" y="{fy+30}" font-family="Inter" font-size="10" fill="#7D8087">Bonus = home medal share ÷ average share in the two previous Games of the same season (47 hosts have both); medal share = country’s medals ÷ all medals at those Games, team events counted once.</text>')
o.append(f'<text x="60" y="{fy+44}" font-family="Inter" font-size="10" fill="#7D8087">Data: Kaggle, “Olympic Summer &amp; Winter Games, 1896–2022” (piterfm). Graphic: Divya, HSLU DVN HS26 · AI-assisted draft.</text>')
o.append('</svg>')
svg='\n'.join(o);open('outputs/explorations/departures_preview.svg','w').write(svg)
tpl=open('src/graphics/medal_wall_template.html').read()
tpl=tpl.replace('family=Inter:wght@400;500;700','family=Inter:wght@400;500;700&amp;family=JetBrains+Mono:wght@400;700')
start=tpl.index('<div style="width:1080px');end=tpl.index('</x-dc>')
html=tpl[:start]+svg.replace(' xmlns="http://www.w3.org/2000/svg"','')+'\n'+tpl[end:]
html=html.replace('<title>The home bonus</title>','<title>The home bonus – departures</title>')
open('outputs/explorations/Departures.dc.html','w').write(html)
print(fy+44)
