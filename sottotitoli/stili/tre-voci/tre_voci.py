"""Stile «tre-voci»: frasi calme + corsivo giallo + maiuscolo sottile/pesante (bianco o giallo).
Reference: Pinterest 987203180840955921. Misure pensate su 1440x2560, scalate sul video.

frasi.json: {"frasi":[{"sopra":"","sotto":"","inizio":0.0,"fine":1.0,
                       "stile":"calma|corsivo|maiuscolo|giallo","comparsa":null}]}
  "comparsa": istante in cui entra la parola pesante (solo maiuscolo/giallo).
Uso come modulo:  carica('frasi.json', W, H, hdr=True);  buf = sovrapponi(buf, t)   # buf = yuv420p10le
"""
import json,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D=os.path.expanduser('~/montaggio-strumenti/font/')   # una cartella per font, con la sua licenza
ITAL=D+'instrument_serif/InstrumentSerif-Italic.ttf'
COOL=D+'coolvetica/Coolvetica Rg.otf'; LIGHT=D+'next_art/NEXT ART_Light.otf'; HEAVY=D+'next_art/NEXT ART_Heavy.otf'
WHITE=(255,255,255); Y=(255,226,46); GL=(255,196,0)
GAP=10   # spazio riga sottile -> maiuscole pesanti (su 1440)
W,H,K,HDR=2160,3840,1.5,True
ALZA=90   # quanto il blocco sale verso il viso (px su 1440x2560), approvato il 31 dic 2026
F=[]; CACHE={}

def carica(percorso,w=2160,h=3840,hdr=True,alza=90):
    global W,H,K,HDR,F,ALZA
    W,H,K,HDR,ALZA=w,h,w/1440,hdr,alza
    F=json.load(open(percorso))['frasi']; CACHE.clear()
    chiave=[f for f in F if f['stile']!='calma']
    for p,q in zip(chiave,chiave[1:]):
        if p['stile']==q['stile']:
            print(f"ATTENZIONE: stile «{q['stile']}» due volte di fila ({p['sotto']} / {q['sotto']}): mescola")

def px(v): return int(v*K)
def text(t,path,size,track=0,sx=1.0,stroke=0):
    size=int(size*K); stroke=round(stroke*K); f=ImageFont.truetype(path,size); tr=track*size
    w=int(f.getlength(t)+tr*len(t))+size*2; m=Image.new('L',(w,int(size*2.1)),0); d=ImageDraw.Draw(m)
    for k,c in enumerate(t):
        d.text((size+f.getlength(t[:k+1])-f.getlength(c)+tr*k,size*1.45),c,font=f,fill=255,anchor='ls',stroke_width=stroke,stroke_fill=255)
    if sx!=1: m=m.resize((int(w*sx),m.height),Image.LANCZOS)
    bb=m.getbbox(); cap=-f.getbbox('H',anchor='ls')[1]
    return m.crop(bb), int(size*1.45)-bb[1], cap
def fit(t,path,maxw,size,**k):
    r=text(t,path,size,**k)
    if r[0].width>maxw*K: r=text(t,path,size*maxw*K/r[0].width,**k)
    return r
def layer(mask,x,y,col,glow=None):
    full=Image.new('L',(W,H),0); full.paste(mask,(x,y-px(ALZA)))
    out=Image.new('RGBA',(W,H),(0,0,0,0))
    def lay(m,c,op):
        im=Image.new('RGBA',(W,H),c+(0,)); im.putalpha(m.point(lambda v:int(min(255,v*op)))); out.alpha_composite(im)
    bl=lambda r: full.filter(ImageFilter.GaussianBlur(r*K))
    lay(bl(14),(0,0,0),.8 if glow else 1.2)
    if glow: lay(bl(40),glow,1.3); lay(bl(14),glow,.8)
    lay(full,col,1)
    return out

