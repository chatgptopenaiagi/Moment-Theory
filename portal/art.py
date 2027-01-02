"""Original vector artwork. Decorative geometry carries no experimental data."""
from math import sin,cos,pi
from random import Random
from pathlib import Path
from html import escape
OUT=Path(__file__).resolve().parents[1]/'docs/assets'


def svg(name,w,h,title,body):
    (OUT/(name+'.svg')).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title">
<title id="title">{escape(title)}</title>
{body}</svg>\n''')


def text(x,y,s,size=20,fill="#f4f7ff",attrs=""):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="Arial, sans-serif" font-size="{size}" {attrs}>{escape(s)}</text>\n'


defs='''<defs>
<linearGradient id="s"><stop stop-color="#5edbff"/><stop offset=".43" stop-color="#c3dfff"/><stop offset=".64" stop-color="#8879ff"/><stop offset="1" stop-color="#dfa6ff"/></linearGradient>
<radialGradient id="a"><stop stop-color="#124c97" stop-opacity=".66"/><stop offset="1" stop-color="#041124" stop-opacity="0"/></radialGradient>
<radialGradient id="b"><stop stop-color="#5e2baf" stop-opacity=".69"/><stop offset="1" stop-color="#281851" stop-opacity="0"/></radialGradient>
<radialGradient id="n"><stop stop-color="white"/><stop offset=".2" stop-color="#a7d3ff" stop-opacity=".9"/><stop offset="1" stop-color="#ab97ff" stop-opacity="0"/></radialGradient>
</defs>'''


def point(t,u):
    x=(248+u*19)*sin(t)+18*u*cos(3*t)
    y=(104+23*u)*sin(2*t)+u*16*cos(t)-x*.14
    return x,y


def path(u):
    # Cubic segments approximate each twisted strand.
    def pos(t,scale=0):
        a=point(t,u)
        b=point(t+.0001,u)
        return ' '.join(f'{x+(y-x)*scale*10000:.1f}' for x,y in zip(a,b))
    h=pi/8
    d='M'+pos(0)
    for i in range(16):
        d+=f'C{pos(i*h,h/3)} {pos((i+1)*h,-h/3)} {pos((i+1)*h)}'
    return d+'Z'


def knot():
    content='<g fill="none" stroke="url(#s)">'
    for i in range(-18,19):
        content+=f'<path d="{path(i/18)}" stroke-width="{1.9 if i%9==0 else .86}" opacity="{.9 if i%9==0 else .61}"/>'
    content+='</g>'
    for t in [.47,1.63,2.19,3.73,4.81,5.93]:
        x,y=point(t,0)
        content+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="url(#n)"/><circle cx="{x:.1f}" cy="{y:.1f}" r="3.3" fill="white"/>'
    return content


def canvas(w,h,x,y,scale):
    rng=Random(13)
    b=defs+f'<rect width="{w}" height="{h}" fill="#060d20"/>'
    b+=f'<g transform="translate({x} {y}) scale({scale})"><circle cx="-151" cy="4" r="332" fill="url(#a)"/><circle cx="165" cy="-30" r="310" fill="url(#b)"/>'
    for i in range(270):
        b+=f'<circle cx="{rng.randint(-408,409)}" cy="{rng.randint(-320,320)}" r="{rng.choice([.55,.85,1.2])}" fill="#c0ceff" opacity="{rng.choice([.25,.5,.78])}"/>'
    b+='<g stroke="#a9baff" fill="none" stroke-opacity=".23">'
    for i in (163,201,243,282):
        b+=f'<circle r="{i}" stroke-dasharray="2 6"/>'
    b+='<path d="M-365 0H365M0 -287V287" stroke-dasharray="8 6"/><ellipse rx="334" ry="105" transform="rotate(-23)"/></g>'
    b+=knot()+'</g>'
    return b


def art():
    svg('logo',120,120,'Moment Theory',defs+'''<rect x="1" y="1" width="118" height="118" rx="29" fill="#09142e" stroke="#736df2" stroke-width="2"/>
<g transform="rotate(-10 60 60)" fill="none" stroke="url(#s)" stroke-width="7.5"><path d="M60 60 C36 19 14 34 14 60S36 101 60 60 S106 19 106 60 S84 101 60 60Z"/></g>
<circle cx="61" cy="60" r="5" fill="white"/>''')
    svg('orbit',720,520,'Moment Theory',canvas(720,520,360,260,1.15))
    for name,w,h in [('banner',1400,430),('social',1280,640)]:
        b=canvas(w,h,w*.742,h*.5,w/1330)
        b+=f'<path d="M68 {h/2-102}h56" stroke="#68d5ff" stroke-width="3"/>'
        b+=text(141,h/2-95,'RESEARCH    /    V15.0',22,'#aadfff','letter-spacing="4"')
        b+=text(64,h/2+7,'MOMENT THEORY',w*.049,'white','font-weight="bold" letter-spacing="1"')
        b+=text(69,h/2+73,'Accessibility, time and knowledge',w*.022,'#c5cfee')
        if name=='social':
            b+=text(69,h/2+166,'Mihai-Bogdan Simion',25,'#c5cfee')
        svg(name,w,h,'Moment Theory · V15.0 · Accessibility, time and knowledge',b)


if __name__=='__main__':
    art()
