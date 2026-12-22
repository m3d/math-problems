"""Generate bilingual A4 puzzles and key. Needs libcairo, DejaVu Sans and Ghostscript."""
import ctypes as ct
from math import pi, sin, cos
from pathlib import Path
import tempfile, os, runpy

root=Path(__file__).resolve().parent
# Run the original drawing and all its checks without overwriting graph42.pdf.
cwd=os.getcwd()
with tempfile.TemporaryDirectory() as tmp:
    try:
        os.chdir(tmp)
        original=runpy.run_path(str(root/'graph42.py'))
    finally:
        os.chdir(cwd)

def ring(n,r,offset=0):
    return [(r*sin(2*pi*(i+offset)/n),-r*cos(2*pi*(i+offset)/n)) for i in range(n)]

def polygon(n,k=0):
    return [(k+i,k+(i+1)%n) for i in range(n)]

def prism(n):
    return (ring(n,1,.5)+ring(n,.48,.5),
            polygon(n)+polygon(n,n)+[(i,i+n) for i in range(n)])

def truncate(graph):
    pts,edges=graph
    new=[]
    links=[]
    n=len(pts)//2
    for i in range(2*n):
        k=i%n
        base=i-k
        for direction in (-1,1,0):
            j=base+(k+direction)%n if direction else (i+n)%(2*n)
            links.append((i,j))
            radius=(1 if direction else .745) if not base else (.40 if direction else .565)
            new.append(ring(n,radius,.5+.23*direction)[k])
    return new, ([(links.index((a,b)),links.index((b,a))) for a,b in edges]
                 +[e for i in range(0,len(new),3) for e in polygon(3,i)])

def route(pts,edges):
    adj=[set() for _ in pts]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    assert all(len(s)==3 for s in adj)
    def visit(path,left):
        v=path[-1]
        if not left:
            return path if 0 in adj[v] else None
        if any(len(adj[u] & (left|{0,v}))<2 for u in left):
            return
        for w in sorted(adj[v]&left):
            found=visit(path+[w],left-{w})
            if found:return found
    loop=visit([0],set(range(1,len(pts))))
    assert sorted(loop)==list(range(len(pts)))
    return {frozenset(pair) for pair in zip(loop,loop[1:]+loop[:1])}