def parts(stile,a,b):
    """lista di (immagine RGBA, tipo di entrata); nel maiuscolo la parola pesante e' la seconda"""
    if stile=='calma':
        m,base,_=fit((a+' '+b).strip(),COOL,1200,104,track=-0.005)
        return [(layer(m,(W-m.width)//2,px(1975)-base,WHITE),'taglio')]
    if stile=='corsivo':
        B,bb,_=fit(b,ITAL,1220,370,track=-0.02,stroke=6); x=(W-B.width)//2
        big=(layer(B,x,px(2040)-bb,Y,GL),'sfuma')
        if not a: return [big]
        s,_,_=fit(a,COOL,900,90); ytop=px(2040)-bb-px(45)
        sx=max(px(60),min(x+px(150),W-s.width-px(60))) if B.width>s.width+px(300) else (W-s.width)//2
        return [big,(layer(s,sx,ytop,WHITE),'taglio')]
    h,hb,cap=fit(b.upper(),HEAVY,1180,230,track=-0.035,sx=1.06)
    l,lb,_=fit(a.upper(),LIGHT,h.width/K,100,track=-0.01)
    x=(W-h.width)//2; base=px(1875); ly,hy=base-lb,base+px(GAP)+cap-hb
    A=np.zeros((H,W),bool); B=np.zeros((H,W),bool)
    A[ly:ly+l.height,x:x+l.width]=np.array(l)>100; B[hy:hy+h.height,x:x+h.width]=np.array(h)>100
    assert not (A&B).any(), ('righe sovrapposte',a,b)
    col,gl=(Y,GL) if stile=='giallo' else (WHITE,None)
    return [(layer(l,x,ly,WHITE),'scrivi'),(layer(h,x,hy,col,gl),'scrivi')]

def hlg(a):
    # sRGB -> BT.2020 HLG, bianco grafico a 203 nit (segnale 75%): i colori restano quelli scelti
    lin=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4)
    M=np.array([[.6274,.3293,.0433],[.0691,.9195,.0114],[.0164,.0880,.8956]],np.float32)
    fd=np.clip(lin@M.T,0,1)*.203
    yd=np.maximum(fd@np.array([.2627,.6780,.0593],np.float32),1e-6)
    e=fd*(yd**((1-1.2)/1.2))[...,None]
    return np.where(e<=1/12,np.sqrt(3*e),.17883277*np.log(np.maximum(12*e-.28466892,1e-6))+.55991073).astype(np.float32)
def yuv(im):
    bb=im.getbbox(); x0,y0,x1,y1=bb[0]&~1,bb[1]&~1,(bb[2]+1)&~1,(bb[3]+1)&~1
    a=np.asarray(im.crop((x0,y0,x1,y1)),np.float32)/255; al=a[...,3]
    c=hlg(a[...,:3]) if HDR else a[...,:3]; r,g,b=c[...,0],c[...,1],c[...,2]
    kr,kb,du,dv=(.2627,.0593,1.8814,1.4746) if HDR else (.2126,.0722,1.8556,1.5748)
    yy=kr*r+(1-kr-kb)*g+kb*b
    half=lambda p:(p[0::2,0::2]+p[1::2,0::2]+p[0::2,1::2]+p[1::2,1::2])/4
    ah=half(al); U=half((b-yy)/du*al)/np.maximum(ah,1e-6); V=half((r-yy)/dv*al)/np.maximum(ah,1e-6)
    return (x0,y0,al,64+876*yy,ah,512+896*U,512+896*V)

def quadro(t):
    for j,f in enumerate(F):
        s,e=f['inizio'],f['fine']
        if s<=t<e:
            if j not in CACHE: CACHE[j]=[(yuv(im),mode) for im,mode in parts(f['stile'],f['sopra'],f['sotto'])]
            out=[]
            for n,(p,mode) in enumerate(CACHE[j]):
                t0=f.get('comparsa') if (n==1 and f['stile'] in ('maiuscolo','giallo') and f.get('comparsa')) else s
                if t<t0: continue
                if mode=='sfuma': out.append((p,min(1,(t-t0+1/60)/0.12),1.0))
                elif mode=='scrivi': out.append((p,1.0,min(1,(t-t0+1/60)/0.22)))
                else: out.append((p,1.0,1.0))
            # la riga sottile va disegnata per ultima, sopra il bagliore della parola pesante
            return out[::-1] if f['stile'] in ('maiuscolo','giallo') else out
    return []
def sovrapponi(buf,t):
    q=quadro(t)
    if not q: return buf
    f=np.frombuffer(buf,np.uint16).copy()
    y=f[:W*H].reshape(H,W); u=f[W*H:W*H*5//4].reshape(H//2,W//2); v=f[W*H*5//4:].reshape(H//2,W//2)
    for (x0,y0,al,Yv,ah,U,V),op,pr in q:
        a=al*op; c=ah*op
        if pr<1:   # compare da sinistra, con bordo sfumato
            def ramp(n): x=np.linspace(0,1,n,dtype=np.float32); return np.clip((pr*1.3-x)/0.3,0,1)
            a=a*ramp(a.shape[1]); c=c*ramp(c.shape[1])
        for plane,src,m,xx,yy in ((y,Yv,a,x0,y0),(u,U,c,x0//2,y0//2),(v,V,c,x0//2,y0//2)):
            r=plane[yy:yy+m.shape[0],xx:xx+m.shape[1]]
            r[:]=(r*(1-m)+src*m+.5).astype(np.uint16)
    return f.tobytes()
