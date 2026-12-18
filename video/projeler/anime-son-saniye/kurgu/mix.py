import subprocess, sys, os
S = os.path.join(sys.argv[1], "ses") + "/"
TOTAL = 36.6
voice = [("a1", 0.45), ("a2", 4.85), ("a3", 12.45), ("a4", 16.1), ("ren", 18.75), ("a5", 25.95), ("a6", 31.2)]
sfx = [("crowd", 0.0, .16), ("crowd", 9.4, .10), ("run", 4.6, .45), ("pass", 7.2, .65), ("pass", 8.2, .4),
       ("run", 11.2, .4), ("cross", 12.4, .7), ("spin", 13.55, .5), ("heart", 16.0, .75), ("slowmo", 18.6, .6),
       ("impact", 21.6, 1.0), ("fly", 22.75, .8), ("fly", 23.6, .7), ("fly", 24.15, .6), ("net", 25.1, .9),
       ("roar", 25.15, .42), ("crowd", 25.5, .14), ("roar", 28.0, .35)]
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
f += (f";[{mk}]aresample=48000,volume='if(between(t,16.0,21.6),0.035,if(gt(t,21.6),0.18,0.12))':eval=frame,"
      f"afade=t=out:st=34.6:d=2.0,apad=whole_dur={TOTAL}[mu]")
f += f";{sl}amix=inputs={mk-len(voice)}:normalize=0,apad=whole_dur={TOTAL}[fx]"
f += ";[mu][fx]amix=inputs=2:normalize=0[bd];[bd][vo1]sidechaincompress=threshold=0.015:ratio=12:attack=10:release=250:makeup=1[mud]"
f += f";[vo2][mud]amix=inputs=2:normalize=0,atrim=0:{TOTAL},alimiter=limit=0.9[out]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", f, "-map", "[out]", "-c:a", "aac", "-b:a", "192k",
                os.path.join(sys.argv[1], "kurgu", "mix.m4a")], check=True)
print("ok")
