// Snapshot of the research objective and the U-001 pilot, 28 December 2026.
// Compiled with Typst 0.15.1, PDF 2.0, Noto Sans and Noto Serif.
#let ink = rgb("#132e41")
#let green = rgb("#006f65")
#let soft = rgb("#e9f6f1")
#let rust = rgb("#ae4b24")
#let muted = rgb("#4e6571")
#let rule = rgb("#c8d9db")
#let paper = rgb("#f3f7f8")
#let article = "https://kintaroai.com/blog/2026/02/06/universe-2.0-concept/"
#set document(title: "Universe 2.0 | Research objective and first experiment")
#set page(width: 612pt,height: 842pt,margin: (x: 44pt,top: 65pt,bottom: 60pt),
 header: [
   #set text(size:9pt)
   #text(weight:"bold", tracking:1.2pt, fill:green)[UNIVERSE 2.0] #h(9pt) #text(fill:muted)[\/   Research objective] #h(1fr) #text(fill:muted)[28 December 2026]
   #v(2pt)
   #line(length:100%, stroke: 0.65pt + rule)
 ],footer: [
    #line(length:100%, stroke:0.65pt+rule)
    #v(1pt)
    #set text(size:8.5pt,fill:muted)
    #link(article)[#text(fill:green,weight:"bold")[Universe 2.0 Concept ↗]] #h(6pt)   Baraban, KintaroAI  /  6 February 2026
    #h(1fr)#context [#text(fill:ink,weight:"bold")[#counter(page).display("01")]  /  #numbering("01",counter(page).final().first())]
 ])
#set text(font: "Noto Sans",size: 11.35pt,fill:ink,lang:"en")
#set par(leading: 0.7em, spacing: 0.8em)
#show link: it => text(fill:green,it)
#let tag(s) = block(above:0pt,below:8pt)[#text(9pt,fill:green,weight:"bold",tracking:1pt,upper(s))]
#let title(s) = block(above:0pt,below:12pt)[#set par(leading:6pt)
#text(font:"Noto Serif",size:24pt,weight:"bold",s)]
#let section(s) = block(above:16pt,below:7pt)[#text(weight:"bold",size:14pt,s)]
#let note(s) = block(above:7pt,below:5pt)[#set par(leading:5pt)
#text(fill:muted,size:9.65pt,s)]
#let highlight(s) = block(width:100%,fill:soft,stroke:(left:2.5pt+green),inset:(x:13pt,y:10pt),above:12pt,below:12pt,s)
#let th(s) = text(fill:white,weight:"bold",s)
#let smalltable(cols, alignments, ..rows) = block(width:100%,above:7pt,below:8pt)[
#set text(size:10pt)
#set par(leading:4.6pt)
#table(columns:cols,align:alignments, fill:(x,y)=> if y==0 {ink} else if calc.odd(y) {paper} else {white}, stroke:none, inset:(x:8pt,y:7pt),..rows)
]

#tag[01   /   The question]
#title[Can local changes in space give rise to the laws of physics?]

Find the smallest set of rules for quanta of space that can explain what an observer inside the resulting universe would measure. Derive the consequences of those rules, simulate them, and see how many independent observations the same model can predict.

#section[Four starting principles]
#grid(columns:(1fr,1fr),gutter:17pt,row-gutter:10pt,
  [#text(fill:green,weight:"bold")[01   Space] \
   Quanta make up space itself. They have no positions in a larger container.],
  [#text(fill:green,weight:"bold")[02   Splitting] \
   One quantum can become two quanta of the same kind.],
  [#text(fill:green,weight:"bold")[03   Merging] \
   Two neighboring quanta can combine into one.],
  [#text(fill:green,weight:"bold")[04   Local feedback] \
   A local arrangement can change the chances of a split or a merge nearby.],
)

#v(3pt)
A surplus of splits could lengthen distances across the vacuum. A persistent pattern that favors local mergers could shorten distances around it. Such a pattern would be a candidate for matter.

#highlight[
*The central test* \
If a pattern survives as its quanta turn over, does it consume space? Measure its net consumption, response to an impulse and influence on distant probes independently. Can a single calibration relate all three across different patterns?
]

