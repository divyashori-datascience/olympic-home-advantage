import json,math
rows=json.load(open('data/chart_ready/hosts.json'))['rows']
c=[x for x in rows if x['boost_vs_before_x'] is not None]
W,H=1414,2000;M=90
INK='#111111';MID='#6B6B6B';HAIR='#BDBDBD';RED='#D52B1E';GOLD='#D9A932';RING='#A57D16';LG='#E4E4E4';SNOW='#9FC3D9'
SER='Merriweather';SAN='Inter'
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>']
def t(x,y,s,size,font=SAN,w=400,fill=INK,anchor='start',ls=None):
    l=f' letter-spacing="{ls}"' if ls else ''
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}"{l}>{s}</text>')
def rule(y,w=1,col=INK,x0=M,x1=W-M): o.append(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{w}" fill="{col}"/>')
# masthead
rule(70,3)
t(M,104,'SPORT',15,SAN,700,RED,ls=2.5);t(M+78,104,'DATA STORY · OLYMPIC GAMES 1904–2022',15,SAN,500,MID,ls=2)
t(W-M,104,'4 DECEMBER 2026',15,SAN,500,MID,'end',ls=2)
rule(122,1)
t(M,240,'The home bonus',104,SER,900)
t(M,300,'Hosting the Olympics makes a nation win a far bigger share of',27,SER,300,'#2A2A2A')
t(M,340,'the medals. Four years later, the effect is gone.',27,SER,300,'#2A2A2A')
t(M,392,'Text and graphics: Divya',15,SAN,500,MID)
# section 1
rule(430,1)
t(M,470,'01',15,SAN,700,RED,ls=2);t(M+40,470,'WHAT HAPPENS WHEN A COUNTRY HOSTS',15,SAN,700,INK,ls=2)
t(M,500,'Medal share of a typical host nation. Medal area to scale; 1.0× = its average in the two previous Games.',17,SAN,400,MID)
base=880;R=74;cols=[M+180,W/2,W-M-180]
data=[('1.0×','BEFORE','Normal level',1.0,False),('1.6×','AT HOME','The home bonus',1.6,True),('0.8×','AFTER','One Games later',0.82,False)]
for (val,lab,cap,v,hi),cx in zip(data,cols):
    # stadium silhouette (crisp line)
    w=230;col=INK if hi else '#9A9A9A'
    o.append(f'<path d="M{cx-w/2},{base} L{cx-w/2+16},{base-56} Q{cx},{base-80} {cx+w/2-16},{base-56} L{cx+w/2},{base} Z" fill="none" stroke="{col}" stroke-width="2"/>')
    for k in range(2):
        yy=base-38+k*16
        o.append(f'<path d="M{cx-w/2+14+k*4},{yy} Q{cx},{yy-20} {cx+w/2-14-k*4},{yy}" fill="none" stroke="{col}" stroke-width="1.2"/>')
    r=R*math.sqrt(v);cy=base-96-r
    o.append(f'<path d="M{cx-r*0.42:.1f},{cy-r-40:.1f} L{cx-r*0.14:.1f},{cy-r-40:.1f} L{cx+r*0.1:.1f},{cy-r+4:.1f} L{cx-r*0.18:.1f},{cy-r+4:.1f} Z" fill="{RED if hi else "#9A9A9A"}"/>')
    o.append(f'<path d="M{cx+r*0.42:.1f},{cy-r-40:.1f} L{cx+r*0.14:.1f},{cy-r-40:.1f} L{cx-r*0.1:.1f},{cy-r+4:.1f} L{cx+r*0.18:.1f},{cy-r+4:.1f} Z" fill="{"#A81F16" if hi else "#7E7E7E"}"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{GOLD}" stroke="{RING}" stroke-width="3"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.74:.1f}" fill="none" stroke="{RING}" stroke-width="1.2"/>')
    t(cx,cy+r*0.17,val,round(r*0.5),SER,900,'#4A3608','middle')
    rule(base+1,1,HAIR,cx-150,cx+150)
    t(cx,base+40,lab,16,SAN,700,RED if hi else INK,'middle',2.5)
    t(cx,base+66,cap,17,SAN,400,MID,'middle')
# section 2
rule(1000,1)
t(M,1040,'02',15,SAN,700,RED,ls=2);t(M+40,1040,'DOES IT WORK EVERYWHERE?',15,SAN,700,INK,ls=2)
t(M,1070,'Circle area = typical home bonus. Dashed ring = 1.0×, no bonus. Each dot is one host; grey = won a smaller share at home.',17,SAN,400,MID)
groups=[('Summer hosts','25 of 27 won more','1.7×',[x for x in c if x['game_season']=='Summer'],1.68,GOLD),
        ('Winter hosts','17 of 20 won more','1.4×',[x for x in c if x['game_season']=='Winter'],1.42,SNOW),
        ('Switzerland','St. Moritz 1948, its only comparable home Games','3.6×',[x for x in c if x['host_country']=='Switzerland'],3.56,RED)]
cw=(W-2*M-2*50)/3
for k,(lab,sub,val,lst,med,col) in enumerate(groups):
    x0=M+k*(cw+50)
    rule(1104,3,col,x0,x0+cw)
    t(x0,1144,lab,26,SER,700)
    t(x0,1172,sub if k<2 else 'St. Moritz 1948',16,SAN,400,MID)
    r=42*math.sqrt(med);cy=1272;cx=x0+r if r>42 else x0+42
    cx=x0+66
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{col}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="42" fill="none" stroke="{INK}" stroke-width="1" stroke-dasharray="3 3"/>')
    t(x0+66+max(r,42)+22,cy+22,val,62,SER,900)
    lst=sorted(lst,key=lambda x:-x['boost_vs_before_x'])
    for i,x in enumerate(lst):
        dx=x0+10+(i%10)*(cw-10)/10;dy=1390+(i//10)*28
        o.append(f'<circle cx="{dx:.1f}" cy="{dy}" r="9" fill="{col if x["boost_vs_before_x"]>=1 else "#C8C8C8"}"/>')
    if k==2:
        dx=x0+10+(cw-10)/10
        o.append(f'<circle cx="{dx:.1f}" cy="1390" r="9" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="3 3"/>')
        t(dx+18,1396,'2038?',16,SAN,700,RED)
# section 3
rule(1490,1)
t(M,1530,'03',15,SAN,700,RED,ls=2);t(M+40,1530,'WHAT IT MEANS',15,SAN,700,INK,ls=2)
art=['Across 47 home Games since 1904, 42 hosts won a',
     'bigger slice of the medals than usual. The typical',
     'host lands at 1.6 times its normal share – more in',
     'summer, a little less in winter. Bigger teams, home',
     'crowds and familiar venues all play a part. But the',
     'bonus does not last: one Games later, most hosts',
     'fall back below where they started.']
for i,l in enumerate(art): t(M,1578+i*33,l,20,SER,300,'#222')
bx=W/2+30
rule(1556,3,RED,bx,W-M)
t(bx,1600,'A Swiss 2038 Games?',30,SER,900,RED)
t(bx,1634,'Switzerland won 14 medals in Beijing 2022.',18,SAN,400,INK)
t(bx,1658,'With a typical 1.6× bonus: about 22.',18,SAN,700,INK)
for i in range(22):
    dx=bx+16+(i%11)*((W-M-bx-16)/11);dy=1706+(i//11)*46
    if i<14: o.append(f'<circle cx="{dx:.1f}" cy="{dy}" r="16" fill="{GOLD}" stroke="{RING}" stroke-width="2"/>')
    else: o.append(f'<circle cx="{dx:.1f}" cy="{dy}" r="16" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="4 3"/>')
t(bx,1800,'Gold: 14 medals in 2022. Dashed: +8 with a typical home',15,SAN,400,MID)
t(bx,1820,'bonus. A simple projection, not a forecast.',15,SAN,400,MID)
rule(1880,1)
t(M,1910,'Medal share = a country’s medals ÷ all medals at those Games; team events counted once. Bonus = share at home ÷ average share in the',14,SAN,400,MID)
t(M,1930,'two previous Games of the same season (47 hosts). Source: Olympic Summer &amp; Winter Games 1896–2022, Kaggle (piterfm). AI-assisted draft.',14,SAN,400,MID)
o.append('</svg>')
open('outputs/explorations/page_crisp.svg','w').write('\n'.join(o))
