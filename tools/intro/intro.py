import math, random, sys
random.seed(7)
CX, CY = 960, 540
def f(v): return f"{v:.1f}"

def rough_ring(r_out, r_in, n, jo, ji):
    pts_o=[]; pts_i=[]
    for k in range(n):
        a=2*math.pi*k/n
        ro=r_out+random.uniform(-jo,jo); ri=r_in+random.uniform(-ji,ji)
        pts_o.append((CX+ro*math.cos(a), CY+ro*math.sin(a)))
        pts_i.append((CX+ri*math.cos(a), CY+ri*math.sin(a)))
    d="M"+" L".join(f"{f(x)} {f(y)}" for x,y in pts_o)+" Z "
    d+="M"+" L".join(f"{f(x)} {f(y)}" for x,y in reversed(pts_i))+" Z"
    return d

def facets(r_out, r_in, n, fill_a, fill_b):
    # small angular rock facets for a crumpled look
    out=[]
    for k in range(n):
        a=random.uniform(0,2*math.pi); r=random.uniform(r_in+6,r_out-6)
        s=random.uniform(10,26)
        pts=[]
        for j in range(random.choice([3,4,5])):
            b=a*0+random.uniform(0,2*math.pi); rr=s*random.uniform(0.5,1)
            pts.append((CX+r*math.cos(a)+rr*math.cos(b), CY+r*math.sin(a)+rr*math.sin(b)))
        pts.sort(key=lambda p: math.atan2(p[1]-(CY+r*math.sin(a)), p[0]-(CX+r*math.cos(a))))
        # light from top-left: facets facing up-left lighter
        light = -math.cos(a+math.pi/4)
        col = fill_a if (light+random.uniform(-.6,.6))>0 else fill_b
        out.append(f'<path d="M{" L".join(f"{f(x)} {f(y)}" for x,y in pts)} Z" fill="{col}" opacity="{random.uniform(.45,.85):.2f}"/>')
    return "".join(out)

def fossil(x,y,s,rot):
    # small spiral fossil (ammonite) like the relief rosettes
    g=[f'<g transform="translate({f(x)} {f(y)}) rotate({rot}) scale({s})">']
    g.append('<circle r="10" fill="#B06A3C"/>')
    for r,c in [(10,"#6B3418"),(7,"#E2A274"),(4.5,"#6B3418"),(2.2,"#E2A274")]:
        g.append(f'<circle r="{r}" fill="none" stroke="{c}" stroke-width="1.3"/>')
    g.append('</g>'); return "".join(g)

def ammonite(x,y,s,rot):
    p=[]; 
    for k in range(0,260):
        t=k/40; r=2+t*5.2
        p.append((r*math.cos(t*1.0*math.pi), r*math.sin(t*1.0*math.pi)))
    d="M"+" L".join(f"{f(a)} {f(b)}" for a,b in p)
    ribs=[]
    for k in range(20,260,7):
        t=k/40; r=2+t*5.2; a=t*math.pi
        ribs.append(f'<line x1="{f(r*0.78*math.cos(a))}" y1="{f(r*0.78*math.sin(a))}" x2="{f(r*1.12*math.cos(a))}" y2="{f(r*1.12*math.sin(a))}"/>')
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({rot}) scale({s})" opacity="0.8">'
            f'<path d="{d}" fill="none" stroke="#7A3F1F" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#E8B486" stroke-width="2" stroke-linecap="round" transform="translate(-1 -1)"/>'
            f'<g stroke="#6B3418" stroke-width="1.4">{"".join(ribs)}</g></g>')

R_BASE_O, R_BASE_I = 432, 388
R_BODY_O, R_BODY_I = 392, 292
R_SH_O, R_SH_I = 300, 222
R_NECK_O, R_HOLE = 224, 125

svg=[f'<svg class="bottle-top" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" aria-label="The Drinkers Since bottle seen from directly above">']
svg.append('''<defs>
<radialGradient id="body" cx="0.42" cy="0.40" r="0.62"><stop offset="0.45" stop-color="#E9C08A"/><stop offset="0.75" stop-color="#C99260"/><stop offset="1" stop-color="#8C5530"/></radialGradient>
<radialGradient id="copper" cx="0.38" cy="0.34" r="0.7"><stop offset="0" stop-color="#E7A678"/><stop offset="0.55" stop-color="#A8613A"/><stop offset="1" stop-color="#5E2C16"/></radialGradient>
<radialGradient id="neck" cx="0.40" cy="0.36" r="0.65"><stop offset="0.5" stop-color="#E3A982"/><stop offset="0.8" stop-color="#B8754C"/><stop offset="1" stop-color="#6E3A20"/></radialGradient>
<radialGradient id="hole" cx="0.5" cy="0.5" r="0.5"><stop offset="0.78" stop-color="#000000"/><stop offset="0.93" stop-color="#0C0403"/><stop offset="1" stop-color="#2E1409"/></radialGradient>
<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="28"/></filter>
<filter id="softs" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6"/></filter>
</defs>''')
# cast shadow bottom-right
svg.append(f'<ellipse cx="{CX+40}" cy="{CY+46}" rx="452" ry="446" fill="#3A1A0A" opacity="0.28" filter="url(#soft)"/>')
# base rock band
svg.append(f'<path d="{rough_ring(R_BASE_O,R_BASE_I-6,150,10,4)}" fill="url(#copper)" fill-rule="evenodd"/>')
svg.append(facets(R_BASE_O,R_BASE_I,115,"#F0B88E","#5A2A14"))
for k in range(7):
    a=2*math.pi*k/7+0.4; svg.append(fossil(CX+410*math.cos(a), CY+410*math.sin(a), 1.4, k*40))
