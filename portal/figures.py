"""Language-specific, self-contained diagrams. All experimental bars use frozen rows."""
import json
from pathlib import Path
from art import svg, text

ROOT=Path(__file__).resolve().parents[1]
SCORES=json.loads((ROOT/'v13/scores.json').read_text())
EP=json.loads((ROOT/'06-Time-and-Space/examples.json').read_text())['recurrence']
REV=json.loads((ROOT/'v13/examples.json').read_text())['revision']
INK='#101c38'
CYAN='#70defe'
LILAC='#c5afff'
MUTE='#c1cfea'
LANGS=('en','ro','de')
NAMES=[
    ('Current only','Journal','ATMS-style','Sequential','Minimax','MIDE','No expiry','No alternative'),
    ('Doar prezent','Jurnal','Tip ATMS','Secvențial','Minimax','MIDE','Fără expirare','Fără alternativă'),
    ('Nur aktuell','Journal','ATMS-artig','Sequenziell','Minimax','MIDE','Ohne Ablauf','Ohne Alternative')]
def panel(h):
    return f'<rect width="600" height="{h}" rx="14" fill="{INK}"/>'

def line(x,y,u,v,color=MUTE,width=2,dash=''):
    return f'<path d="M{x} {y}L{u} {v}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash or "none"}"/>'

def tx(x,y,s,size=19,color='white',anchor='start'):
    return text(x,y,str(s),size,color,f'text-anchor="{anchor}"')

def dot(x,y,color,fill=INK,r=6):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="3"/>'