#section[The first seven experiments]
#smalltable((54pt,115pt,1fr), (left,left,left),
  th[ID],th[Focus],th[Observation],
  [U-001],[Geometry],[Track separations and estimate dimension over many scales.],
  [U-002],[Matter],[Look for patterns that form, persist and recover on their own.],
  [U-003],[Flow],[Count mergers, splits and crossings around a formation.],
  [U-004],[Gravity],[Compare radial flow with the acceleration of different probes.],
  [U-005],[Clocks],[Time internal cycles in motion, at rest and in free fall.],
  [U-006],[Orbits],[Measure orbital periods at several separations.],
  [U-007],[Light bending],[Measure signal deflection as the impact parameter changes.],
)
#section[What would count as success?]
Explain why a law follows from the rules, state where it should hold, and predict a new measurement with the same parameters. Keep the target law out of the simulation. Remove each extra assumption in turn and record which predictions survive.

#note[Adapted from #link(article)[Universe 2.0 Concept] and #emph[Universe-2.0-Chat.pdf], pp. 1–14. The roadmap follows p. 11. The long-term objective also includes conservation laws, quantum statistics and particle interactions.]
#pagebreak()

#tag[02   /   Benchmarks from the transcript]
#title[What can a steady flow explain?]

The hourglass thought experiment holds the volume drained per second $Q_V$ constant. The sand surface stays level. As the horizontal area $A(h)$ shrinks, each equal volume of sand takes up more height. The falling surface accelerates.

$ (d h)/(d t) = -Q_V / A(h) , quad (d^2 h)/(d t^2) = - (Q_V^2 A'(h)) / (A(h)^3) . $

If $A(h) prop h^s$, the acceleration scales as $-s h^(-2s-1)$. A cone gives $h^(-5)$ in magnitude. For inverse-square acceleration, the area must grow as $sqrt(h)$ within this family. That geometry would itself need an explanation.

#section[Two ways to count the flow]
For steady inward speed $u$ through a sphere of radius $r$, the volume flux is $Q_V = 4 pi r^2 u$. The number of quanta crossing per second is $Q_N = n Q_V$, where $n$ is the number of quanta per unit volume. A tracer carried along has radial acceleration $u thin (d u)/(d r)$.

Holding $Q_V$ constant gives acceleration proportional to $-r^(-5)$. Working backward from Newtonian gravity, with the speed vanishing at infinity, instead gives

$ u (d u)/(d r) = - (G M)/r^2 quad ==> quad u=sqrt((2G M)/r) quad ==> quad Q_V prop r^(3/2). $

#smalltable((1.6fr,0.75fr,0.78fr,0.78fr,0.78fr),(left,center,center,center,center),
th[From $r$ to $4r$],th[Speed],th[Vol. flux],th[Density],th[Count flux],
[Fixed count flux],[$times 1/2$],[$times 8$],[$times 1/8$],[$times 1$],
[Fixed quantum volume],[$times 1/2$],[$times 8$],[$times 1$],[$times 8$])

#highlight[
*How to tell them apart* \
At fixed count flux, $n prop r^(-3/2)$. If $Q_N prop M$ as well, then $n prop sqrt(M/r^3)$. At fixed quantum volume, mergers must remove quanta throughout the field. Track shell crossings and local events separately. These profiles came from the target law.
]

#section[Can the same mechanism explain clocks?]
If microscopic speeds all equal $c$, the variance identity relates drift speed $v$ and root mean square fluctuations $sigma$ by $sigma^2 = c^2 - v^2$. A clock whose rate scales with $sigma$ would slow by the factor $sqrt(1-v^2/c^2)$. The open question is whether different internal processes actually tick at that rate. Count their cycles independently.

Substituting the inflow speed for $v$ reproduces the #link("https://jila.colorado.edu/~ajsh/courses/bh/schwp.html")[stationary clock ratio ↗] $sqrt(1-2G M/(r c^2))$ outside a spherical, nonrotating source. A stronger test would predict clock readings after calibrating the source by observing falling probes. Two falling clocks can pass at different velocities. At most one can follow the local inflow at that event.

