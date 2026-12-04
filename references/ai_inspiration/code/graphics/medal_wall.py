import json,math
rows=json.load(open('data/chart_ready/hosts.json'))['rows']
c=sorted([x for x in rows if x['boost_vs_before_x'] is not None],key=lambda x:-x['boost_vs_before_x'])
short={'Garmisch-Partenkirchen':'Garmisch','Cortina d\'Ampezzo':'Cortina','Salt Lake City':'Salt Lake'}
RED='#C8322B';ICE='#5B8DB8';K=14;H=100
def medal(cx,cy,r,fill,ring,rib):
    t=cy-r
    return (f'<polygon points="{cx-10},{t-17:.1f} {cx-3},{t-17:.1f} {cx+2},{t+3:.1f} {cx-5},{t+3:.1f}" fill="{rib}"/>'
            f'<polygon points="{cx+10},{t-17:.1f} {cx+3},{t-17:.1f} {cx-2},{t+3:.1f} {cx+5},{t+3:.1f}" fill="{rib}" opacity="0.8"/>'
            f'<circle cx="{cx}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{ring}" stroke-width="{max(2,r/9):.1f}"/>'
            f'<circle cx="{cx}" cy="{cy:.1f}" r="{r*0.68:.1f}" fill="none" stroke="{ring}" stroke-width="1" opacity="0.6"/>')
tiles=[]
for x in c:
    b=x['boost_vs_before_x'];r=round(K*math.sqrt(b),1);up=b>=1
    fill,ring=('#E2B53E','#A57D16') if up else ('#D9D6D0','#9A958C')
    rib=RED if x['game_season']=='Summer' else ICE
    cx,cy=59,H-2-r
    swiss=x['host_country']=='Switzerland'
    big=r>=24
    inner=f'<text x="{cx}" y="{cy+r*0.2:.1f}" text-anchor="middle" font-family="Fraunces" font-weight="900" font-size="{r*0.55:.0f}" fill="#5A430A">{b:.1f}×</text>' if big else ''
    svg=f'<svg width="118" height="{H}" viewBox="0 0 118 {H}" aria-hidden="true">{medal(cx,cy,r,fill,ring,rib)}{inner}</svg>'
    name=short.get(x['city'],x['city'])
    lab_col='#161616' if up else '#8A2A22'
    val='' if big else (f'<br><b>{b:.1f}×</b>' if up else f'<br><b>{b:.2f}×</b>')
    border='outline:2px solid #C8322B;outline-offset:-2px;' if swiss else ''
    tiles.append(f'<div style="display:flex;flex-direction:column;align-items:center;{border}"><div>{svg}</div><div style="font-size:11.5px;line-height:1.25;text-align:center;color:{lab_col}">{name} ’{str(x["game_year"])[2:]}{val}</div></div>')
r=round(K*math.sqrt(1.6),1);cx,cy=59,H-2-r
svg=(f'<svg width="118" height="{H}" viewBox="0 0 118 {H}" aria-hidden="true"><circle cx="{cx}" cy="{cy:.1f}" r="{r}" fill="none" stroke="#C8322B" stroke-width="2.5" stroke-dasharray="5 4"/>'
     f'<text x="{cx}" y="{cy+9:.1f}" text-anchor="middle" font-family="Fraunces" font-weight="900" font-size="26" fill="#C8322B">?</text></svg>')
tiles.append(f'<div style="display:flex;flex-direction:column;align-items:center;background:#FBE9E7"><div>{svg}</div><div style="font-size:11.5px;line-height:1.25;text-align:center;color:#C8322B"><b>Switzerland ’38?</b><br>typical 1.6×</div></div>')
grid='\n'.join(tiles)
def lg(b,fill,ring,txt):
    r=round(K*math.sqrt(b),1);w=int(2*r+6);h=int(2*r+22)
    return f'<div style="display:flex;align-items:center;gap:6px"><svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">{medal(r+3,r+20,r,fill,ring,"#999")}</svg><span>{txt}</span></div>'
legend=lg(1,'#E2B53E','#A57D16','1× = same as before')+lg(3,'#E2B53E','#A57D16','3× bigger share at home')+lg(0.8,'#D9D6D0','#9A958C','worse at home')
html=open('src/graphics/medal_wall_template.html').read().replace('%LEGEND%',legend).replace('%GRID%',grid)
open('outputs/explorations/Main.dc.html','w').write(html);print(len(html))
