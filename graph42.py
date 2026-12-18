import math, subprocess
ps=[]
p=ps.append
ink='0.07 0.15 0.24'
teal='0 0.45 0.43'
grey='0.35 0.41 0.48'
gold='0.78 0.39 0.08'
def label(x,y,s,size=12,font='Times-Roman',color=ink,center=False):
    s=s.replace('(','\\(').replace(')','\\)')
    p(f'{color} setrgbcolor /{font} findfont {size} scalefont setfont {x} {842-y} moveto ({s}) '+('dup stringwidth pop -2 div 0 rmoveto ' if center else '')+'show')
def small(x,y,s,c=teal):
    label(x,y,s,10,'Helvetica-Bold',c)
def line(a,b,c,w):
    p(f'{c} setrgbcolor {w} setlinewidth {a[0]} {842-a[1]} moveto {b[0]} {842-b[1]} lineto stroke')
def para(y,*lines):
    for i,s in enumerate(lines): label(45,y+17*i,s,12.5)
p('1 setlinecap')
from collections import defaultdict, Counter
from math import sin,cos,pi,dist
def polar(i,r=119):
    t=(i-1)*2*pi/23
    return 298+r*sin(t),390-r*cos(t)
pos={i:polar(i) for i in range(1,24)}
outer=[(4.5,160),(2,165),(23,166),(21,170),(8,231),(20,209),(12,185),(19,165),(13,146),(16.5,145)]
pos.update({31+i:polar(*q) for i,q in enumerate(outer)})
edges={}
adj=defaultdict(list)
def edge(a,b,c,path=()):
    adj[a].append(b)
    adj[b].append(a)
    edges[a,b]=(c,[pos[a],*path,pos[b]])
def arc(a,b,r):
    return [polar(a+(b-a)*i/100,r) for i in range(101)]
for i in range(1,24):edge(i,i%23+1,ink)
for i,leaves in enumerate([(3,6),(2,),(23,),(21,),(8,),(20,),(12,),(19,),(13,),(15,18)],31):
    for j in leaves:edge(i,j,gold)
    if i==31:continue
    path={35:arc(21,8,231),36:arc(8.6,20,209),37:arc(19.45,12,185),38:arc(12.55,19,165),39:arc(18.45,13,146),40:arc(13.65,16.5,145)}.get(i,[])
    edge(i-1,i,gold,path)
inner=[(1,4),(22,),(5,),(7,),(9,),(17,),(10,),(16,),(11,14)]
for i in range(41,50):pos[i]=(298,390)
for i,leaves in enumerate(inner,41):
    for j in leaves:edge(i,j,teal)
    if i>41:edge(i-1,i,teal)
for _ in range(80):
    for i in range(41,50):
        pos[i]=tuple(sum(pos[j][k] for j in adj[i])/3 for k in (0,1))
for (a,b),(c,path) in edges.items():
    path[0],path[-1]=pos[a],pos[b]
def title(n,s):
    small(45,43,'GRAPH THEORY    /    PLANAR GRAPHS')
    small(509,43,f'0{n}   /   02',grey)
    label(44,82,s,28,'Times-Bold')
title(1,'A 42-vertex counterexample')
para(110,'Draw two trees on opposite sides of a cycle. Every cycle vertex is a leaf of exactly one tree.',
     'The resulting graph is planar and cubic, yet no Hamiltonian cycle exists.')
for x,c,s in [(75,ink,'23-cycle'),(215,teal,'Inside tree'),(370,gold,'Outside tree')]:
    line((x,160),(x+24,160),c,3)
    small(x+32,164,s,c)
def fill(v):
    p('0.99 0.88 0.60 setrgbcolor newpath '+' '.join(f'{pos[i][0]} {842-pos[i][1]} '+('moveto' if j==0 else 'lineto') for j,i in enumerate(v))+' closepath fill')
fill([2,3,31,32])
for (a,b),(c,path) in edges.items():
    for u,v in zip(path,path[1:]):line(u,v,c,2.4 if c==ink else 2)
for i,(x,y) in pos.items():
    c=ink if i<=23 else gold if i<=40 else teal
    p(f'{c} setrgbcolor newpath {x} {842-y} {9 if i<=23 else 5} 0 360 arc fill')
    if i<=23:label(x,y+3.1,str(i),9,'Helvetica-Bold','1 1 1',True)
line((45,686),(550,686),'0.8 0.84 0.86',1)
small(45,712,'THE UNIQUE QUADRILATERAL',gold)
para(737,'Follow the shaded face from 2 to 3, then back to 2 through the two orange vertices.',
     'Every other face has 5, 8 or 11 sides. This single exception rules out a Hamiltonian cycle.')