#note[Transcript pp. 2–9 and 12–14. Further reading includes #link("https://arxiv.org/abs/gr-qc/0411060")[Hamilton and Lisle on river coordinates ↗] and #link("https://arxiv.org/pdf/gr-qc/9712010#page=15")[Visser on fluid continuity, p. 15 ↗]. The repository notes also cover mass, energy and free fall.]
#pagebreak()

#tag[03   /   U-001   •   Pilot result]
#title[More quanta can mean less distance]

We grew two trees using identical sequences of split and merge events. At a 60% split probability both grew from 63 nodes to about 75 on average. Mean distance between the original markers *fell by 30%* with leaf attachment and *rose by 19%* with insertion.

#let dot(x,y,c) = place(top+left,dx:x - 6pt,dy:y - 6pt,circle(radius:6pt,fill:c,stroke:1pt+white))
#let example(leaf) = block(width:100%,fill:paper,inset:(x:12pt,y:10pt))[
  #text(size:10pt,weight:"bold",fill:green,if leaf [Attach a leaf] else [Insert on a link])
  #block(width:100%,height:60pt,above:1pt,below:1pt)[
    #place(top+left,dx:24pt,dy:42pt,line(length:176pt,stroke:2pt+ink))
    #if leaf {
      place(top+left,dx:112pt,dy:11pt,line(end:(0pt,31pt),stroke:2pt+ink))
      dot(112pt,11pt,rust)
      dot(112pt,42pt,ink)
    } else {
      dot(82pt,42pt,ink)
      dot(141pt,42pt,rust)
    }
    #dot(24pt,42pt,ink)
    #dot(200pt,42pt,ink)
  ]
  #align(center,text(fill:muted,size:9.6pt,if leaf [Original ends stay 2 hops apart.] else [Original ends move from 2 to 3 hops.]))
]
#grid(columns:(1fr,1fr),gutter:12pt,example(true),example(false))
#note[One split on a three-node path. The #text(fill:rust,weight:"bold")[orange node] is new. Each link counts as one hop.]

#section[Distance between the same observers]
Start with a passive marker at each node of a complete binary tree. Each split attaches a leaf to a random node or subdivides a random link. A merge contracts a random link and keeps both endpoints’ markers. We keep all 1,953 pairs, including those now sharing a node. Each distance ratio compares the mean final separation with the mean starting separation. A ratio of 1 means no change.

#smalltable((1fr,1.0fr,1.25fr,1.25fr),(left,right,right,right),
  th[Split chance],th[Mean nodes],th[Leaf ratio],th[Insert ratio],
  [50%],[63.352],[0.6177 ± 0.0029],[1.0041 ± 0.0060],
  [*60%*],[*75.104*],[#text(fill:rust,weight:"bold")[0.7007 ± 0.0027]],[#text(fill:green,weight:"bold")[1.1934 ± 0.0062]],
  [100%],[123.000],[1.0000 ± 0.0000],[1.9728 ± 0.0060],
)
#note[Each row covers 1,024 paired trials of 60 events. Uncertainties are standard errors across trials.]

#section[Why the sign changes]
A pair separated by $d$ hops in a tree with $m$ links has a unique path. A uniformly sampled link is on it with probability $d/m$. A merger on that path shortens it by one. A leaf never extends it. Inserting a new node on the path adds one hop. For split probability $p$ the expected changes per event are

$ bb(E)_"leaf" (Delta d) = -(1-p) d/m , quad bb(E)_"insert" (Delta d) = (2p-1) d/m . $

The insertion rule predicts that the expected distance ratio equals the final link count divided by the initial link count, given the event sequence. At 60% splits that predicts 1.1952 for our sample. Direct measurement gives 1.1934.

#highlight[*Next question* \
Both rules preserve a tree. Can a local split that creates loops also produce a stable three-dimensional geometry and a common expansion rate across scales?]
#note[Reproduce with #raw("python3 experiments/u001/geometry.py") from the repository root. The results use Python 3.12.3 and the standard library.]
