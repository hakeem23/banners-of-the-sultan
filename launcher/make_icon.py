# Draws launcher.ico: a shield in both factions' colours with a gold crescent and eight-pointed star.
import math, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
N=1024
def mask(f):
    m=Image.new('L',(N,N),0); f(ImageDraw.Draw(m)); return m
def shield(k):   # k = inset
    pts=[]; cx=512; top=40+k; w=440-k; bot=1000-k*1.25; mid=430
    pts+=[(cx-w,top),(cx+w,top),(cx+w,mid)]
    for i in range(1,60):
        t=i/60; pts.append((cx+w*math.cos(t*math.pi/2)**0.85, mid+(bot-mid)*math.sin(t*math.pi/2)))
    pts.append((cx,bot)); pts+=[(2*cx-x,y) for x,y in reversed(pts[2:-1])]
    return mask(lambda d:d.polygon(pts,fill=255))
def grad(a,b):
    g=Image.linear_gradient('L').resize((N,N))
    return Image.composite(Image.new('RGB',(N,N),b),Image.new('RGB',(N,N),a),g)
def star8(cx,cy,r):
    def f(d):
        for o in (0,45): d.polygon([(cx+r*math.cos(math.radians(o+90*i)),cy+r*math.sin(math.radians(o+90*i))) for i in range(4)],fill=255)
    return mask(f)
def draw(size):
    small=size<=32
    im=Image.new('RGBA',(N,N))
    gold=grad((255,226,140),(196,136,40))
    im.paste((40,26,8),(0,0),shield(0)); im.paste(gold,(0,0),shield(14))
    k=92 if small else 74
    if not small: im.paste((70,46,14),(0,0),shield(k-12))
    f=grad((52,52,64),(20,20,28)); f.paste(grad((24,170,150),(8,104,94)).crop((512,0,N,N)),(512,0))
    im.paste(f,(0,0),shield(k))
    cx,cy,R=(490,455,300) if small else (490,450,265)
    c=mask(lambda d:d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=255))
    c=ImageChops.subtract(c,mask(lambda d:d.ellipse((cx-R*.80+R*.36,cy-R*.80,cx+R*.80+R*.36,cy+R*.80),fill=255)))
    st=star8(cx+R*.46,cy,R*(.50 if small else .46))
    if not small: st=ImageChops.subtract(st,mask(lambda d:d.ellipse((cx+R*.46-34,cy-34,cx+R*.46+34,cy+34),fill=255)))
    e=ImageChops.lighter(c,st)
    sh=ImageChops.offset(e,10,14).filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.7))
    im.paste((0,0,0),(0,0),ImageChops.multiply(sh,shield(k))); im.paste(gold,(0,0),e)
    return im.resize((size,size),Image.LANCZOS)
sizes=[256,128,64,48,32,24,16]
ims=[draw(s) for s in sizes]
ims[0].save('launcher.ico',sizes=[(s,s) for s in sizes],append_images=ims[1:])
if len(sys.argv)>1:
    p=Image.new('RGB',(720,560),(235,235,235)); p.paste((32,32,32),(0,280,720,560))
    for y in (12,292):
        x=10
        for i in ims: p.paste(i,(x,y),i); x+=i.width+14
    p.save(sys.argv[1])
