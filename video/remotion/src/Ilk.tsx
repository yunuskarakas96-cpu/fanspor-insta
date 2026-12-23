// İlk dakika: Yunus'un kendi sesi. Önce gerçek görüntü; yapay çekim yalnız kaçan penaltı ve son gol anında.
import React from "react";
import { AbsoluteFill, Composition, Img, useCurrentFrame } from "remotion";
import { D, E, FPS, Flas, Foto, Goster, Kat, Sis, Toz, ip, rnd, useT, Kay } from "./Duello";
import { Kart, Vid, Yari, Yaz } from "./Film";
const BUZ = "#9FD3FF", BANT = 138, SURE = 83.25;
const Isikli = "brightness(1.14) contrast(1.04) saturate(1.06)";
/* gerçek Nou Camp fotoğrafı, kesintisiz kamera */
export const Nou: React.FC<{ a: number; b: number; k: [number, number]; p: [number, number]; q: [number, number]; f?: string; flas?: number }> = ({ a, b, k, p, q, f = "brightness(1.08) contrast(1.06)", flas = 0 }) => { const t = useT(); if (t < a - 1e-6 || t >= b) return null; const u = ip(t, a, b, 0, 1, E.sin), z = k[0] * Math.pow(k[1] / k[0], u), W = 2640 * z, H = 1199 * z;
  const x = Math.min(0, Math.max(1920 - W, 960 - (p[0] + (q[0] - p[0]) * u) * W)), y = Math.min(130, Math.max(950 - H, 540 - (p[1] + (q[1] - p[1]) * u) * H));
  return <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}><Img src={D("nc.jpg")} style={{ position: "absolute", left: 0, top: 0, width: 2640, height: 1199, maxWidth: "none", transformOrigin: "0 0", transform: `translate(${x}px,${y}px) scale(${z})`, filter: f }} />{flas > 0 && <Flas n={flas} g={0.9} s={7} />}
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 95% at 50% 48%, transparent 55%, rgba(2,4,9,.62) 100%)" }} /></AbsoluteFill>; };
/* iki genç adam: gerçek 2008 fotoğrafları */
const Ikili: React.FC = () => { const t = useT(), a = 5.3; if (t < a || t >= 12.375) return null; const u = t - a, r = ip(t, 9.0, 9.25, 0, 1) * (1 - ip(t, 10.75, 11.0, 0, 1)), m = ip(t, 10.75, 11.0, 0, 1), dr = 1 - 0.72 * m, dm = 1 - 0.72 * r;
  return <><Yari a={a} b={12.375} ac={0.7} sol={<AbsoluteFill style={{ background: "#090606", filter: `brightness(${dr})` }}><Img src={D("f32.jpg")} style={{ position: "absolute", width: 1500, left: -200, top: -200, filter: "blur(10px) brightness(1.1) sepia(.35)" }} /><Kat s="r08" ax={620} ay={420} x={500 + u * 5} y={400} k={1.02 + u * 0.018} f="brightness(1.1)" /></AbsoluteFill>}
    sag={<AbsoluteFill style={{ background: "#05080f", filter: `brightness(${dm})` }}><Img src={D("f03.jpg")} style={{ position: "absolute", width: 2000, left: 300, top: -60, filter: "blur(12px) brightness(1.2)" }} /><Kat s="m08" ax={1130} ay={210} x={1440 - u * 5} y={430} k={1.12 + u * 0.018} f="brightness(1.12)" /></AbsoluteFill>} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 62%, rgba(2,4,9,.85) 90%)" }} />
    <Yaz a={9.25} b={12.375} x={470} y={800} boy={150} kalin={300} harf={4}>23</Yaz><Yaz a={11.2} b={12.375} x={1450} y={800} boy={150} kalin={300} harf={4}>20</Yaz></>; };
