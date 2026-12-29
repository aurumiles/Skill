#!/usr/bin/env python3
"""Genera il file .ass dei sottotitoli «riga bianca + parola rossa con bagliore».

Uso:  python3 genera_sottotitoli.py config.json sottotitoli.ass
Serve ffmpeg-full (filtro subtitles/libass) e PIL+numpy (solo per misurare).

config.json:
{
  "W":1440, "H":2560,
  "gruppi":[ ["Puoi","uccidere",0.11,1.13,true], ["tutti nella","stanza",1.13,2.89,false], ... ],
  "font_rossi":["Road Rage","DeathRattle BB"],   # alternati secondo la posizione del gruppo (pari/dispari)
  "font_bianco":"Coolvetica",
  "riga_bianca":150, "frase_bianca":180,          # corpo riga piccola / frase tutta bianca
  "y_chiave":1880, "y_riga":1710, "y_frase":1800,
  "max_w":767, "max_h":323,                       # la parola rossa non supera «bontà»/«mani»
  "gap_max":35,                                   # distanza massima riga bianca -> cima parola rossa
  "luce_ritardo":0.10, "luce_durata":0.6          # il bagliore che passa
}
Il quinto valore del gruppo (true/false) dice se la parola è rossa. Se manca, è rossa.
"""
import json,subprocess,sys,os,tempfile
from PIL import Image
import numpy as np
FF="/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"
RED_FILL="&H001B1BF5"; RED_EDGE="&H00180418"; RED_GLOW="&H002020F0"; SHINE="&H009A9AFF"

def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f"{h}:{m:02d}:{s:05.2f}"

def header(c,fonts):
    W,H=c['W'],c['H']
    L=["[Script Info]\nScriptType: v4.00+\nPlayResX: %d\nPlayResY: %d\nWrapStyle: 2\n\n[V4+ Styles]\n"%(W,H),
       "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n",
       "Style: Pic,%s,%d,&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0,0,1,0,4,5,60,60,60,1\n"%(c['font_bianco'],c['riga_bianca']),
       "Style: Frase,%s,%d,&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0,0,1,0,4,5,60,60,60,1\n"%(c['font_bianco'],c['frase_bianca'])]
    for i,f in enumerate(fonts):
        L.append("Style: Key%d,%s,330,%s,%s,%s,&H00000000,0,0,0,0,100,100,0,0,1,2.5,0,5,60,60,60,1\n"%(i,f,RED_FILL,RED_FILL,RED_EDGE))
        L.append("Style: Glow%d,%s,330,%s,%s,%s,&H00000000,0,0,0,0,100,100,0,0,1,10,0,5,60,60,60,1\n"%(i,f,RED_GLOW,RED_GLOW,RED_GLOW))
        L.append("Style: Sh%d,%s,330,%s,%s,%s,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,60,1\n"%(i,f,SHINE,SHINE,SHINE))
    L.append("\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n")
    return "".join(L)

