import json,subprocess
FF="/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"
V="../originali/VIdeo per montaggio.mov"
W,H=1440,2560;DUR=20.0667
S=W/1080
VI=json.load(open('visi/visi.json'))
def anchor(k):
    a=VI['f_%s.png'%k];return (a[0]+a[2]/2)*W,(a[1]+a[3]/2)*H
CUTS=[0,380/60,594/60,750/60,856/60,958/60,DUR]
ZP=[(CUTS[1],CUTS[2],anchor('8')),(CUTS[3],CUTS[4],anchor('13.3')),(CUTS[5],CUTS[6],anchor('18'))]
def zexpr(a,b):
    e=lambda x:f"clip(({x})/0.12,0,1)"
    ein=f"({e('t-'+str(a))}*{e('t-'+str(a))}*(3-2*{e('t-'+str(a))}))"
    u=f"clip(({b}-t)/0.4,0,1)"
    eout=f"({u}*{u}*(3-2*{u}))"
    return f"between(t,{a:.4f},{b:.4f})*0.10*{ein}*{eout}"
Z="(1+"+"+".join(zexpr(a,b) for a,b,_ in ZP)+")"
def pick(i):
    return "+".join(f"between(t,{a:.4f},{b:.4f})*{c[i]:.1f}" for a,b,c in ZP)
FX,FY=pick(0),pick(1)
# --- sottotitoli ---
G=[("Puoi","uccidere",0.11,1.13),("tutti nella","stanza",1.13,2.89),("ma hai","paura",2.89,3.69),("e","ansia",3.69,4.36),("di","loro",4.36,4.78),
("Come la","chiami",4.78,5.49),("questa","cosa?",5.49,6.28),("","mani",6.28,6.80),("le hai e","sai",6.80,7.53),("quanto fanno","male",7.53,8.92),
("ma non le","usi",8.92,9.84),("Per","rispetto",9.84,10.54),("o per","paura",10.54,11.24),("di cosa","potresti",11.24,11.99),("","fare?",11.99,12.50),
("","debolezza",12.50,13.22),("non è nelle","mani",13.22,14.33),("è","dentro",14.33,15.10),("è una","bontà",15.10,15.94),("Ti è mai","capitato",15.94,16.97),
("di essere più","forte",16.97,18.22),("della","cosa",18.22,18.87),("che ti faceva","paura?",18.87,DUR)]
G[7]=("Le","mani",6.28,6.80);G[15]=("La","debolezza",12.50,13.22)
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f"{h}:{m:02d}:{s:05.2f}"
hdr=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Pic,Coolvetica,{150},&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0,0,1,0,4,5,60,60,60,1
Style: Key,Road Rage,{330},&H005833FF,&H005833FF,&H00200410,&H78000000,0,0,0,0,100,100,0,0,1,2.5,0,5,60,60,60,1
Style: Glow,Road Rage,{330},&H004A1CE0,&H004A1CE0,&H004A1CE0,&H00000000,0,0,0,0,100,100,0,0,1,{int(14*S)},0,5,60,60,60,1
Style: Glow1,DeathRattle BB,{330},&H004A1CE0,&H004A1CE0,&H004A1CE0,&H00000000,0,0,0,0,100,100,0,0,1,{int(14*S)},0,5,60,60,60,1
Style: Key1,DeathRattle BB,{330},&H005833FF,&H005833FF,&H00200410,&H78000000,0,0,0,0,100,100,0,0,1,2.5,0,5,60,60,60,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
YK,YP=1880,1710  # riga chiave / riga piccola
L=[hdr]
FS={0: 235, 1: 282, 2: 330, 3: 330, 4: 330, 5: 315, 6: 330, 7: 330, 8: 330, 9: 330, 10: 330, 11: 237, 12: 330, 13: 237, 14: 330, 15: 176, 16: 330, 17: 278, 18: 330, 19: 245, 20: 330, 21: 330, 22: 299}
for gi,(sm,k,a,b) in enumerate(G):
    dr=gi%2; sfx='1' if dr else ''; ypp=YP-(15 if dr else 0)
    anim="{\\fad(40,0)\\fscx90\\fscy90\\t(0,130,\\fscx100\\fscy100)}"
    if sm: L.append("Dialogue: 2,%s,%s,Pic,,0,0,0,,{\\an5\\pos(%d,%d)}%s%s\n"%(ts(a),ts(b),W//2,ypp,anim,sm))
    L.append("Dialogue: 0,%s,%s,Glow%s,,0,0,0,,{\\an5\\pos(%d,%d)\\fs%d\\blur%d\\alpha&H70&}%s%s\n"%(ts(a),ts(b),sfx,W//2,YK,FS[gi],28,anim,k))
    L.append("Dialogue: 1,%s,%s,Key%s,,0,0,0,,{\\an5\\pos(%d,%d)\\fs%d}%s%s\n"%(ts(a),ts(b),sfx,W//2,YK,FS[gi],anim,k))
open('sottotitoli.ass','w',encoding='utf-8').write("".join(L))
import shutil; shutil.copy('sottotitoli_v6.ass','sottotitoli.ass')  # rosso pieno + bordo sottile + luce che passa
vf=(f"scale=w='trunc({W}*{Z}/2)*2':h='trunc({H}*{Z}/2)*2':eval=frame:flags=bicubic,"
    f"crop={W}:{H}:x='({FX})*({Z}-1)':y='({FY})*({Z}-1)',setsar=1,format=yuv420p10le,subtitles=sottotitoli.ass[v]")
open('filtro.txt','w').write("[0:v]"+vf)
import sys
out=sys.argv[1] if len(sys.argv)>1 else "../consegna/Video_per_montaggio_parte1_v1.mp4"
extra=sys.argv[2:] 
subprocess.run([FF,"-y","-v","error","-stats","-i",V,"-/filter_complex","filtro.txt","-map","[v]","-map","0:a","-c:v","libx265","-crf","14","-preset","fast","-pix_fmt","yuv420p10le","-tag:v","hvc1","-r","60","-c:a","copy","-movflags","+faststart",*extra,out],check=True)