/* dirsek: aynı gerçek fotoğraf. Gözler, darbe, sonra ağzındaki peçete */
const DAR = 32.44;
const Sars: React.FC<{ children: React.ReactNode }> = ({ children }) => { const t = useT(), v = t - DAR, e = v < 0 || v > 1.2 ? 0 : Math.exp(-v * 6); return <AbsoluteFill style={{ transform: `translate(${e * 90 * Math.sin(v * 75)}px,${e * 46 * Math.cos(v * 61)}px) scale(${1 + e * 0.14})`, filter: `blur(${e * 16}px) brightness(${1 + e * 1.6})` }}>{children}</AbsoluteFill>; };
const Doksan: React.FC = () => { const t = useT(), a = 42.35, b = 44.3; if (t < a || t >= b) return null; const nab = 1 + 0.05 * Math.exp(-((t - a) % 0.75) * 7);
  return <AbsoluteFill style={{ background: "#02040a" }}><AbsoluteFill style={{ background: "radial-gradient(ellipse 55% 60% at 50% 50%, rgba(60,105,175,.42), transparent 75%)", opacity: nab - 0.2 }} /><Toz n={24} seed={5} /><div style={{ position: "absolute", left: 0, right: 0, top: 400, textAlign: "center", fontFamily: "OswaldV", fontWeight: 200, fontSize: 250, lineHeight: 1.1, color: "white", transform: `scale(${nab + (t - a) * 0.03})`, opacity: ip(t, a, a + 0.2, 0, 1) }}>90<span style={{ color: BUZ }}>+2'</span></div></AbsoluteFill>; };
const V = "saturate(.92) contrast(1.1) brightness(1.02)";
const C = 57.55, G = 65.8; /* düello montajı */
const GV0 = "contrast(1.05) brightness(1.12)";
export const GV = "contrast(1.06) brightness(1.24) saturate(1.05)";
const KES = [0, 0.75, 1.45, 2.1, 2.7, 3.3, 3.8, 4.25, 4.75];
const Montaj: React.FC = () => { const c = (i: number) => ({ a: G + KES[i], b: G + KES[i + 1] }); return <>
  <Vid s="k_kafa.mp4" {...c(0)} bas={6.55} k={[1.04, 1.1]} org="50% 5%" dy={122} f={V} />
  <Vid s="k_solo.mp4" {...c(1)} bas={22.2} k={[1.02, 1.08]} f={V} />
  <Vid s="y_calma.mp4" {...c(2)} bas={0.8} k={[1.05, 1.12]} org="50% 6%" dy={122} f={V} />
  <Foto s="m91" {...c(3)} p={[0.44, 0.22, 1.35]} q={[0.44, 0.24, 1.2]} f={Isikli} />
  <Vid s="t_rov2.mp4" {...c(4)} bas={2.05} k={[1.08, 1.12]} f={V} />
  <Foto s="boat2" {...c(5)} p={[0.6, 0.38, 1.1]} q={[0.62, 0.37, 1.2]} f={Isikli} />
  <Foto s="rucl" {...c(6)} p={[0.5, 0.35, 1.15]} q={[0.52, 0.34, 1.05]} f={Isikli} />
  <Foto s="mkupa" {...c(7)} p={[0.44, 0.4, 1.12]} q={[0.45, 0.4, 1.03]} f={Isikli} /></>; };
const Baslik: React.FC = () => { const t = useT(); if (t < 75.75) return null; const p = ip(t, 75.75, 77.3, 0, 1, E.out), o = p * (1 - ip(t, 80.9, 81.8, 0, 1)); return <AbsoluteFill style={{ background: "#000" }}><AbsoluteFill style={{ background: "radial-gradient(ellipse 50% 42% at 50% 50%, rgba(70,115,180,.34), transparent 75%)", opacity: o }} /><Sis bas={75.75} o={0.22 * o} k={1.5} y={160} />
  <div style={{ position: "absolute", left: 0, right: 0, top: 430, textAlign: "center", opacity: o, fontFamily: "OswaldV", color: "white" }}><div style={{ fontWeight: 500, fontSize: 172, letterSpacing: 26 + (1 - p) * 26, marginRight: -26, lineHeight: 1.1 }}>23 NİSAN</div><div style={{ height: 2, width: 420 * p, background: BUZ, margin: "20px auto", opacity: 0.6 }} /><div style={{ fontWeight: 300, fontSize: 38, letterSpacing: 13, marginRight: -13, color: "#D5E6F8" }}>RONALDO VE MESSI</div></div></AbsoluteFill>; };
const Ilk: React.FC = () => { const f = useCurrentFrame(), t = f / FPS - 1.25; return (<AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
  <Goster a={0} b={5.3} gir={1.3}><Nou a={0} b={5.3} k={[1.7, 0.76]} p={[0.42, 0.5]} q={[0.5, 0.5]} flas={26} /><Kart a={1.9} b={5.2} ust="23 NİSAN 2008" alt="NOU CAMP  ·  BARCELONA" y={735} /></Goster>
  <Ikili />
  <Vid s="pn_a.mp4" a={12.375} b={18.375} k={[1, 1]} f={GV0} /><Vid s="pn_b.mp4" a={18.375} b={20.8333} k={[1, 1]} f={GV0} />
  <Vid s="pn_c.mp4" a={20.8333} b={21.9583} k={[1, 1]} f={GV0} /><Vid s="pn_d.mp4" a={21.9583} b={23.7083} k={[1, 1]} f={GV0} />
  <Kay s={1.25}>
  <Goster a={22.45} b={25.9} cik={0.5}><Nou a={22.45} b={25.9} k={[0.8, 0.88]} p={[0.5, 0.5]} q={[0.5, 0.52]} f="brightness(.3) blur(3px)" /><Yaz a={22.5} b={25.8} boy={330} kalin={200}>0 – 0</Yaz></Goster>
  {[0, 1, 2, 3, 4, 5, 6].map((i) => { const a = 26 + i * 0.33; return t >= a - 1e-6 && t < a + 0.33 ? <AbsoluteFill key={i}><Img src={D(`mo${i}.jpg`)} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover", transform: `scale(${1.14 - ((t - a) / 0.33) * 0.05}) translateX(${(i % 2 ? 1 : -1) * (14 - ((t - a) / 0.33) * 20)}px)`, filter: "brightness(1.12)" }} /><div style={{ position: "absolute", right: 150, bottom: 175, fontFamily: "OswaldV", fontWeight: 300, fontSize: 84, letterSpacing: 10, color: "white", textShadow: "0 0 30px #000, 0 0 12px #000" }}>{[2009, 2010, 2011, 2012, 2014, 2015, 2016][i]}</div></AbsoluteFill> : null; })}
  <Goster a={28.31} b={31.1}><Foto s="tunel" a={28.31} b={31.1} p={[0.27, 0.432, 2.05]} q={[0.27, 0.408, 1.75]} f="brightness(1.15) contrast(1.05)" vin={0.45} /><Kart a={28.5} b={31} ust="23 NİSAN 2017" alt="SANTIAGO BERNABÉU  ·  MADRİD" y={735} /></Goster>
  <Sars><Foto s="pamuk" a={31.1} b={DAR} p={[0.36, 0.148, 2.5]} q={[0.36, 0.15, 2.75]} f="brightness(.95)" vin={0.8} /><Foto s="pamuk" a={DAR} b={36.65} p={[0.36, 0.2, 2.35]} q={[0.36, 0.2, 2.0]} f={Isikli} vin={0.6} /></Sars>
  <Foto s="pamuk" a={36.65} b={42.35} p={[0.45, 0.3, 1.02]} q={[0.42, 0.22, 1.3]} d={0.05} f={Isikli} vin={0.55} />
  <Doksan />
  <Vid s="g_gol.mp4" a={44.3} b={51} k={[1, 1]} f={GV} />
  <Vid s="g_taraftar.mp4" a={51} b={52.7} k={[1, 1.02]} f={GV} />
  <Vid s="g_cikar.mp4" a={52.7} b={55.2} k={[1, 1]} f={GV} />
  <Vid s="g_kaldir.mp4" a={55.2} b={C} k={[1, 1]} f={GV} />
  <Foto s="forma" a={C} b={60.15} p={[0.6, 0.47, 1.3]} q={[0.52, 0.45, 1.08]} d={0.035} f={Isikli} vin={0.45} />
  <Foto s="formag" a={60.15} b={63.4} p={[0.58, 0.3, 1.5]} q={[0.54, 0.44, 1.05]} d={0.03} f={Isikli} vin={0.5} />
  <Foto s="mucadele" a={63.4} b={G} p={[0.47, 0.29, 1.3]} q={[0.47, 0.3, 1.1]} d={0.04} f={Isikli} vin={0.5} />
  <Montaj />
  <Vid s="y_r30a.mp4" a={70.55} b={73.1} bas={0.3} k={[1.06, 1.14]} org="62% 30%" f={V} /><Goster a={73.1} b={75.75} cik={0.5}><Foto s="m26d" a={73.1} b={75.75} p={[0.46, 0.33, 1.2]} q={[0.46, 0.32, 1.3]} f={Isikli} vin={0.5} /></Goster>
  <Baslik />
  </Kay>
  {t >= C && t < C + 0.25 && <AbsoluteFill style={{ background: "white", opacity: 0.75 * Math.exp(-(t - C) * 16) }} />}
  <div style={{ position: "absolute", inset: -512, backgroundImage: `url(${D("gren.png")})`, backgroundPosition: `${Math.floor(rnd(f) * 512)}px ${Math.floor(rnd(f + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.1 }} />
  <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: BANT, background: "#000" }} /><div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: BANT, background: "#000" }} /></AbsoluteFill>); };
export const IlkComposition = () => <Composition id="Ilk" component={Ilk} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={1920} height={1080} />;