small(45,802,'42 VERTICES                  63 EDGES                  23 FACES')
p('showpage')
assert len(adj)==42 and len(edges)==63 and all(len(v)==3 for v in adj.values())
def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
segments=[(a,b) for c,path in edges.values() for a,b in zip(path,path[1:]) if dist(a,b)>1e-6]
for i,(a,b) in enumerate(segments):
    for u,v in segments[:i]:
        if {a,b}&{u,v}:continue
        if max(min(a[0],b[0]),min(u[0],v[0]))>min(max(a[0],b[0]),max(u[0],v[0])):continue
        if max(min(a[1],b[1]),min(u[1],v[1]))>min(max(a[1],b[1]),max(u[1],v[1])):continue
        assert cross(a,b,u)*cross(a,b,v)>0 or cross(u,v,a)*cross(u,v,b)>0,(a,b,u,v)
# Walk faces using the actual directions of the drawn edges at each vertex.
angles=defaultdict(dict)
for (a,b),(_,path) in edges.items():
    for i,points in [(a,path),(b,path[::-1])]:
        x,y=next(q for q in points if dist(q,pos[i])>1e-5)
        angles[i][b if i==a else a]=math.atan2(y-pos[i][1],x-pos[i][0])
order={i:sorted(m,key=m.get) for i,m in angles.items()}
unused={(a,b) for a in adj for b in adj[a]}
counts=Counter()
while unused:
    a,b=next(iter(unused))
    face=[]
    while (a,b) in unused:
        unused.remove((a,b))
        face.append(a)
        a,b=b,order[b][order[b].index(a)-1]
    counts[len(face)]+=1
    if len(face)==4:assert set(face)=={2,3,31,32}
assert counts=={4:1,5:19,8:2,11:1},counts
title(2,'Why no Hamiltonian cycle exists')
para(112,'A Hamiltonian cycle visits every vertex exactly once before returning to its start. Suppose',
     'the graph on page 1 has such a cycle H. It would have 42 edges and separate the plane into',
     'two regions. We will count the original faces on each side of H.')
label(45,191,'1    Count the faces of the drawing',18,'Times-Bold')
para(217,'For each tree, take consecutive leaves in their order around the numbered cycle. The path',
     'through the tree and the intervening arc of the cycle bound one face. Count the unbounded',
     'face too. Its boundary follows the cycle from 6 to 8 via 7 and returns through six tree edges.')
for j,(s,row) in enumerate([('Face size k',[4,5,8,11,'Total']),('Inside tree',[0,10,0,1,11]),('Outside tree',[1,9,2,0,12]),('All faces',[1,19,2,1,23])]):
    y=294+25*j
    if j in (0,3):p(f'0.91 0.95 0.95 setrgbcolor 45 {842-y-8} 505 25 rectfill')
    small(56,y,s,ink)
    for k,n in enumerate(row):label(210+75*k,y,str(n),11,'Helvetica-Bold' if j in (0,3) else 'Helvetica',ink,True)
para(403,'As a check, the face lengths sum to 4 + 19 x 5 + 2 x 8 + 11 = 126, twice the number of edges.')
label(45,455,'2    Count one side of H',18,'Times-Bold')
para(482,'Choose the side of H containing the quadrilateral. If it is the outside, view the drawing on',
     'a sphere so that either side is a disk. Every vertex lies on H. Thus every additional edge on',
     'this side joins two boundary vertices and splits one face into two.')
para(550,'If there are m additional edges on this side, there are m + 1 faces. Their lengths sum to',
     '42 + 2m, since each cycle edge counts once and each additional edge counts twice.',
     'Subtracting two for every face gives')
label(298,621,'Sum of (face length - 2)  =  42 + 2m - 2(m + 1)  =  40.',15,'Times-Bold',teal,True)
label(45,674,'3    The quadrilateral forces a contradiction',18,'Times-Bold')
para(701,'The faces of lengths 5, 8 and 11 contribute 3, 6 and 9 respectively, all multiples of three.',
     'The unique quadrilateral contributes 2. So the sum must leave remainder 2 when divided',
     'by three. But 40 leaves remainder 1.')
label(45,781,'Therefore the graph has no Hamiltonian cycle.',15,'Times-Bold',teal)
p('showpage')
subprocess.run(['gs','-q','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-sPAPERSIZE=a4','-sOutputFile=graph42.pdf','-'],input='\n'.join(ps).encode(),check=True)