def puzzle(graph):
    pts,edges=graph
    def cross(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
    for m,(i,j) in enumerate(edges):
        for k,l in edges[:m]:
            if len({i,j,k,l})<4:continue
            a,b,c,d=(pts[t] for t in (i,j,k,l))
            if any(max(min(a[t],b[t]),min(c[t],d[t]))>min(max(a[t],b[t]),max(c[t],d[t])) for t in (0,1)):continue
            assert cross(a,b,c)*cross(a,b,d)>0 or cross(c,d,a)*cross(c,d,b)>0
    cycle=route(pts,edges)
    assert len(cycle)==len(pts)
    return pts,[(frozenset((i,j)) in cycle,[pts[i],pts[j]]) for i,j in edges]

halin=(ring(6,1,.5)+ring(3,.45)+[(0,0)],
       polygon(6)+[(6+i,j) for i in range(3) for j in ((2*i-1)%6,2*i,9)])
dodeca=(ring(5,1)+ring(10,.67)+ring(5,.36,.5),
        polygon(5)+polygon(10,5)+polygon(5,15)+[(i,5+2*i) for i in range(5)]
        +[(15+i,6+2*i) for i in range(5)])
trick=(list(original['pos'].values()),[(False,path) for _,path in original['edges'].values()])
games=[('Gift box','Dárek',puzzle(prism(4))),
       ('Snow crystal','Sněhový krystal',puzzle(halin)),
       ('Lantern','Lucerna',puzzle(truncate(prism(3)))),
       ('Starry night','Hvězdná noc',puzzle(dodeca)),
       ('Gingerbread','Perníček',puzzle(truncate(prism(5)))),
       ('Sleigh tracks','Stopy saní',trick),
       ('Christmas wreath','Vánoční věnec',puzzle(truncate(prism(7))))]

lib=ct.CDLL('libcairo.so.2')
P,D,I,S=ct.c_void_p,ct.c_double,ct.c_int,ct.c_char_p
def bind(name,args,result=None):
    f=getattr(lib,'cairo_'+name)
    f.argtypes=args
    f.restype=result
    return f
pdf=bind('pdf_surface_create',[S,D,D],P)
create=bind('create',[P],P)
def draw(name,*args):
    f=bind(name,[P,*args])
    return lambda *v:f(ctx,*v)
move=draw('move_to',D,D)
to=draw('line_to',D,D)
stroke=draw('stroke')
width=draw('set_line_width',D)
ink=draw('set_source_rgb',D,D,D)
arc=draw('arc',D,D,D,D,D)
fill=draw('fill')
font=draw('select_font_face',S,I,I)
size=draw('set_font_size',D)
show=draw('show_text',S)
bounds=draw('text_extents',S,P)
navy=(.09,.19,.26)
pine=(.02,.37,.31)
red=(.72,.13,.18)
ice=(.68,.78,.79)
road=(.44,.52,.56)
def text(x,y,s,h=12,c=navy,bold=False,align=0):
    ink(*c)
    font(b'DejaVu Sans',0,int(bold))
    size(h)
    buf=(D*6)()
    bounds(s.encode(),buf)
    x-=align*buf[4]
    assert x>15 and x+buf[4]<580,s
    move(x,y)
    show(s.encode())
def line(points,c,w):
    ink(*c)
    width(w)
    move(*points[0])
    for q in points[1:]:to(*q)
    stroke()
def dot(x,y,r,c):
    ink(*c)
    arc(x,y,r,0,2*pi)
    fill()
def flake(x,y,r):
    for i in range(6):
        a=i*pi/3
        def at(u,v=0):
            return x+r*(u*sin(a)+v*cos(a)),y+r*(-u*cos(a)+v*sin(a))
        line([(x,y),at(1)],pine,1.5)
        for k in (-1,1):line([at(.52),at(.78,k*.21)],pine,1.5)
    dot(x,y,2,red)
def intro(key):
    flake(54,56,19)
    flake(541,56,19)
    text(297,53,'Christmas trails' if not key else 'Answer key',25,pine,True,.5)
    text(297,82,'Vánoční cestičky' if not key else 'Řešení',21,red,True,.5)
    if key:
        rows=[('EN','Puzzle 6 has no solution. The red lines show one possible route',
               'for each of the other six puzzles. Other routes work too!'),
              ('CZ','Úloha 6 nemá řešení. Červená čára ukazuje jednu možnou cestu',
               'v každé ze zbývajících šesti úloh. Správných cest může být víc!')]
    else:
        rows=[('EN','Help a little elf deliver Christmas presents to every house (dot).',
               'Pick any dot. Follow the lines with a coloured pencil. Visit every',
               'dot exactly once, then come back to the start. You can skip lines.',
               'Can you find the one puzzle where this is impossible?'),
              ('CZ','Pomoz vánočnímu skřítkovi rozvézt dárky do všech domků (teček).',
               'Začni na libovolné tečce. Táhni pastelkou po čarách. Navštiv každou',
               'tečku právě jednou a pak se vrať na start. Některé čáry můžeš vynechat.',
               'Poznáš, ve které jediné úloze to nejde?')]
    for j,(lang,*lines) in enumerate(rows):
        y=131+j*133
        text(36,y,lang,12,red,True)
        for k,s in enumerate(lines):
            last=k==len(lines)-1
            text(72,y+23*k,s,12.4,pine if last else navy,last)
    for x in range(40,556,10):line([(x,230),(x+4,230)],ice,1)
    for x in [265,297,329]:flake(x,382,8 if x!=297 else 13)
def panel(i,y,key):
    en,cz,(pts,paths)=games[i-1]
    dot(50,y+36,16,red)
    text(50,y+41,str(i),14,(1,1,1),True,.5)
    text(80,y+41,en+'  /  '+cz,15,pine,True)
    text(559,y+40,f'{len(pts)} dots / teček',10,navy,False,1)
    line([(35,y+62),(560,y+62)],ice,1)
    allpts=[q for _,path in paths for q in path]
    xx,yy=zip(*allpts)
    sx=min(470/(max(xx)-min(xx)),(285 if i<5 else 310)/(max(yy)-min(yy))*1.28)
    sy=min(sx,(285 if i<5 else 310)/(max(yy)-min(yy)))
    def transform(q):
        return 297.5+(q[0]-(max(xx)+min(xx))/2)*sx,y+239+(q[1]-(max(yy)+min(yy))/2)*sy
    r=4 if len(pts)>30 else 5
    for hit,path in sorted(paths,key=lambda t:t[0]):
        active=key and hit
        line(list(map(transform,path)),red if active else road,3.4 if active else 1.55)
    for q in pts:dot(*transform(q),r,navy)
    if key and i==6:
        text(297,y+412,'No solution  /  Bez řešení',11,red,True,.5)
for key in (False,True):
    out=root/('christmas-key.pdf' if key else 'christmas.pdf')
    surface=pdf(os.fsencode(out),595.28,841.89)
    ctx=create(surface)
    draw('set_line_cap',I)(1)
    for page in range(4):
        if page:panel(page*2,0,key)
        else:intro(key)
        for x in range(27,566,10):line([(x,421),(x+5,421)],ice,1)
        panel(page*2+1,421,key)
        draw('show_page')()
    bind('destroy',[P])(ctx)
    bind('surface_finish',[P])(surface)
    assert bind('surface_status',[P],I)(surface)==0
    bind('surface_destroy',[P])(surface)
