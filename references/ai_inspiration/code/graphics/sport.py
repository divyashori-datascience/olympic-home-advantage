import json,math
rows=json.load(open('data/chart_ready/hosts.json'))['rows']
c=[x for x in rows if x['boost_vs_before_x'] is not None]
W,H=1414,2000
INK='#111111';PAPER='#FFFFFF';GOLD='#E3B23C';RING='#9C7415';RED='#D52B1E';TEAL='#1F6F8B';SLATE='#5E6B7A';GREY='#B9B4AA'
F='Anton';I='Inter';S='Inter';O='Oswald'
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Newspaper page: The home bonus. Three stadium scenes show medal share before, at and after home Games (1.0, 1.6, 0.8). Small multiples compare Summer, Winter and Switzerland.">',f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
def t(x,y,s,size,font=I,w=400,fill=INK,anchor='start',extra=''):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>')
# masthead
o.append(f'<rect width="{W}" height="128" fill="{INK}"/>')
o.append(f'<path d="M70,40 L232,40 L218,88 L56,88 Z" fill="{RED}"/>')
t(84,76,'OLYMPICS',30,F,400,'#FFFFFF',extra='letter-spacing="1.5"')
t(256,72,'DATA STORY · HOST NATIONS 1904–2022',22,O,500,'#FFFFFF',extra='letter-spacing="2.5"')
t(W-70,72,'ISSUE 12 · DEC 2026',20,O,500,'#9A9A9A','end',extra='letter-spacing="2"')
t(70,300,'THE <tspan fill="#D52B1E">HOME</tspan> BONUS',168,F,400,INK,extra='letter-spacing="-1"')
t(70,358,'Hosting the Olympics makes a nation win a far bigger share of the medals.',25,S,400,'#333')
t(70,394,'Four years later, the effect is gone. What would a Swiss 2038 Games bring?',25,S,400,'#333')
t(70,436,'WORDS &amp; GRAPHICS: DIVYA',16,O,600,SLATE,extra='letter-spacing="2.5"')
def num(x,y,val,size,fill,anchor='start'):
    v=val.replace('×','')
    t(x,y,f'{v}<tspan font-family="Inter" font-weight="700" font-size="{size*0.6:.0f}" dx="3">×</tspan>',size,F,400,fill,anchor)
def head(y,num_,txt):
    o.append(f'<rect x="70" y="{y-36}" width="46" height="46" fill="{RED}"/>')
    t(93,y,num_,30,F,400,'#FFFFFF','middle')
    t(130,y,txt,40,F,400,INK,extra='letter-spacing="0.5"')
head(504,'1','WHAT HAPPENS WHEN A COUNTRY HOSTS')
t(70,538,'Medal share of a typical host nation. Medal area to scale; 1.0× = its average in the two previous Games.',18,I,400,SLATE)
# --- hero vignettes
def stadium(cx,base,w,mood):
    g=[]
    col={'before':('#C9D3DD','#9AA8B8','#7A8899'),'home':('#F4D9A6','#E3B23C','#B9822A'),'after':('#D5D8DC','#B4BAC2','#8D949D')}[mood]
    # bowl
    g.append(f'<path d="M{cx-w/2},{base} L{cx-w/2+18},{base-70} Q{cx},{base-96} {cx+w/2-18},{base-70} L{cx+w/2},{base} Z" fill="{col[1]}"/>')
    for k in range(3):
        yy=base-58+k*16
        g.append(f'<path d="M{cx-w/2+16+k*3},{yy} Q{cx},{yy-24+k*2} {cx+w/2-16-k*3},{yy}" fill="none" stroke="{col[0]}" stroke-width="5"/>')
    g.append(f'<rect x="{cx-w/2-6}" y="{base-4}" width="{w+12}" height="8" fill="{col[2]}"/>')
    # floodlights
    for sx in (-1,1):
        px=cx+sx*(w/2+10)
        g.append(f'<rect x="{px-2}" y="{base-150}" width="4" height="150" fill="{col[2]}"/>')
        g.append(f'<rect x="{px-14}" y="{base-162}" width="28" height="14" rx="2" fill="{col[2]}"/>')
        if mood=='home':
            g.append(f'<path d="M{px},{base-150} L{cx-sx*20},{base-40} L{cx+sx*30},{base-40} Z" fill="#FFF1C9" opacity="0.45"/>')
    if mood=='home':
        for k,fc in enumerate([RED,'#FFFFFF',RED,'#FFFFFF',RED]):
            fx=cx-80+k*40;fy=base-118+abs(k-2)*8
            g.append(f'<line x1="{fx}" y1="{fy}" x2="{fx}" y2="{fy+34}" stroke="{col[2]}" stroke-width="2"/><path d="M{fx},{fy} l24,6 l-24,8 Z" fill="{fc}" stroke="{RED}" stroke-width="1"/>')
        # crowd dots
        import random;random.seed(2)
        for _ in range(70):
            a=random.uniform(-0.9,0.9);yy=base-random.uniform(20,62)
            g.append(f'<circle cx="{cx+a*(w/2-30):.0f}" cy="{yy:.0f}" r="2.2" fill="{random.choice([RED,"#fff",INK,"#7A1A14"])}"/>')
    return ''.join(g)
