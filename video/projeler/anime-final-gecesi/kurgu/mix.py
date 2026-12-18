import subprocess
import sys,os
S=os.path.join(sys.argv[1],"ses")+"/"
TOTAL=38.4
voice=[("n1_ja",0.25,1.0),("n2_ja",4.95,1.1),("c1_ja",10.1,1.12),("p1_ja",13.15,1.0),("d1_ja",20.5,1.0),("n3_ja",23.5,1.1),("p2_ja",28.0,1.0),("m1_ja",31.6,1.0),("n4_ja",34.7,1.0)]
sfx=[("crowd",0.0,.12),("crowd",22.5,.10),("rise",11.3,.35),("kick",15.7,.6),("bike",16.3,.5),("heart",16.5,.55),
     ("hit",17.6,.5),("net",19.4,.55),("gasp",20.3,.45),("roar",21.2,.28),("shine",22.6,.4),("kick",25.9,.6),
     ("metal",28.0,.55),("shine",31.35,.45),("hit",34.6,.5),("shine",35.0,.35)]
inp=[];fv=[];fs=[]
k=0
for n,t,tp in voice:
    inp+=["-i",S+n+".mp3"]
    extra=(",aecho=0.8:0.5:25:0.35,flanger=delay=2:depth=3" if n.startswith("p2") else "")+(f",atempo={tp}" if tp!=1.0 else "")
    fv.append(f"[{k}]aresample=48000,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5{extra},adelay={int(t*1000)}|{int(t*1000)}[v{k}]");k+=1
for n,t,v in sfx:
    inp+=["-i",S+n+".mp3"]
    fs.append(f"[{k}]aresample=48000,volume={v},adelay={int(t*1000)}|{int(t*1000)}[s{k}]");k+=1
inp+=["-i",S+"muzik.mp3"]; mk=k
f=";".join(fv+fs)
vl="".join(f"[v{i}]" for i in range(len(voice)))
sl="".join(f"[s{i}]" for i in range(len(voice),mk))
f+=f";{vl}amix=inputs={len(voice)}:normalize=0,apad=whole_dur={TOTAL}[vo];[vo]asplit[vo1][vo2]"
f+=f";[{mk}]aresample=48000,volume=0.13,afade=t=out:st=35.2:d=2.6,apad=whole_dur={TOTAL}[mu]"

f+=f";{sl}amix=inputs={mk-len(voice)}:normalize=0,apad=whole_dur={TOTAL}[fx]"
f+=f";[mu][fx]amix=inputs=2:normalize=0[bd];[bd][vo1]sidechaincompress=threshold=0.015:ratio=12:attack=10:release=250:makeup=1[mud]";f+=f";[vo2][mud]amix=inputs=2:normalize=0,atrim=0:{TOTAL},alimiter=limit=0.9[out]"
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",f,"-map","[out]","-c:a","aac","-b:a","192k",os.path.join(sys.argv[1],"kurgu","mix.m4a")],check=True)
print("ok")
