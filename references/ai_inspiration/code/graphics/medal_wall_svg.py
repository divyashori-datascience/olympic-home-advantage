import json,math
from xml.sax.saxutils import escape as e
rows=json.load(open('data/chart_ready/hosts.json'))['rows']
c=sorted([x for x in rows if x['boost_vs_before_x'] is not None],key=lambda x:-x['boost_vs_before_x'])
short={'Garmisch-Partenkirchen':'Garmisch','Cortina d\'Ampezzo':'Cortina','Salt Lake City':'Salt Lake'}
RED='#C8322B';ICE='#5B8DB8';K=14;W,H=1080,1350;ML=56;CW=(W-2*ML)/8;GY=400;RH=132
F='Fraunces';I='Inter'
def medal(id,cx,cy,r,fill,ring,rib):
    t=cy-r
    return (f'<g id="{id}"><g id="ribbon"><polygon points="{cx-10:.1f},{t-17:.1f} {cx-3:.1f},{t-17:.1f} {cx+2:.1f},{t+3:.1f} {cx-5:.1f},{t+3:.1f}" fill="{rib}"/>'
      f'<polygon points="{cx+10:.1f},{t-17:.1f} {cx+3:.1f},{t-17:.1f} {cx-2:.1f},{t+3:.1f} {cx+5:.1f},{t+3:.1f}" fill="{rib}" opacity="0.8"/></g>'
      f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{ring}" stroke-width="{max(2,r/9):.1f}"/>'
      f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.68:.1f}" fill="none" stroke="{ring}" stroke-width="1" opacity="0.6"/></g>')
def txt(x,y,s,size,font=I,weight=400,fill='#161616',anchor='start',extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',f'<rect id="background" width="{W}" height="{H}" fill="#FAF8F3"/>']
o.append('<g id="header">'+txt(ML,62,'OLYMPICS · DATA',13,weight=700,extra='letter-spacing="1.8"')+txt(W-ML,62,'THE HOME BONUS',13,weight=700,fill=RED,anchor='end',extra='letter-spacing="1.8"')
  +f'<line x1="{ML}" y1="74" x2="{W-ML}" y2="74" stroke="#161616" stroke-width="2"/>'
  +txt(ML,148,'42 of 47 Olympic hosts',66,F,900,extra='letter-spacing="-1.3"')+txt(ML,212,'struck gold at home',66,F,900,extra='letter-spacing="-1.3"')
  +txt(ML,256,'Each medal is one host nation. The bigger the medal, the more its share of all Olympic medals grew',19,F,fill='#333')
  +txt(ML,282,'at home, compared with its two previous Games. Five went home with grey.',19,F,fill='#333')+'</g>')
# legend
lg=['<g id="legend">'];x=ML
for b,fill,ring,lab in [(1,'#E2B53E','#A57D16','1× = same as before'),(3,'#E2B53E','#A57D16','3× bigger share at home'),(0.8,'#D9D6D0','#9A958C','worse at home')]:
    r=round(K*math.sqrt(b),1);lg.append(medal('legend-'+lab.split()[0],x+r,350-r+6,r,fill,ring,'#999'));lg.append(txt(x+2*r+8,350-r+10,lab,12.5,fill='#333'));x+=2*r+8+len(lab)*7+24
for col,lab in [(RED,'Summer ribbon'),(ICE,'Winter ribbon')]:
    lg.append(f'<rect x="{x}" y="{330}" width="14" height="14" fill="{col}"/>'+txt(x+20,342,lab,12.5,fill='#333'));x+=130
lg.append(f'<line x1="{ML}" y1="{GY-14}" x2="{W-ML}" y2="{GY-14}" stroke="#161616" stroke-width="1"/></g>');o+=lg
o.append('<g id="medals">')
for i,xh in enumerate(c+[None]):
    col,row=i%8,i//8;cx=ML+CW*col+CW/2;base=GY+row*RH+98
    if xh is None:
        r=round(K*math.sqrt(1.6),1);cy=base-r
        o.append(f'<g id="Switzerland-2038"><rect x="{ML+CW*col+2:.1f}" y="{GY+row*RH-4}" width="{CW-4:.1f}" height="{RH-4}" fill="#FBE9E7"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="5 4"/>'
          +txt(cx,cy+9,'?',26,F,900,RED,'middle')+txt(cx,base+16,'Switzerland ’38?',11.5,weight=700,fill=RED,anchor='middle')+txt(cx,base+30,'typical 1.6×',11.5,fill=RED,anchor='middle')+'</g>');continue
    b=xh['boost_vs_before_x'];r=round(K*math.sqrt(b),1);up=b>=1;cy=base-r
    fill,ring=('#E2B53E','#A57D16') if up else ('#D9D6D0','#9A958C')
    name=short.get(xh['city'],xh['city']);yr=str(xh['game_year'])[2:]
    g=[f'<g id="{e(name)}-{xh["game_year"]}">']
    if xh['host_country']=='Switzerland': g.append(f'<rect x="{ML+CW*col+2:.1f}" y="{GY+row*RH-4}" width="{CW-4:.1f}" height="{RH-4}" fill="none" stroke="{RED}" stroke-width="2"/>')
    g.append(medal('medal',cx,cy,r,fill,ring,RED if xh['game_season']=='Summer' else ICE))
    if r>=24: g.append(txt(cx,cy+r*0.2,f'{b:.1f}×',round(r*0.55),F,900,'#5A430A','middle'))
    lc='#161616' if up else '#8A2A22'
    g.append(txt(cx,base+16,e(f'{name} ’{yr}'),11.5,fill=lc,anchor='middle'))
    if r<24: g.append(txt(cx,base+30,f'{b:.1f}×' if up else f'{b:.2f}×',11.5,weight=700,fill=lc,anchor='middle'))
    g.append('</g>');o.append(''.join(g))
o.append('</g>')
fy=GY+6*RH+8
o.append(f'<g id="footer"><line x1="{ML}" y1="{fy}" x2="{W-ML}" y2="{fy}" stroke="#161616" stroke-width="2"/>')
for k,l in enumerate(['Switzerland has done this before.','At St. Moritz 1948 (outlined) the Swiss won 3.6× their','usual share. The typical bonus (1.6×) on Beijing 2022’s','14 medals would mean about 22 at a 2038 home Games.']):
    o.append(txt(ML,fy+26+k*20,e(l),14,weight=700 if k==0 else 400,fill=RED if k==0 else '#161616'))
for k,l in enumerate(['Medal share = a country’s medals ÷ all medals at those Games. Baseline = average of the','two previous Games of the same season; 47 hosts have both. Team events counted once.','Data: Kaggle, “Olympic Summer & Winter Games, 1896–2022” (piterfm).','Graphic: Divya, HSLU DVN HS26 · AI-assisted draft.']):
    o.append(txt(W/2+12,fy+24+k*16,e(l),11,fill='#555'))
o.append('</g></svg>')
open('outputs/explorations/home_bonus_medal_wall.svg','w').write('\n'.join(o))
print(fy+24+3*16)
