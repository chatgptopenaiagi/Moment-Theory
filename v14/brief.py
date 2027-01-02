"""Two-page research note. ReportLab 5.2.0."""
from pathlib import Path
import json
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit

base=Path(__file__).parent
s=json.loads((base/'summary.json').read_text())
c=Canvas(str(base/'brief.pdf'),pagesize=(595,842),invariant=1)
c.setTitle('Moment Theory V14.0 | Adversarial validation')
c.setAuthor('Moment Theory research project')


def label(x,y,msg,size=11,font='Helvetica',color='#142943'):
    c.setFillColor(HexColor(color))
    c.setFont(font,size)
    c.drawString(x,y,msg)


def start(n,title):
    global y
    label(48,789,'MOMENT THEORY     /     V14.0     +     RESEARCH NOTE                                      0'+str(n)+'   /   02',10,'Helvetica-Bold','#205E8F')
    label(48,739,title,25,'Times-Bold')
    label(48,711,'Mihai-Bogdan Simion  /  Founder and Concept Originator',11)
    label(48,37,'github.com/chatgptopenaiagi/Moment-Theory     /     v14     /     Protocol 907b103     /     Exploratory',9)
    y=669


def block(title,msg):
    global y
    label(48,y,title,13,'Helvetica-Bold','#285BAC')
    y-=22
    for line in simpleSplit(msg,'Times-Roman',12,492):
        label(48,y,line,12,'Times-Roman')
        y-=16
    y-=17
    assert y>43


start(1,'When is evidence worth refreshing?')
block('Problem and scope','A route can open before an observer knows it. A verdict can persist after closure. Moment Theory studies the timing of those changes. MIDE is one experimental implementation. The founder’s broader intuition about physical scales remains philosophical.')
block('Order of the cuts','For a fixed target, observer, scope and horizon let F denote feasible times, A accessible times and K times of positive current confirmation. If executable plans are admissible and confirmations are sound, K is contained in A and A in F. Greatest lower bounds therefore satisfy inf F <= inf A <= inf K. A false report at zero with access beginning at one violates the second inequality. On (2,4] the lower bound is never reached. Subtract only identified onsets from the same episode.')
block('Prior work','Truth maintenance (Doyle, 1979), assumption environments (de Kleer, 1986) and model-based diagnosis (de Kleer and Williams, 1987) already address reasons, alternatives and fault isolation. Temporal databases distinguish valid and transaction times. The integration here is a test design. The order argument uses standard mathematics. See PRIOR.md for sources and boundaries.')
block('Design','The V13 journal used 3 reads against 19 for MIDE. V14 pairs nine restricted policies across 30 new jobs of 24 ticks in five families and eleven resource regimes. A tenth oracle supplies the hidden truth. A correct assertion earns one point. Errors and abstentions earn none. The matched-use control forces ten readings on identical ticks. The 5 ms condition discards an overrun. Timing depends on the host.')
block('Statistical scope','The six contrasts were recorded in local Git before final runs. Descriptive intervals resample whole jobs within families 2,000 times. Fixtures are constructed, not population draws. The conflict stratum has only six jobs. The evaluator has a separate interface in the same process. External replication is pending.')
c.showPage()
start(2,'The budget changes the ranking')
label(48,y,'Correct of 720 scheduled decisions per policy',13,'Helvetica-Bold','#285BAC')
y-=26
for col,x in zip(['Policy','Ten forced','5 ms','Cap 10','Errors at cap 10'],[48,200,300,372,448]):
    label(x,y,col,10,'Helvetica-Bold')
for a,name in zip('ABCDEFGHI',['Journal','Expiry journal','Adaptive journal','Sequential','ATMS-style','One-step minimax','MIDE, no expiry','MIDE','Lite']):
    y-=16
    label(48,y,a+'   '+name,10)
    for m,x in zip(['forced','time','10'],[200,300,372]):
        label(x,y,str(s['totals'][m][a]['correct']),10)
    label(448,y,str(s['totals']['10'][a]['errors']),10)
y-=34
block('Where the comparison failed','Expiry reduced wrong carryover by 4.23 per job [3.90, 4.53]. H gained 1.70 correct answers over B [1.33, 2.07] with ten forced reads. Against C in conflict cases the gain was 0 [-0.50, 0.50]. Under the time limit H missed 212 ticks. At cap ten the aggressive A journal made more correct assertions and far more errors. Four logical fixtures distinguish evidence failures by construction.')
block('Semantic readout','Qwen3-4B selected semantic answers in three cyclic positions and two wordings. Correct advice raised hits from 8 to 11 out of 18. Five of six triples were stable in each arm. The registered pilot criterion passed. Only three distinct cases were tested. A plain adviser supplying the same answers could explain the effect.')
block('Cost and next test','At cap ten the simulated margin was 2.40 units per job [1.67, 3.07] after assumed overhead. H used more measured machine time than B. Human savings and energy remain unknown. V15 should vary error prices and compare equivalent advisers under controlled hardware loads. No general superiority or physical validation follows.')
c.save()