# body annulus with print lines
svg.append(f'<circle cx="{CX}" cy="{CY}" r="{R_BODY_O}" fill="url(#body)"/>')
for k in range(0,30):
    r=R_BODY_I+k*(R_BODY_O-R_BODY_I)/30
    svg.append(f'<circle cx="{CX}" cy="{CY}" r="{f(r)}" fill="none" stroke="#7A4A26" stroke-width="0.8" opacity="{0.10+0.08*(k%3==0):.2f}"/>')
# copper patina streaks on the body
for k in range(9):
    a=random.uniform(0,2*math.pi); r=random.uniform(R_BODY_I+10,R_BODY_O-10)
    svg.append(f'<ellipse cx="{f(CX+r*math.cos(a))}" cy="{f(CY+r*math.sin(a))}" rx="{random.uniform(14,40):.0f}" ry="{random.uniform(6,14):.0f}" transform="rotate({math.degrees(a)+90:.0f} {f(CX+r*math.cos(a))} {f(CY+r*math.sin(a))})" fill="#8A4A26" opacity="0.18" filter="url(#softs)"/>')
# ammonite relief on the side, seen foreshortened
svg.append(ammonite(CX-345, CY+40, 1.25, 200))
# ambient occlusion where bands meet the body
svg.append(f'<circle cx="{CX}" cy="{CY}" r="{R_SH_O+8}" fill="none" stroke="#3A1A0A" stroke-width="26" opacity="0.45" filter="url(#softs)"/>')
svg.append(f'<circle cx="{CX}" cy="{CY}" r="{R_BODY_O-10}" fill="none" stroke="#3A1A0A" stroke-width="22" opacity="0.35" filter="url(#softs)"/>')
# shoulder rock band
svg.append(f'<path d="{rough_ring(R_SH_O,R_SH_I,120,14,3)}" fill="url(#copper)" fill-rule="evenodd"/>')
svg.append(facets(R_SH_O,R_SH_I,100,"#F2BC92","#4E2410"))
for k in range(5):
    a=2*math.pi*k/5+1.1; svg.append(fossil(CX+262*math.cos(a), CY+262*math.sin(a), 1.6, k*70))