def misura(c,items):
    """items: lista di (testo, font, fs). Ritorna per ognuno (larghezza, alto, basso) dell'inchiostro, con la parola centrata a y=H/2.
    Si misura con libass vero (le metriche di PIL non coincidono)."""
    W,H=c['W'],c['H']; d=tempfile.mkdtemp()
    ev=[]
    for i,(t,f,fs) in enumerate(items):
        ev.append("Dialogue: 0,%s,%s,M,,0,0,0,,{\\an5\\pos(%d,%d)\\fs%d\\fn%s}%s\n"%(ts(i),ts(i+1),W//2,H//2,fs,f,t))
    hd="[Script Info]\nScriptType: v4.00+\nPlayResX: %d\nPlayResY: %d\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: M,Arial,100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"%(W,H)
    open(d+'/m.ass','w').write(hd+"".join(ev))
    subprocess.run([FF,"-y","-v","error","-f","lavfi","-i","color=black:s=%dx%d:r=1:d=%d"%(W,H,len(items)+1),"-vf","subtitles=%s/m.ass"%d,"-frames:v",str(len(items)),d+"/f_%03d.png"],check=True)
    out=[]
    for i in range(len(items)):
        a=np.array(Image.open(d+"/f_%03d.png"%(i+1)).convert('L'))>60
        ys=np.where(a.any(1))[0];xs=np.where(a.any(0))[0]
        out.append((int(xs[-1]-xs[0]+1),int(ys[0]-H//2),int(ys[-1]-H//2)))
    return out

def main(cfg,outp):
    c=json.load(open(cfg)); W,H=c['W'],c['H']; G=c['gruppi']
    fonts=c['font_rossi']; YK,YP,YF=c['y_chiave'],c['y_riga'],c['y_frase']
    rossi=[i for i,g in enumerate(G) if (g[4] if len(g)>4 else True)]
    # 1. corpo massimo di ogni parola rossa (mai più grande di «bontà»/«mani»)
    m330=misura(c,[(G[i][1],fonts[i%len(fonts)],330) for n,i in enumerate(rossi)])
    FS={}
    for n,i in enumerate(rossi):
        w,top,bot=m330[n]; h=bot-top+1
        FS[i]=int(330*min(1,c['max_w']/w,c['max_h']/h))
    # 2. misura vera a quel corpo + riga bianca, per la distanza
    mk=misura(c,[(G[i][1],fonts[i%len(fonts)],FS[i]) for n,i in enumerate(rossi)])
    mr=misura(c,[("H",c['font_bianco'],c['riga_bianca'])])  # base della riga bianca (senza discendenti)
    L=[header(c,fonts)]
    anim="{\\fad(40,0)\\fscx90\\fscy90\\t(0,130,\\fscx100\\fscy100)}"
    nr=0
    for gi,g in enumerate(G):
        sm,k,a,b=g[:4]; red=gi in rossi
        if not red:
            t=(sm+" "+k).strip()
            L.append("Dialogue: 2,%s,%s,Frase,,0,0,0,,{\\an5\\pos(%d,%d)}%s%s\n"%(ts(a),ts(b),W//2,YF,anim,t)); continue
        n=rossi.index(gi); sty=gi%len(fonts); fs=FS[gi]; w,top,bot=mk[n]
        yk=YK
        # riga bianca: base dell'inchiostro a YP+bottom; cima parola rossa a yk+top; spazio = cima - base
        rb=mr[0][2] if sm else None
        if sm and rb is not None:
            gap=(yk+top)-(YP+rb)
            if gap>c['gap_max']: yk-=gap-c['gap_max']
        yp=YP-(15 if sty%2==1 and len(fonts)>1 else 0)
        if sm: L.append("Dialogue: 2,%s,%s,Pic,,0,0,0,,{\\an5\\pos(%d,%d)}%s%s\n"%(ts(a),ts(b),W//2,yp,anim,sm))
        L.append("Dialogue: 0,%s,%s,Glow%d,,0,0,0,,{\\an5\\pos(%d,%d)\\fs%d\\blur18\\alpha&H60&}%s%s\n"%(ts(a),ts(b),sty,W//2,yk,fs,anim,k))
        L.append("Dialogue: 1,%s,%s,Key%d,,0,0,0,,{\\an5\\pos(%d,%d)\\fs%d}%s%s\n"%(ts(a),ts(b),sty,W//2,yk,fs,anim,k))
        # luce che passa: 9 bande annidate molto trasparenti
        a2=a+c['luce_ritardo']; dur=min(c['luce_durata'],b-a2-0.02)
        if dur>0.15:
            x0=W/2-w/2; x1=W/2+w/2; ya,yb=yk-320,yk+320
            for j in range(9):
                wd=0.9*w*(9-j)/9; r0=x0-j*0.05*w; l0=r0-wd; l1=x1+j*0.05*w; r1=l1+wd
                L.append("Dialogue: 3,%s,%s,Sh%d,,0,0,0,,{\\an5\\pos(%d,%d)\\fs%d\\alpha&HEA&\\clip(%d,%d,%d,%d)\\t(0,%d,\\clip(%d,%d,%d,%d))}%s\n"%(ts(a2),ts(b),sty,W//2,yk,fs,l0,ya,r0,yb,int(dur*1000),l1,ya,r1,yb,k))
    open(outp,'w',encoding='utf-8').write("".join(L))
    print("ok",outp,"rosse:",len(rossi),"di",len(G),"corpi:",FS)

if __name__=="__main__":
    main(sys.argv[1],sys.argv[2])
