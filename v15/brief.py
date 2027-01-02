"""Two-page research note. ReportLab 5.2.0."""
from pathlib import Path
import json
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit

base=Path(__file__).parent
s=json.loads((base/'summary.json').read_text())
c=Canvas(str(base/'brief.pdf'),pagesize=(595,842),invariant=1)
c.setTitle('Moment Theory V15.0 | Economic accessibility')
c.setAuthor('Moment Theory research project')


def label(x,y,msg,size=11,font='Helvetica',color='#142943'):
    c.setFillColor(HexColor(color))
    c.setFont(font,size)
    c.drawString(x,y,msg)


def start(n,title):
    global y
    label(48,789,'MOMENT THEORY     /     V15.0     +     RESEARCH NOTE                                      0'+str(n)+'   /   02',10,'Helvetica-Bold','#205E8F')
    label(48,739,title,25,'Times-Bold')
    label(48,711,'Mihai-Bogdan Simion  /  Founder and Concept Originator',11)
    label(48,37,'github.com/chatgptopenaiagi/Moment-Theory     /     v15     /     Protocol d899525     /     Exploratory',9)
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


start(1,'Economic accessibility under constraints')
block('Question','When can an observer cross a net-worth threshold? We distinguish the existence of a mechanism, the resources to use it, current evidence and the actual crossing. A person holding a million euros of illiquid assets and no cash can already meet the wealth target while lacking a single liquid euro for enrollment.')
block('Model','Net worth equals cash plus other assets less liabilities. For effective annual return R, let q=(1+R)^(1/12). Monthly end deposits P produce C(n)=C(0)q^n+P(q^n-1)/(q-1), with C(0)+nP at zero return. At 5 percent, 10000 EUR and 1500 per month cross one million at month 317. That includes 485500 of own funding. Inflation changes the purchasing-power threshold.')
block('Conditional scenarios','At 360 months, the favorable and moderate scenarios hit in months 271 and 348. Adverse and crisis scenarios miss. In 1000 correlated synthetic paths, 615 hit (Wilson 95 percent interval 58.45 to 64.47 percent). A zero observed shortfall count does not certify safety. Assumptions are uncalibrated. The interval captures only simulation sampling uncertainty.')
block('Economic interpretation','Successful training can bring a crossing inside 300 months, at month 290. The time-limited observer cannot enroll. Such examples establish existence within a catalog. They do not predict career income. The earlier MICRO study matched a conventional spreadsheet on all twelve decisions. Its negative adoption finding is preserved.')
block('Context','Saving, human capital, real options and multiobjective decisions have extensive precedents (Modigliani, Becker, Dixit and Pindyck, Markowitz). The contribution tested here is integration with evidence expiry. See PRIOR.md for the comparison. Six Lean checks establish limited formal claims. No originality or empirical financial validation is inferred.')
c.showPage()
start(2,'Simple evidence renewal matched MIDE')
block('Design','Protocol d899525 preceded scoring. Thirty jobs of twelve monthly decisions each compare a conditional income route with a zero-return target. Four of five gates are current. One can be queried. Repeated forced and optional conditions separate opportunity from consumption. The complete-information comparison is intentionally simple.')
label(48,y,'Policy',11,'Helvetica-Bold')
for x,t in [(240,'Correct /360'),(348,'Reads'),(425,'Matched us/job')]:
    label(x,y,t,10,'Helvetica-Bold')
for a,row in s['optional'].items():
    y-=16
    for x,v in [(48,a),(240,row['correct']),(348,row['reads']),(425,round(s['matched'][a]['median_ns']/1000,1))]:
        label(x,y,str(v),10)
y-=32
block('Reading the table','First two counts use optional reads. The last column is the median in microseconds under matched information. All matched scores were perfect. Expiry journal B, full H and Lite I had identical optional accuracy and reads. A ignores expiry. Its eight positive carryovers disappeared under B. H beat static probing by 2.4 correct answers per job, but tied the simple journal and took longer.')
block('AI control','On eight synthetic cash checks the local Qwen3 model scored four, while arithmetic and the checked hybrid each scored eight. The hybrid retained inference cost. Neither human comparison was run. No evidence of increased sales or reduced labor cost follows.')
block('Limitations and next test','Larger hidden sets, calibrated shocks, paid maintenance, human consent and independent replication are required for stronger conclusions. The machine study is too small for broad claims. The experiment is a research simulation without transactions.')
c.save()