# neck with threads
svg.append(f'<circle cx="{CX+6}" cy="{CY+8}" r="{R_NECK_O+6}" fill="#2A1006" opacity="0.55" filter="url(#softs)"/>')
svg.append(f'<circle cx="{CX}" cy="{CY}" r="{R_NECK_O}" fill="url(#neck)"/>')
for k in range(7):
    r=R_NECK_O-6-k*9
    svg.append(f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="#6E3A20" stroke-width="2.2" opacity="0.55"/>')
    svg.append(f'<circle cx="{CX-1}" cy="{CY-1}" r="{r-3}" fill="none" stroke="#F3C29C" stroke-width="1.2" opacity="0.5"/>')
# lip
svg.append(f'<circle cx="{CX}" cy="{CY}" r="{R_HOLE+26}" fill="#E7B08A"/>')
svg.append(f'<circle cx="{CX}" cy="{CY}" r="{R_HOLE+26}" fill="none" stroke="#9A5A34" stroke-width="3"/>')
svg.append(f'<circle cx="{CX}" cy="{CY}" r="{R_HOLE+6}" fill="#B9764C"/>')
# opening
svg.append(f'<circle cx="{CX}" cy="{CY}" r="{R_HOLE}" fill="url(#hole)"/>')
svg.append('</svg>')
bottle="".join(svg)

# cap, 600x600 box centred: solid copper top like the printed cap, no text
C=300; RC=262; RT=RC-34
cap=[f'<svg class="cap-art" width="600" height="600" viewBox="0 0 600 600" xmlns="http://www.w3.org/2000/svg" aria-label="The solid copper cap of the bottle, seen from above">']
cap.append(f"""<defs>
<radialGradient id="capface" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#F0B78C"/><stop offset="0.55" stop-color="#CF8A5C"/><stop offset="0.85" stop-color="#A8623A"/><stop offset="1" stop-color="#874624"/></radialGradient>
<linearGradient id="bevel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F3C09A"/><stop offset="0.5" stop-color="#B26C42"/><stop offset="1" stop-color="#5A2812"/></linearGradient>
<radialGradient id="caprim" cx="0.5" cy="0.5" r="0.5"><stop offset="0.85" stop-color="#A9643C"/><stop offset="1" stop-color="#4E220F"/></radialGradient>
<clipPath id="topclip"><circle cx="{C}" cy="{C}" r="{RT}"/></clipPath>
<filter id="cs" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="pat" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5"/></filter>
</defs>""")
cap.append(f'<circle cx="{C+20}" cy="{C+24}" r="{RC}" fill="#2A1006" opacity="0.42" filter="url(#cs)"/>')
# ribbed side, seen from above as a notched edge with grooves
n=60; pts=[]
for k in range(n*2):
    a=math.pi*k/n; r=RC if k%2==0 else RC-10
    pts.append((C+r*math.cos(a), C+r*math.sin(a)))
cap.append(f'<path d="M{" L".join(f"{f(x)} {f(y)}" for x,y in pts)} Z" fill="url(#caprim)"/>')
for k in range(n):
    a=2*math.pi*k/n+math.pi/n
    cap.append(f'<line x1="{f(C+(RC-20)*math.cos(a))}" y1="{f(C+(RC-20)*math.sin(a))}" x2="{f(C+(RC-4)*math.cos(a))}" y2="{f(C+(RC-4)*math.sin(a))}" stroke="#3E1A0A" stroke-width="2.4" opacity="0.55"/>')
# raised rounded edge (bevel) around the flat top
cap.append(f'<circle cx="{C}" cy="{C}" r="{RC-16}" fill="url(#bevel)"/>')
# solid flat top
cap.append(f'<circle cx="{C}" cy="{C}" r="{RT}" fill="url(#capface)"/>')
g=[f'<g clip-path="url(#topclip)">']
# printed top-surface lines (diagonal infill), they make the spin readable
for k in range(-36,37):
    o=k*6.5
    g.append(f'<line x1="{f(C-300+o)}" y1="{f(C-300-o)}" x2="{f(C+300+o)}" y2="{f(C+300-o)}" stroke="#6E3418" stroke-width="1" opacity="0.16"/>')
# uneven copper paint: darker worn patches and bright gold flecks
random.seed(11)
for k in range(9):
    a=random.uniform(0,2*math.pi); r=random.uniform(20,RT-40)
    x=C+r*math.cos(a); y=C+r*math.sin(a)
    col=random.choice(["#6B3418","#7A3E1E","#F2C394","#EBB27F"])
    g.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{random.uniform(16,46):.0f}" ry="{random.uniform(8,22):.0f}" transform="rotate({random.uniform(0,180):.0f} {f(x)} {f(y)})" fill="{col}" opacity="{random.uniform(.22,.42):.2f}" filter="url(#pat)"/>')
for k in range(26):
    a=random.uniform(0,2*math.pi); r=random.uniform(10,RT-8)
    g.append(f'<circle cx="{f(C+r*math.cos(a))}" cy="{f(C+r*math.sin(a))}" r="{random.uniform(1.2,3.2):.1f}" fill="{random.choice(["#4A1E0C","#FFD9B5"])}" opacity="0.5"/>')
g.append('</g>')
cap.append("".join(g))
cap.append(f'<circle cx="{C}" cy="{C}" r="{RT}" fill="none" stroke="#7A3A1A" stroke-width="2" opacity="0.6"/>')
cap.append('</svg>')
capsvg="".join(cap)

COVER="/_blob/63eb0199eefd591f548beba151e8c062"
still=f"""<section id="intro" class="intro">
<div class="layer">
{bottle}
</div>
<div class="bottlecap cap-box">
{capsvg}
</div>
<aside>The bottle from above, cap on. Click once: everything plays on the next slide, from the cap spinning off to the cover.</aside>
</section>
"""
play=f"""<section id="intro-play" class="intro">
<div class="layer dive">
{bottle}
</div>
<div class="bottlecap cap-box unscrew">
{capsvg}
</div>
<img class="bleed arrive" src="{COVER}" alt="Drinkers Since cover: gold wordmark with an ammonite fossil beside the copper-finished bottle, with the course and team names">
<aside>Plays by itself: the cap spins, pops off and moves right, the camera dives into the opening, and the cover rises out of the dark. ~6.5 s. Next click goes to Video 1.</aside>
</section>
"""
out=sys.argv[1]
open(out+'/intro.html','w').write(still)
open(out+'/intro-play.html','w').write(play)
print(len(bottle), len(capsvg))
