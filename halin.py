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
small(45,43,'GRAPH THEORY    /    PLANAR GRAPHS')
label(44,81,'Hamiltonian cycles in cubic Halin graphs',26,'Times-Bold')
para(110,'Draw a tree in the plane without crossings. Suppose it has at least one internal vertex and every',
     'internal vertex has degree three. Join the leaves in their cyclic order around the tree by drawing',
     'a cycle outside it. Each leaf gains two edges, so the resulting graph is cubic (3-regular).')
label(45,175,'Theorem',14,'Times-Bold',teal)
para(195,'Every such graph has a Hamiltonian cycle, a closed walk that visits each vertex exactly once',
     'before returning to its starting point.')
small(75,245,'01    TREE AND OUTER CYCLE')
small(326,245,'02    HAMILTONIAN CYCLE')
for x in [171,424]:
    def pt(r,a):
        t=math.radians(a)
        return x+r*math.cos(t),354-r*math.sin(t)
    v={'O':pt(0,0)}
    for i,k in enumerate('ABC'): v[k]=pt(37,90-120*i)
    for i in range(6): v[str(i+1)]=pt(84,120-60*i)
    edges=['OA','OB','OC','A1','A2','B3','B4','C5','C6','12','23','34','45','56','61']
    route='OA216C543BO'
    for i,e in enumerate(edges):
        use=e in route or e[::-1] in route
        if x==171: c,w=(ink,2) if i<9 else (gold,2.4)
        else: c,w=(teal,3.8) if use else ('0.74 0.78 0.82',1.6)
        line(v[e[0]],v[e[1]],c,w)
    for k,(a,b) in v.items():
        p(f'{ink} setrgbcolor newpath {a} {842-b} 9 0 360 arc fill')
        label(a,b+3.4,k,9.5,'Helvetica-Bold','1 1 1',True)
label(171,461,'The orange edges join the six leaves.',11,'Times-Italic',grey,True)
label(424,461,'O - A - 2 - 1 - 6 - C - 5 - 4 - 3 - B - O',11,'Helvetica-Bold',teal,True)
line((45,480),(550,480),'0.78 0.82 0.84',0.8)
label(45,510,'Proof by induction on the number of internal vertices',18,'Times-Bold')
para(537,'With one internal vertex, the tree is a three-leaf star. The leaves form a triangle. Replace one',
     'side of that triangle by the two edges through the center to get a cycle through all four vertices.')
para(585,'Now suppose there are at least two internal vertices. They induce a smaller tree, since the path',
     'between any two of them contains no leaves. Pick an endpoint v of this smaller tree. In the',
     'original tree, v has one internal neighbor and two leaf neighbors, a and b. The leaves occur',
     'consecutively around the tree because their branch attaches to the rest by just one edge.')
para(667,'Delete a and b from the tree. The vertex v is now a leaf. Draw the new outer cycle, with v in',
     'the place of the consecutive pair a, b. By induction this smaller graph has a Hamiltonian cycle.')
para(715,'To undo the reduction, expand v back into the triangle on a, v and b. Its three vertices each',
     'carry one of the three edges formerly incident to the reduced vertex. The cycle uses two of',
     'those edges. Enter the triangle at one of their endpoints, visit the third vertex, then leave at',
     'the other endpoint. This visits all three exactly once and preserves the rest of the cycle.')
small(45,802,'IN THE EXAMPLE',gold)
label(143,802,'Expanding the top branch replaces O - A - 6 by O - A - 2 - 1 - 6.',11,'Times-Italic')
p('showpage')
subprocess.run(['gs','-q','-dBATCH','-dNOPAUSE','-sDEVICE=pdfwrite','-sPAPERSIZE=a4','-sOutputFile=halin.pdf','-'],input='\n'.join(ps).encode(),check=True)