def build(i,lang):
    def tr(en,ro,de):
        return (en,ro,de)[i]
    def save(name,height,title,body):
        svg(f'{name}-{lang}',600,height,title,panel(height)+body)
    title=tr("Correct decisions","Decizii corecte","Richtige Entscheidungen")
    b=tx(22,34,title,23)+tx(576,34,tr('60 ticks','60 de pași','60 Schritte'),19,MUTE,'end')
    for n in (0,20,40,60):
        b+=line(240+5*n,74,240+5*n,438,'#3a4a72',1)+tx(240+5*n,65,n,16,MUTE,'middle')
    for k,(a,row) in enumerate(SCORES['arms'].items()):
        y=96+k*46
        v=row['correct']
        c=CYAN if a=='F' else LILAC if a=='E' else '#94abdb'
        b+=tx(22,y+6,a,19,c)+tx(56,y+6,NAMES[i][k],18)
        b+=f'<rect x="240" y="{y-10}" width="{5*v}" height="20" rx="3" fill="{c}"/>'
        b+=tx(579,y+6,v,19,'white','end')
    save('pilot',454,title,b)
    title=tr('Access and confirmation','Acces și confirmare','Zugang und Bestätigung')
    b=tx(24,34,title,23)
    x=lambda t:44+62*t
    b+=line(x(0),112,563,112,'#778dbb',3)
    for n in range(9):
        b+=line(x(n),100,x(n),121,'#8a9ab9',1)+tx(x(n),149,n,18,MUTE,'middle')
    labels=tr(['Missed','Confirmed','Open'],['Ratată','Confirmată','Deschisă'],['Verpasst','Bestätigt','Offen'])
    for j,r in enumerate(EP['episodes']):
        a=x(r["start"])
        c=x(r["end_exclusive"]) if r["end_exclusive"] is not None else 568
        b+=line(a,112,c,112,CYAN,6)+dot(a,112,CYAN,CYAN)
        if j<2:
            b+=dot(c,112,CYAN)
        else:
            b+=tx(566,120,'›',30,CYAN)
        b+=tx((a+c)/2 if j<2 else 538,79,labels[j],18,CYAN,'middle')
    p=x(EP['episodes'][1]['confirmation'])
    b+=line(p,91,p,123,'white',2)+dot(p,112,'white','white',4)
    b+=dot(38,185,CYAN,CYAN)+tx(55,191,tr("Start","Început","Beginn"),16)+dot(185,185,CYAN)
    b+=tx(200,191,tr('Excluded end','Final exclus','Ende exkl.'),16)+dot(401,185,'white','white',4)
    b+=tx(415,191,tr("Evidence","Dovadă","Beleg"),16)
    save('windows',214,title,b)
    title=tr('Who can reach the goal?','Cine poate atinge ținta?','Wer erreicht das Ziel?')
    b=tx(24,35,title,23)
    for j,tag in enumerate(['O','L']):
        y=98+78*j
        b+=tx(26,y+7,tag,23,MUTE)
        for a,c in [(106,282),(282,473)]:
            enabled=not(j==0 and a==282)
            color=CYAN if enabled else '#acb4ce'
            b+=line(a+20,y,c-23,y,color,3,'' if enabled else '6 7')
            if enabled:
                b+=f'<path d="M{c-33} {y-6}l11 6 -11 6" fill="none" stroke="{CYAN}" stroke-width="3"/>'
        for x1,s in [(106,'s'),(282,'x'),(473,'E')]:
            b+=dot(x1,y,CYAN if j or s!='E' else MUTE,INK,18)+tx(x1,y+6,s,18,'white','middle')
    b+=line(372,66,372,131,LILAC,3)+tx(372,106,'×',26,LILAC,'middle')
    b+=tx(24,236,tr('O   restricted observer','O   observator limitat','O   begrenzter Beobachter'),17,CYAN)
    b+=tx(575,236,tr('L   reference model','L   model de referință','L   Referenzmodell'),17,MUTE,'end')
    save('frontier',260,title,b)
    title=tr('Why the verdict changes','De ce se schimbă verdictul','Warum das Urteil wechselt')
    b=tx(24,34,title,23)
    labels=tr(['No proof','Two proofs','Backup only','Expired'],['Fără dovadă','Două probe','Doar rezerva','Expirat'],['Kein Beleg','Zwei Belege','Nur Reserve','Abgelaufen'])
    for j,row in enumerate(REV[:4]):
        t=row["tick"]
        center=78+j*147
        if j<3:
            b+=line(center,95,center+147,95,'#8fa6cd')
        color=CYAN if row['K']['A']=='CONFIRMED_TRUE' else LILAC
        b+=dot(center,95,color,INK,23)+tx(center,102,len(row["supports"].get("A",[])),21,color,'middle')
        b+=tx(center,149,labels[j],16,'white','middle')+tx(center,180,'t = '+str(t),17,MUTE,'middle')
    save('revision',208,title,b)
    title=tr('Two experiments','Două experimente','Zwei Experimente')
    b=tx(24,35,title,23)
    labs=tr([['Events','Policy','Decision'],['Advice','Qwen','Choice']],
            [['Evenimente','Politică','Decizie'],['Recomandare','Qwen','Alegere']],
            [['Ereignisse','Strategie','Entscheidung'],['Empfehlung','Qwen','Auswahl']])
    for j,items in enumerate(labs):
        c=[CYAN,LILAC][j]
        for k,label in enumerate(items):
            a=22+k*204
            y=64+j*80
            b+=f'<rect x="{a}" y="{y}" width="147" height="52" rx="10" fill="none" stroke="{c}" stroke-width="2"/>'
            b+=tx(a+73,y+32,label,17,c,'middle')
            if k<2:
                b+=tx(a+175,y+33,'→',26,'white','middle')
    save('architecture',221,title,b)
    title=tr('Research history','Istoria cercetării','Forschungsgeschichte')
    b=tx(24,34,title,23)+line(65,85,65,298,'#8fa6cd')
    names=tr(['Foundations','Diagnosis','Model evolution','Evidence','Time and revision'],
             ['Fundamente','Diagnosticare','Evoluția modelului','Dovezi','Timp și revizuire'],
             ['Grundlagen','Diagnose','Modellentwicklung','Evidenz','Zeit und Revision'])
    for j,label in enumerate(names):
        y=85+53*j
        b+=dot(65,y,CYAN if j==4 else LILAC,INK,8)+tx(98,y+7,'V'+str(9+j)+'.0',19,MUTE)+tx(193,y+7,label,20)
    save('history',335,title,b)


if __name__=='__main__':
    for i,lang in enumerate(LANGS):
        build(i,lang)