def medal(cx,cy,r,fill=GOLD,ring=RING):
    return (f'<path d="M{cx-r*0.5},{cy-r-46} L{cx-r*0.18},{cy-r-46} L{cx+r*0.12},{cy-r+6} L{cx-r*0.22},{cy-r+6} Z" fill="{RED}"/>'
            f'<path d="M{cx+r*0.5},{cy-r-46} L{cx+r*0.18},{cy-r-46} L{cx-r*0.12},{cy-r+6} L{cx+r*0.22},{cy-r+6} Z" fill="#A81F16"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{ring}" stroke-width="{r*0.08:.1f}"/><circle cx="{cx}" cy="{cy}" r="{r*0.72:.1f}" fill="none" stroke="{ring}" stroke-width="2" opacity="0.7"/>')
scenes=[('before','BEFORE','1.0×','Normal level: average of the two previous Games',1.0,'#E8EDF2'),
        ('home','AT HOME','1.6×','Home crowd, home rules, home team: the bonus',1.6,'#FBEBD0'),
        ('after','AFTER','0.8×','One Games later, the hangover',0.82,'#ECEDEF')]
R=86;base=920;cxs=[70+200,W/2,W-70-200]
for (mood,lab,val,cap,v,dome),cx in zip(scenes,cxs):
    o.append(f'<path d="M{cx-205},{base} A205,205 0 0 1 {cx+205},{base} Z" fill="{dome}"/>')
    o.append(stadium(cx,base,250,mood))
    r=R*math.sqrt(v);my=base-225
    o.append(medal(cx,my+r*0.2,r))
    num(cx,my+r*0.2+r*0.2,val,r*0.62,'#4A3608','middle')
    o.append(f'<rect x="{cx-205}" y="{base+14}" width="410" height="40" fill="{RED if mood=="home" else SLATE}"/>')
    t(cx,base+43,f'{val}  {lab}',24,O,600,'#FFFFFF','middle',extra='letter-spacing="3"')
    t(cx,base+84,cap,18,I,400,'#444','middle')
# divider
o.append(f'<rect x="70" y="1026" width="{W-140}" height="3" fill="{INK}"/>')
head(1086,'2','DOES IT WORK EVERYWHERE?')
t(70,1118,'Each dot is one host. Circle area = typical home bonus of that group.',18,I,400,SLATE)
groups=[('SUMMER HOSTS','25 of 27 won more','1.7×',[x for x in c if x['game_season']=='Summer'],1.68,GOLD),
        ('WINTER HOSTS','17 of 20 won more','1.4×',[x for x in c if x['game_season']=='Winter'],1.42,'#7FB3CF'),
        ('SWITZERLAND','Its only comparable home Games','3.6×',[x for x in c if x['host_country']=='Switzerland'],3.56,RED)]
