import math
W,H=1080,1350;RED='#D52B1E';WH='#FFFFFF';GOLD='#EDBE3A';RING='#A97F12';DK='#7A0F09'
R=138
meds=[('BEFORE','1.0×',1.0,230),('AT HOME','1.6×',1.6,300),('AFTER','0.8×',0.82,215)]
rs=[R*math.sqrt(m[2]) for m in meds];gap=34
tot=sum(2*r for r in rs)+2*gap;x=(W-tot)/2
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Three gold medals hanging from ribbons: before hosting 1.0, at home 1.6, after 0.8. Headline: plus 60 percent.">',f'<rect width="{W}" height="{H}" fill="{RED}"/>']
for (lab,val,b,cy),r in zip(meds,rs):
    cx=x+r;x+=2*r+gap;cy=cy+r
    t=cy-r;w=r*0.42
    # ribbon V from top edge
    o.append(f'<polygon points="{cx-w-26:.0f},0 {cx-w+26:.0f},0 {cx+8:.0f},{t+6:.0f} {cx-22:.0f},{t+6:.0f}" fill="{WH}"/>')
    o.append(f'<polygon points="{cx+w-26:.0f},0 {cx+w+26:.0f},0 {cx+22:.0f},{t+6:.0f} {cx-8:.0f},{t+6:.0f}" fill="#F2D9D6"/>')
    o.append(f'<rect x="{cx-26:.0f}" y="{t-14:.0f}" width="52" height="22" rx="4" fill="{RING}"/>')
    o.append(f'<circle cx="{cx:.0f}" cy="{cy+8:.0f}" r="{r:.0f}" fill="{DK}" opacity="0.35"/>')
    o.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="{GOLD}" stroke="{RING}" stroke-width="{r*0.07:.0f}"/>')
    o.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r*0.74:.0f}" fill="none" stroke="{RING}" stroke-width="3" opacity="0.7"/>')
    o.append(f'<path d="M{cx-r*0.55:.0f},{cy-r*0.35:.0f} A{r*0.65:.0f},{r*0.65:.0f} 0 0 1 {cx+r*0.1:.0f},{cy-r*0.62:.0f}" fill="none" stroke="#FFF3C4" stroke-width="{r*0.08:.0f}" stroke-linecap="round" opacity="0.8"/>')
    o.append(f'<text x="{cx:.0f}" y="{cy+r*0.17:.0f}" font-family="Fraunces" font-weight="900" font-size="{r*0.52:.0f}" fill="#5A430A" text-anchor="middle">{val}</text>')
    o.append(f'<text x="{cx:.0f}" y="{cy+r+42:.0f}" font-family="Inter" font-weight="700" font-size="20" letter-spacing="3" fill="{WH}" text-anchor="middle">{lab}</text>')
o.append(f'<text x="56" y="50" font-family="Inter" font-weight="700" font-size="13" letter-spacing="2" fill="{WH}" opacity="0">.</text>')
y=900
o.append(f'<text x="56" y="{y}" font-family="Fraunces" font-weight="900" font-size="230" letter-spacing="-8" fill="{WH}">+60%</text>')
o.append(f'<text x="60" y="{y+60}" font-family="Fraunces" font-weight="700" font-size="36" fill="{WH}">Play at home, win more.</text>')
for k,l in enumerate(['A typical Olympic host wins a 60% bigger share of all medals at its','home Games. Four years later the bonus is gone: 0.8×. 42 of 47 hosts got it.']):
    o.append(f'<text x="60" y="{y+104+k*30}" font-family="Inter" font-size="21" fill="{WH}">{l}</text>')
o.append(f'<line x1="60" y1="{y+180}" x2="{W-60}" y2="{y+180}" stroke="{WH}" stroke-width="2"/>')
o.append(f'<text x="60" y="{y+226}" font-family="Fraunces" font-weight="900" font-size="30" fill="{WH}">Switzerland 2038? 14 medals × 1.6 ≈ 22.</text>')
o.append(f'<text x="60" y="{y+262}" font-family="Inter" font-size="16" fill="{WH}" opacity="0.9">Swiss haul at Beijing 2022, with a typical home bonus. A simple projection, not a forecast.</text>')
o.append(f'<text x="60" y="{H-46}" font-family="Inter" font-size="11.5" fill="{WH}" opacity="0.85">Medal size = medal share of the typical (median) host vs. its two previous Games (= 1.0×), area to scale.</text>')
o.append(f'<text x="60" y="{H-28}" font-family="Inter" font-size="11.5" fill="{WH}" opacity="0.85">Data: Kaggle, Olympic Summer &amp; Winter Games 1896–2022 (piterfm). Graphic: Divya, HSLU DVN HS26 · AI-assisted draft.</text>')
o.append('</svg>')
svg='\n'.join(o);open('outputs/explorations/simple_plus60.svg','w').write(svg)
tpl=open('src/graphics/medal_wall_template.html').read()
s=tpl.index('<div style="width:1080px');e=tpl.index('</x-dc>')
html=tpl[:s]+svg.replace(' xmlns="http://www.w3.org/2000/svg"','')+'\n'+tpl[e:]
html=html.replace('<title>The home bonus</title>','<title>The home bonus – +60%</title>')
open('outputs/explorations/Simple.dc.html','w').write(html)
