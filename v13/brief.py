"""Build the two-page note with ReportLab (tested on 5.2.0)."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.lib.pagesizes import A4

c=Canvas(str(Path(__file__).with_suffix(".pdf")),pagesize=A4,invariant=1)
c.setTitle("Moment Theory V13.0 | Temporal accessibility and evidence revision")
c.setAuthor("Moment Theory research project")
ink="#142C43"
teal="#036B68"
pale="#E6F4F1"
W,H=A4


def label(x,y,s,size=10,font="Helvetica",color=ink):
    c.setFillColor(HexColor(color))
    c.setFont(font,size)
    if c.stringWidth(s,font,size)>W-35-x:
        raise ValueError(s)
    c.drawString(x,y,s)


def bar(y,h,color):
    c.setFillColor(HexColor(color))
    c.rect(47,y,W-94,h,fill=1,stroke=0)


def header(page,title):
    label(47,797,"MOMENT THEORY     /     V13.0     /     RESEARCH NOTE",10,"Helvetica-Bold",teal)
    label(460,797,"01 JAN 2027",10)
    bar(784,1,teal)
    label(47,748,title,23,"Helvetica-Bold")
    label(47,725,"Founder and Concept Originator  /  Mihai-Bogdan Simion",11)
    bar(54,1,teal)
    label(47,35,"github.com/chatgptopenaiagi/Moment-Theory   /   v13",9)
    label(513,35,f"{page} / 2",9)
    return 697


def section(y,title,text):
    label(47,y,title,13,"Helvetica-Bold",teal)
    y-=19
    for line in simpleSplit(text,"Times-Roman",11.6,W-96):
        label(47,y,line,11.6,"Times-Roman")
        y-=14.6
    return y-11


def box(y,one,two):
    bar(y-33,48,pale)
    label(57,y-3,one,11,"Helvetica-Bold")
    label(57,y-21,two,10)
    return y-56


def finish(y):
    print("remaining points",y-48)
    if y<48:
        raise ValueError("overflow")
    c.showPage()


y=header(1,"When does a route become accessible?")
y=section(y,"Question and scope","An observer may learn about an opportunity only after it has closed. A later opening can make an obsolete proof look timely. We ask how to assign evidence to the correct episode and how to compare diagnosis policies when the truth changes. MIDE is the experimental instrument. Claims about physical reality require separate validation.")
y=section(y,"Three properties, three evidence states","Fix an event E, an observer O, a starting configuration and a success criterion. F denotes the existence of a feasible plan in the reference system. A restricts the plans to those available to O. U requires an accessible plan that meets a specified comparison with alternatives. Each has its own evidence state: confirmed true, confirmed false, unknown, conflicting or stale. Under nested permissions, A implies F. Computed access in an incomplete model cannot by itself establish either real property.")
y=box(y,"W = { t >= t0 : A(E,O,t) = 1 }     /     threshold = inf W","An earliest accessible time exists only if the set contains its infimum.")
y=section(y,"A boundary, a first hit and an observation","The window (2,5] has threshold 2 and no earliest element. A singleton has zero duration but admits a hit. Natural ticks admit a first hit for any nonempty set. Observation beginning inside a window left-censors its physical onset. A true episode without confirmation before closure is missed. If observation stops before closure, the wait remains censored.")
y=section(y,"Delay with explicit assumptions","For matched finite onsets, let R mark feasibility, A agent access and K sound confirmation of present access. The identity K - R = (A - R) + (K - A) is elementary. If exactly one onset occurs after a negative observation at 2 and by a positive probe at 5, validation at 6 gives a knowledge delay in [1,4). A forecast or a report about an expired episode cannot be substituted for current confirmation.")
y=section(y,"Prior art and contribution boundary","Doyle (1979) and de Kleer (1986) established justification maintenance and alternative assumption environments. De Kleer and Williams (1987, 1989) studied multiple faults and behavioral modes. Event Calculus and first-passage analysis already treat changes and hitting times. The engineering question is whether combining these ideas with revision costs and episode-specific scoring improves decisions. Originality remains undetermined.")
finish(y)
y=header(2,"Do revised beliefs improve decisions?")
y=section(y,"Exploratory design","Before execution we specified five directional tests against a journal baseline: shorter penalized delay, less reuse after loss, fewer wasted attempts, maintained accuracy and competitive cost. Ten synthetic jobs of six ticks each used access rule (p AND q) OR r. Eight policies received the same public events and at most one offered read per tick. The evaluator retained the simulated truth. Each opening missed entirely cost its observable length in the delay score.")
bar(y-7,22,ink)
for x,t in zip([56,230,307,380,462],["Policy","Correct","Reuse","Reads","Wall ms"]):
    label(x,y,t,10,"Helvetica-Bold","#FFFFFF")
for i,row in enumerate([("Latest journal","41 / 60","8","3","1.092"),
                         ("Restricted ATMS-style","50 / 60","0","19","1.440"),
                         ("One-step minimax","51 / 60","0","19","1.810"),
                         ("MIDE","51 / 60","0","19","2.847"),
                         ("MIDE without expiry","41 / 60","8","3","2.394")]):
    y-=20
    if i%2==0:
        bar(y-6,20,pale)
    for x,t in zip([56,230,307,380,462],row):
        label(x,y,t,10)
y=section(y-30,"Episode accounting changes the interpretation","Both journal and MIDE had zero median delay among observed confirmations. The journal missed three of nine new episodes. MIDE confirmed all nine at their initial ticks. Penalized mean delays were 0.556 and 0 ticks. MIDE eliminated eight wasted attempts but made sixteen extra reads. One-step minimax matched MIDE with lower measured time. The cost screen failed, and full economic benefit remains unknown.")
y=section(y,"Uncertainty and a negative neural result","The paired accuracy difference versus the journal was +16.7 percentage points, with a descriptive job bootstrap interval of +5.0 to +28.3. Only ten designed jobs were sampled. In 160 separate greedy Qwen2.5-0.5B readouts the model picked the first position 152 times. Rotating options changed 72 of 80 actions. All policies yielded 5/20 correct readouts. The neural model did not control the symbolic simulation.")
y=section(y,"Limits and open tests","Policies implement restricted fragments. This pilot does not compare complete ATMS or POMDP systems. Submillisecond job timings, uncontrolled device load, absent energy measurements and unknown engineering labor preclude a general cost claim. Can an expiry-aware journal match these results? Would calibrated observation costs or independent physical traces reverse the ranking? No quantum mechanism was tested.")
label(47,y,"Protocol, raw records, score distributions and references: v13/README.md and v13/LITERATURE.md.",9)
finish(y-12)
c.save()