colw=(W-140-2*40)/3
for k,(lab,sub,val,lst,med,col) in enumerate(groups):
    x0=70+k*(colw+40)
    o.append(f'<rect x="{x0}" y="1140" width="{colw:.0f}" height="4" fill="{col}"/>')
    t(x0,1180,lab,26,O,600,INK,extra='letter-spacing="2.5"');t(x0,1206,sub,18,I,400,'#444')
    r=46*math.sqrt(med);cy=1300
    o.append(f'<circle cx="{x0+70}" cy="{cy}" r="{r:.1f}" fill="{col}" opacity="0.9"/>')
    o.append(f'<circle cx="{x0+70}" cy="{cy}" r="46" fill="none" stroke="{INK}" stroke-width="1.2" stroke-dasharray="3 3"/>')
    tx=x0+70+max(r,46)+24
    num(tx,cy+26,val,84,INK)
    t(tx,cy+58,'St. Moritz 1948' if lab=='SWITZERLAND' else 'typical bonus',16,I,400,SLATE)
    # dot grid
    lst=sorted(lst,key=lambda x:-x['boost_vs_before_x'])
    for i,x in enumerate(lst):
        dx=x0+14+(i%10)*(colw-20)/10;dy=1420+(i//10)*30
        up=x['boost_vs_before_x']>=1
        o.append(f'<circle cx="{dx:.1f}" cy="{dy}" r="10" fill="{col if up else GREY}"/>')
    if lab=='SWITZERLAND':
        dx=x0+14+(colw-20)/10
        o.append(f'<circle cx="{dx:.1f}" cy="1420" r="10" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="3 3"/>')
        t(dx+18,1426,'2038?',18,O,600,RED)
t(70,1516,'Dashed ring = 1.0×, no bonus. Grey dot = host that won a smaller share at home.',16,I,400,SLATE)
# bottom: article + 2038 box
o.append(f'<rect x="70" y="1546" width="{W-140}" height="3" fill="{INK}"/>')
art=['Across 47 home Games since 1904, 42 hosts won',
     'a bigger slice of the medals than usual. The typical',
     'host lands at 1.6 times its normal share – more in',
     'summer, a little less in winter. Bigger teams, home',
     'crowds and familiar venues all play a part. Yet the',
     'bonus does not last: one Games later most hosts',
     'fall back, often below where they started.']
t(70,1600,'A BONUS WITH AN EXPIRY DATE',34,F,400)
for i,l in enumerate(art): t(70,1640+i*30,l,19,S,400,'#222')
bx=760;o.append(f'<rect x="{bx}" y="1572" width="{W-70-bx}" height="300" fill="{INK}"/>')
t(bx+30,1622,'SWITZERLAND 2038?',38,F,400,'#FFFFFF')
t(bx+30,1654,'Switzerland won 14 medals in Beijing 2022. With a typical',18,I,400,'#DDDDDD')
t(bx+30,1678,'home bonus of 1.6×, that would be about <tspan font-weight="700" fill="#FFFFFF">22</tspan>.',18,I,400,'#DDDDDD')
for i in range(22):
    dx=bx+50+(i%11)*48;dy=1730+(i//11)*52
    if i<14: o.append(f'<circle cx="{dx}" cy="{dy}" r="20" fill="{GOLD}" stroke="{RING}" stroke-width="2"/>')
    else: o.append(f'<circle cx="{dx}" cy="{dy}" r="20" fill="none" stroke="#FF5A4E" stroke-width="2.5" stroke-dasharray="5 4"/>')
t(bx+30,1832,'Gold = 14 medals in 2022 · dashed = +8 with a typical home bonus.',15,I,400,'#BBBBBB')
t(bx+30,1852,'A simple projection, not a forecast.',15,I,400,'#BBBBBB')
o.append(f'<rect x="70" y="1906" width="{W-140}" height="3" fill="{INK}"/>')
t(70,1938,'Medal share = a country’s medals ÷ all medals at those Games; team events counted once. Bonus = share at home ÷ average share in the two previous Games of the same',15,I,400,SLATE)
t(70,1960,'season (47 hosts with data). Source: Olympic Summer &amp; Winter Games 1896–2022 (Kaggle, piterfm). Graphic: Divya, HSLU DVN HS26 · AI-assisted draft.',15,I,400,SLATE)
o.append('</svg>')
open('outputs/final/The_home_bonus_sports_A4.svg','w').write('\n'.join(o))
