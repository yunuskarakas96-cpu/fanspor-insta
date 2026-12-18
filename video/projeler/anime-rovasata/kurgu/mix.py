import subprocess, sys, os
S = os.path.join(sys.argv[1], "ses") + "/"
TOTAL = 32.6
# (dosya, başlangıç sn)
voice = [("a1", 0.3), ("a2", 3.6), ("a3", 8.5), ("a4", 12.45), ("ren", 14.8), ("a5", 22.9), ("a6", 25.8)]
# (dosya, başlangıç, ses seviyesi)
sfx = [("crowd", 0.0, .16), ("crowd", 9.9, .10), ("pass", 0.9, .5), ("pass", 2.3, .55), ("run", 3.5, .45),
       ("cross", 8.5, .65), ("spin", 9.95, .45), ("slowmo", 14.1, .55), ("heart", 14.2, .7), ("impact", 16.55, .95),
       ("spin", 17.4, .35), ("heart", 17.9, .45), ("fly", 20.6, .75), ("net", 22.75, .85), ("roar", 22.85, .4),
       ("roar", 26.5, .32), ("crowd", 23.0, .14)]
inp = []; fv = []; fs = []; k = 0
for n, t in voice:
    inp += ["-i", S + n + ".mp3"]
    ex = ",aecho=0.8:0.6:40:0.3" if n == "ren" else ""
    fv.append(f"[{k}]aresample=48000,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5{ex},adelay={int(t*1000)}|{int(t*1000)}[v{k}]"); k += 1
for n, t, v in sfx:
    inp += ["-i", S + n + ".mp3"]
    fs.append(f"[{k}]aresample=48000,volume={v},adelay={int(t*1000)}|{int(t*1000)}[s{k}]"); k += 1
inp += ["-i", S + "muzik.mp3"]; mk = k
f = ";".join(fv + fs)
vl = "".join(f"[v{i}]" for i in range(len(voice)))
sl = "".join(f"[s{i}]" for i in range(len(voice), mk))
f += f";{vl}amix=inputs={len(voice)}:normalize=0,apad=whole_dur={TOTAL}[vo];[vo]asplit[vo1][vo2]"
# müzik: rövaşata ağır çekiminde neredeyse susar, golde yükselir
f += (f";[{mk}]aresample=48000,volume='if(between(t,14.1,20.6),0.035,if(gt(t,20.6),0.17,0.12))':eval=frame,"
      f"afade=t=out:st=30.6:d=2.0,apad=whole_dur={TOTAL}[mu]")
f += f";{sl}amix=inputs={mk-len(voice)}:normalize=0,apad=whole_dur={TOTAL}[fx]"
f += ";[mu][fx]amix=inputs=2:normalize=0[bd];[bd][vo1]sidechaincompress=threshold=0.015:ratio=12:attack=10:release=250:makeup=1[mud]"
f += f";[vo2][mud]amix=inputs=2:normalize=0,atrim=0:{TOTAL},alimiter=limit=0.9[out]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", f, "-map", "[out]", "-c:a", "aac", "-b:a", "192k",
                os.path.join(sys.argv[1], "kurgu", "mix.m4a")], check=True)
print("ok")
