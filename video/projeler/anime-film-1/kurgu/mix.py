import subprocess, sys, os
S = os.path.join(sys.argv[1], "ses") + "/"
TOTAL = 32.47
voice = [("a1", 0.4), ("a2", 5.3), ("a3", 12.3), ("a4", 13.4), ("ren", 17.4), ("a5", 24.7), ("a6", 27.8)]
sfx = [("crowd", 0.0, .16), ("run", 2.8, .4), ("run", 5.0, .45), ("crowd", 9.0, .10), ("cross", 12.25, .7),
       ("spin", 12.7, .45), ("heart", 13.3, .75), ("slowmo", 17.4, .6), ("impact", 19.0, 1.0), ("fly", 20.6, .8),
       ("fly", 22.5, .7), ("net", 24.47, .9), ("roar", 24.55, .42), ("crowd", 25.0, .14), ("roar", 27.6, .35)]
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
f += (f";[{mk}]aresample=48000,volume='if(between(t,13.0,19.0),0.035,if(gt(t,19.0),0.18,0.12))':eval=frame,"
      f"afade=t=out:st=30.5:d=2.0,apad=whole_dur={TOTAL}[mu]")
f += f";{sl}amix=inputs={mk-len(voice)}:normalize=0,apad=whole_dur={TOTAL}[fx]"
f += ";[mu][fx]amix=inputs=2:normalize=0[bd];[bd][vo1]sidechaincompress=threshold=0.015:ratio=12:attack=10:release=250:makeup=1[mud]"
f += f";[vo2][mud]amix=inputs=2:normalize=0,atrim=0:{TOTAL},alimiter=limit=0.9[out]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", f, "-map", "[out]", "-c:a", "aac", "-b:a", "192k",
                os.path.join(sys.argv[1], "kurgu", "mix.m4a")], check=True)
print("ok")
