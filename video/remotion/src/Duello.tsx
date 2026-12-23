// "23 Nisan" açılış bölümü (0). 1920x1080, 24 fps, 2.39 sinemaskop.
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import OLCU from "./duello_olcu.json";
import FOLCU from "./film_olcu.json";
loadFont({ family: "OswaldV", url: staticFile("Oswald.ttf"), weight: "200 700" });

export const FPS = 24, SURE = 83, W = 1920, H = 1080, BANT = 138;
export const KOYU = "#04060B", BUZ = "#9FD3FF", ALTIN = "#E9C988";
export const useT = () => useCurrentFrame() / FPS;
export const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.6, 0, 0.9, 0.4), io: Easing.bezier(0.65, 0, 0.35, 1), sin: Easing.bezier(0.37, 0, 0.63, 1), lin: (x: number) => x };
export const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.sin) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
export const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const D = (s: string) => staticFile(`duello/${s}`);

type Ad = keyof typeof OLCU;
export const Kat: React.FC<{ s: Ad; ax: number; ay: number; x: number; y: number; k: number; f?: string; o?: number; style?: React.CSSProperties }> = ({ s, ax, ay, x, y, k, f, o = 1, style }) => {
  const [, , w, h] = OLCU[s];
  return <Img src={D(`${s}.png`)} style={{ position: "absolute", left: 0, top: 0, width: w, height: h, maxWidth: "none", transformOrigin: `${ax}px ${ay}px`, transform: `translate(${x - ax}px,${y - ay}px) scale(${k})`, filter: f, opacity: o, ...style }} />; };
export const Res: React.FC<{ s: string; k?: number; x?: number; y?: number; o?: number; f?: string; org?: string }> = ({ s, k = 1, x = 0, y = 0, o = 1, f, org = "50% 50%" }) => (
  <Img src={D(s)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transformOrigin: org, transform: `translate(${x}px,${y}px) scale(${k})`, opacity: o, filter: f }} />);
export const Sis: React.FC<{ bas: number; o?: number; k?: number; y?: number; ters?: boolean }> = ({ bas, o = 0.4, k = 1.2, y = 0, ters }) => (
  <Sequence from={Math.round(bas * FPS)} layout="none"><OffthreadVideo muted src={D("sis.mp4")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", mixBlendMode: "screen", opacity: o, WebkitMaskImage: "linear-gradient(180deg, transparent 0%, #000 38%)", transform: `translateY(${y}px) scale(${ters ? -k : k},${k})` }} /></Sequence>);
export const Duman: React.FC<{ y: number; hiz?: number; o?: number; renk?: string; k?: number }> = ({ y, hiz = 16, o = 0.2, renk = "#BFD8F0", k = 1.6 }) => { const t = useT();
  return <div style={{ position: "absolute", left: -800, top: y, width: 4400, height: 1200, backgroundColor: renk, opacity: o, transform: `translateX(${-t * hiz}px) scale(${k})`, WebkitMaskImage: `url(${D("duman.png")})`, WebkitMaskSize: "1600px 1200px", WebkitMaskRepeat: "repeat-x" }} />; };
export const Toz: React.FC<{ n?: number; seed?: number; o?: number }> = ({ n = 34, seed = 0, o = 1 }) => { const t = useT();
  return <>{Array.from({ length: n }, (_, i) => { const z = 0.4 + rnd(i * 7 + seed) * 1.8, y = (((rnd(i * 3 + seed) * 1200 - t * 16 * z) % 1200) + 1200) % 1200 - 60;
    return <div key={i} style={{ position: "absolute", left: rnd(i + seed) * W + Math.sin(t * 0.5 + i) * 20 * z, top: y, width: 3.4 * z, height: 3.4 * z, borderRadius: 9, background: "#FFF3DC", opacity: o * (0.1 + 0.35 * rnd(i * 11 + seed)), filter: z > 1.6 ? "blur(2.5px)" : undefined }} />; })}</>; };
export const Kart: React.FC<{ a: number; b: number; ust: string; alt?: string; y?: number; x?: number; hiza?: "left" | "center" | "right"; boy?: number }> = ({ a, b, ust, alt, y = 780, x = 170, hiza = "left", boy = 92 }) => { const t = useT(); if (t < a || t > b) return null;
  const p = ip(t, a, a + 1.4, 0, 1, E.out), o = p * (1 - ip(t, b - 0.7, b, 0, 1));
  return <div style={{ position: "absolute", left: hiza === "left" ? x : 0, right: hiza === "left" ? undefined : hiza === "right" ? x : 0, top: y, textAlign: hiza, opacity: o, color: "white", fontFamily: "OswaldV" }}>
    <div style={{ fontWeight: 300, fontSize: boy, letterSpacing: 10 + (1 - p) * 26, lineHeight: 1.1, textShadow: "0 0 40px rgba(0,0,0,.7)" }}>{ust}</div>
    {alt && <div style={{ fontWeight: 300, fontSize: 34, letterSpacing: 12, marginTop: 14, color: "#CFE6FF", textShadow: "0 0 14px rgba(0,0,0,.9)", opacity: ip(t, a + 0.6, a + 1.6, 0, 1) }}>{alt}</div>}</div>; };
export const Goster: React.FC<{ a: number; b: number; gir?: number; cik?: number; children: React.ReactNode }> = ({ a, b, gir = 0, cik = 0, children }) => { const t = useT(); if (t < a - 1e-6 || t >= b) return null;
  return <AbsoluteFill style={{ opacity: (gir ? ip(t, a, a + gir, 0, 1) : 1) * (cik ? 1 - ip(t, b - cik, b, 0, 1) : 1) }}>{children}</AbsoluteFill>; };

/* derinlikli fotoğraf: p,q = [odak x, odak y, yakınlık]; yakınlık 1 = fotoğraf genişliği ekran genişliği */
export type N3 = [number, number, number];
export const Foto: React.FC<{ s: string; a: number; b: number; p: N3; q: N3; d?: number; px?: number; py?: number; f?: string; e?: (n: number) => number; tek?: boolean; vin?: number; children?: React.ReactNode }> = ({ s, a, b, p, q, d = 0.03, px = 960, py = 540, f, e = E.lin, tek, vin = 0.75, children }) => {
  const t = useT(); if (t < a - 1e-6 || t >= b) return null;
  const [w, h] = (FOLCU as unknown as Record<string, [number, number]>)[s], u = ip(t, a, b, 0, 1, e), dolu = Math.max(p[2], q[2]) >= 1, z0 = dolu ? Math.max(1.008, p[2]) : p[2], z1 = dolu ? Math.max(1.008, q[2]) : q[2], z = z0 * Math.pow(z1 / z0, u), m = (1920 * z) / w; /* bir ucu tam ekran olan çekim hep tam ekran kalır: yarıda maske atlaması olmaz */
  /* kenar taşmasın: odak, fotoğraf görünen alanı dolduracak şekilde sınırlanır */
  const sin = (v: number, lo: number, hi: number) => (lo > hi ? v : Math.min(hi, Math.max(lo, v))), sx = (v: number) => (z < 0.999 ? v : sin(v, (px + 6) / (1920 * z), 1 - (1926 - px) / (1920 * z))), sy = (v: number) => sin(v, (py - 130) / (h * m), 1 - (950 - py) / (h * m));
  const cx = sx(p[0] + (q[0] - p[0]) * u), cy = sy(p[1] + (q[1] - p[1]) * u);
  const st = (k: number, dx: number): React.CSSProperties => ({ position: "absolute", left: 0, top: 0, width: w, height: h, maxWidth: "none", transformOrigin: "0 0", transform: `translate(${px + dx - cx * w * m * k}px, ${py - cy * h * m * k}px) scale(${m * k})` });
  const kenar = z < 0.999 ? "linear-gradient(90deg, transparent 0%, #000 10%, #000 90%, transparent 100%)" : undefined;
  return (<AbsoluteFill style={{ background: "#020308", overflow: "hidden", filter: f }}>
    <Img src={D(`f/${s}_f.jpg`)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: `scale(${1.25 + u * 0.05})` }} />
    {!tek && <Img src={D(`f/${s}_b.jpg`)} style={{ ...st(1, 0), WebkitMaskImage: kenar }} />}
    <Img src={D(`f/${s}_k.webp`)} style={st(1 + d * (0.3 + 0.7 * u), (0.5 - u) * d * 260)} />
    {children && <div style={{ ...st(1, 0), mixBlendMode: "multiply" }}>{children}</div>}
    <AbsoluteFill style={{ background: `radial-gradient(ellipse 76% 86% at 50% 48%, transparent 42%, rgba(2,4,9,${vin}) 100%)` }} />
  </AbsoluteFill>); };

/* 0 – 6.3 : Nou Camp karanlıkta, ışıklar sıra sıra yanar (gerçek fotoğraf) */
const YAN = [1.2, 1.7, 2.1], LAMBA = [[60, 86], [150, 92], [330, 108], [517, 132], [592, 136], [700, 140], [868, 148], [992, 150], [1232, 150]];
const Isiklar: React.FC = () => {
  const t = useT(), k = 0.79 + ip(t, 0, 7, 0, 0.085), gx = 1115, gy = 700;
  const ac = (j: number) => { const d = t - YAN[j]; return d < 0 ? 0 : d < 0.25 ? (Math.floor(t * 24) % 2 ? 0.25 : 0.9) : 1; };
  const res = (o: number, f: string, m?: string) => <Img src={D("nc.jpg")} style={{ position: "absolute", left: 0, top: 0, width: 2640, height: 1199, maxWidth: "none", opacity: o, filter: f, WebkitMaskImage: m }} />;
  return (<AbsoluteFill style={{ background: "#000" }}><div style={{ position: "absolute", width: 2640, height: 1199, transformOrigin: "0 0", transform: `translate(${900 - gx * k}px, ${616 - gy * k}px) scale(${k})`, opacity: ip(t, 0.2, 1.1, 0, 1) }}>
    {res(1, "brightness(.10) saturate(.5)")}
    {res(ac(0), "brightness(.8)", "linear-gradient(90deg, #000 18%, transparent 42%)")}
    {res(ac(1), "brightness(.8)", "linear-gradient(90deg, transparent 16%, #000 38%, #000 52%, transparent 74%)")}
    {res(ac(2), "brightness(.8)", "linear-gradient(90deg, transparent 50%, #000 76%)")}
    {LAMBA.map(([x, y], i) => <div key={i} style={{ position: "absolute", left: x - 260, top: y - 260, width: 520, height: 520, background: "radial-gradient(circle, rgba(240,247,255,.95) 0%, rgba(170,208,255,.45) 7%, rgba(100,155,230,.16) 24%, transparent 60%)", mixBlendMode: "screen", opacity: ac(i < 3 ? 0 : i < 7 ? 1 : 2) }} />)}
  </div>
    <AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 55%, rgba(3,6,12,.72) 92%), radial-gradient(ellipse 85% 90% at 50% 48%, transparent 50%, rgba(2,4,9,.8) 100%)" }} />
    <Duman y={120} o={0.12 * ac(1)} hiz={26} /><Sis bas={1.5} o={0.22} y={300} k={1.5} /><Kart a={2.7} b={6.2} ust="23 NİSAN 2008" alt="NOU CAMP  ·  BARCELONA" y={735} /></AbsoluteFill>);
};

/* 6.1 – 13.5 : iki genç adam */
const Ikisi: React.FC = () => {
  const t = useT(), r = ip(t, 9.6, 10.5, 0, 1), m = ip(t, 11.45, 12.3, 0, 1), u = t - 6;
  const kenar = 0.16 * ip(t, 6.2, 7.6, 0, 1);
  return (<AbsoluteFill style={{ background: KOYU }}>
    <Res s="f03.jpg" k={1.25 - u * 0.006} f="blur(7px) brightness(.55)" /><Duman y={220} o={0.16} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 45% 80% at 50% 45%, rgba(130,175,230,.28), transparent 75%)" }} />
    <Kat s="r08" ax={480} ay={330} x={500 + u * 5} y={410} k={0.84 + u * 0.008} f={`brightness(${kenar + 0.84 * r - 0.42 * m})`} />
    <Kat s="m08" ax={1230} ay={330} x={1450 - u * 5} y={500} k={0.92 + u * 0.008} f={`brightness(${kenar + 0.8 * m})`} style={{ WebkitMaskImage: "linear-gradient(90deg, transparent 34%, #000 50%)" }} />
    <Sis bas={6.4} o={0.3} y={200} k={1.5} ters /><Toz n={26} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 50%, rgba(4,6,11,.9) 88%)" }} />
    <Kart a={9.7} b={13.5} ust="23" alt="RONALDO" x={250} y={690} boy={130} /><Kart a={11.55} b={13.5} ust="20" alt="MESSI" x={250} y={690} boy={130} hiza="right" />
  </AbsoluteFill>);
};

/* 13.4 – 21 : penaltı (fal.ai canlandırması, oyuncu kimliksiz) */
export const Klip: React.FC<{ s: string; bas: number; a: number; b: number; k?: [number, number]; org?: string }> = ({ s, bas, a, b, k = [1, 1.03], org = "50% 55%" }) => { const t = useT(); if (t < a - 1e-6 || t >= b) return null;
  return <Sequence from={Math.round(a * FPS)} layout="none"><OffthreadVideo muted startFrom={Math.round(bas * FPS)} src={D(s)} style={{ position: "absolute", left: 0, top: 133, width: 1920, height: 814, transformOrigin: org, transform: `scale(${ip(t, a, b, k[0], k[1], E.lin)})`, filter: "contrast(1.06) saturate(.86) brightness(.92)" }} /></Sequence>; };
const Penalti: React.FC = () => (<AbsoluteFill style={{ background: "#000" }}>
    <Klip s="p_a.mp4" bas={0.4} a={13.4} b={17.5} k={[1.02, 1.1]} /><Klip s="p_c.mp4" bas={0.9} a={17.5} b={19.17} k={[1.04, 1.1]} org="38% 60%" /><Klip s="p_b.mp4" bas={0.25} a={19.17} b={20.95} k={[1.02, 1.05]} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 85% at 50% 50%, transparent 50%, rgba(2,4,9,.75) 100%)" }} /></AbsoluteFill>);

/* 20.7 – 26 : kaçırıyor */
const Kacirdi: React.FC = () => { const t = useT(), u = t - 20.7;
  return (<AbsoluteFill style={{ background: "#000" }}><Res s="f03.jpg" k={1.1 + u * 0.004} x={u * 3} />
    <Kat s="zam" ax={460} ay={300} x={1420 + u * 11} y={330} k={0.82 + u * 0.004} f="blur(6px) brightness(.5)" />
    <Kat s="r_yuz" ax={420} ay={330} x={700 - u * 3} y={430} k={1.0 + u * 0.013} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 55% 85% at 36% 45%, transparent 30%, rgba(3,5,10,.82) 100%)" }} /><Toz n={18} seed={7} /></AbsoluteFill>); };

/* 26 – 29.5 : 0 – 0 */
const Sifir: React.FC = () => { const t = useT(), p = ip(t, 24.6, 26.2, 0, 1, E.out);
  return <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}><div style={{ fontFamily: "OswaldV", fontWeight: 200, fontSize: 340, color: "white", letterSpacing: 40, opacity: p, transform: `scale(${1.06 - (t - 24.5) * 0.012})`, textShadow: "0 0 90px rgba(120,175,240,.4)" }}>0<span style={{ color: BUZ, opacity: 0.6, margin: "0 30px 0 0" }}>–</span>0</div></AbsoluteFill>; };

/* 30.7 – 33 : dokuz yıl, dokuz vuruş */
export const MON = 30.9, ADIM = 0.25;
const Yillar: React.FC = () => { const t = useT(), i = Math.max(0, Math.min(8, Math.floor((t - MON) / ADIM + 1e-4))), u = (t - MON) / ADIM - i, kr = [0, 1, 2, 3, -1, 4, 5, 6, -2][i], yon = i % 2 ? 1 : -1;
  return (<AbsoluteFill style={{ background: "#000" }}>{kr === -2 ? <AbsoluteFill style={{ background: "#000" }} /> : kr >= 0 ? <Res s={`mo${kr}.jpg`} k={1.16 - u * 0.05} x={yon * (18 - u * 26)} /> : <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, rgba(225,238,255,.95), rgba(110,165,235,.35) 22%, #02040a 62%)" }} />}
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 75% 80% at 50% 50%, transparent 40%, rgba(2,4,9,.8) 100%)" }} />
    <div style={{ position: "absolute", left: 0, right: 0, bottom: 190, textAlign: "center", fontFamily: "OswaldV", fontWeight: 300, fontSize: 76, letterSpacing: 26, color: "white", textShadow: "0 0 30px #000" }}>{2009 + i}</div></AbsoluteFill>); };

/* 33.15 – 55.4 : Madrid, dirsek, peçete, uzatma */
export const Flas: React.FC<{ n?: number; g?: number; s?: number }> = ({ n = 30, g = 1, s = 0 }) => { const t = useT(); return <>{Array.from({ length: n }, (_, i) => { const p = Math.max(0, Math.sin(t * (2 + rnd(i + s) * 3) + i * 7));
  return <div key={i} style={{ position: "absolute", left: rnd(i + 3 + s) * 1920, top: 150 + rnd(i * 5 + s) * 430, width: 30, height: 30, borderRadius: 30, background: "radial-gradient(circle,#fff,rgba(190,215,255,.3) 40%,transparent 70%)", opacity: Math.min(1, Math.pow(p, 12) * g) }} />; })}</>; };
const DIR = 38.3, GOLBAS = 0.1;
const Madrid: React.FC = () => { const t = useT();
  if (t < 37.1) return (<AbsoluteFill style={{ background: KOYU }}><Klip s="p_e.mp4" bas={0.2} a={33.15} b={37.1} k={[1.2, 1.3]} org="62% 45%" />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 45%, rgba(3,5,11,.88) 90%)" }} /><Kart a={33.5} b={37.1} ust="23 NİSAN 2017" alt="SANTIAGO BERNABÉU  ·  MADRİD" y={715} /></AbsoluteFill>);
  if (t < 39) { const v = Math.max(0, t - DIR), e = t < DIR ? 0 : Math.exp(-v * 7), u = t - 37.1;
    return (<AbsoluteFill style={{ background: "#000" }}><AbsoluteFill style={{ transform: `translate(${e * 150 * Math.sin(v * 70)}px,${e * 60 * Math.cos(v * 55)}px) rotate(${e * 5}deg) scale(${1 + e * 0.12})`, filter: `blur(${e * 22 + Math.min(7, v * 9)}px) brightness(${t < DIR ? 0.8 : 1.15 - v * 0.9})`, opacity: v > 0 && v < 0.09 ? 0 : 1 }}>
      <Res s="f20.jpg" k={1.3} /><Kat s="m17" ax={405} ay={285} x={1000 - u * 8} y={540} k={2.5 + u * 0.05} /></AbsoluteFill><AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 40%, rgba(3,5,10,.96) 66%)", opacity: 1 }} /></AbsoluteFill>); }
  if (t < 43) { const u = t - 39; return (<AbsoluteFill style={{ background: "#000" }}><Res s="f20.jpg" k={1.4} f="blur(8px)" /><Kat s="m17" ax={385} ay={445} x={1060 - u * 7} y={545} k={2.35 + u * 0.045} f={`blur(${ip(t, 39, 40.6, 13, 0)}px) brightness(.82) saturate(1.1)`} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 42% 62% at 55% 51%, transparent 35%, rgba(3,5,10,.92) 100%)" }} /></AbsoluteFill>); }
  if (t < 47.5) { const u = t - 43; return (<AbsoluteFill style={{ background: KOYU }}><Res s="f20.jpg" k={1.15 + u * 0.004} x={-u * 4} /><Duman y={200} o={0.12} /><Flas n={22} g={0.7} s={40} />
    <Kat s="m17" ax={400} ay={360} x={960 - u * 3} y={510} k={1.36 - u * 0.03} /><AbsoluteFill style={{ background: "radial-gradient(ellipse 60% 85% at 50% 45%, transparent 40%, rgba(3,5,10,.85) 100%)" }} /></AbsoluteFill>); }
  if (t < 50.3) { const u = t - 47.5; return (<AbsoluteFill style={{ background: "#000" }}><Res s="pecete.jpg" k={1.02 + u * 0.03} org="53% 70%" f="saturate(.85) brightness(.9)" y={-40} /><Sis bas={47.6} o={0.2} y={120} k={1.4} /><AbsoluteFill style={{ background: "radial-gradient(ellipse 65% 80% at 52% 58%, transparent 40%, rgba(2,4,8,.85) 100%)", opacity: 1 }} /><AbsoluteFill style={{ background: "#000", opacity: ip(t, 49.8, 50.3, 0, 1) }} /></AbsoluteFill>); }
  if (t >= 54.0) return (<AbsoluteFill style={{ background: "#000" }}><Klip s="p_g.mp4" bas={GOLBAS} a={54.0} b={54.86} k={[1.1, 1.2]} org="58% 42%" />
    <Klip s="p_f.mp4" bas={1.32} a={54.86} b={57} k={[1.16, 1.24]} org="62% 42%" /><AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 88% at 55% 50%, transparent 50%, rgba(2,4,8,.8) 100%)" }} /></AbsoluteFill>);
  const fl = t >= 54.15 ? Math.exp(-(t - 54.15) * 2.2) : 0, p = ip(t, 50.6, 52, 0, 1, E.out);
  return (<AbsoluteFill style={{ background: "#000", opacity: ip(t, 50.3, 51, 0, 1) }}><Res s="bern.jpg" k={1.3 + (t - 50.3) * 0.02} f={`brightness(${0.4 + fl * 1.5})`} /><Duman y={200} o={0.18} hiz={40} /><Flas n={46} g={0.8 + fl * 6} s={80} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 60% 70% at 50% 50%, rgba(3,5,11,.55), rgba(3,5,11,.85) 100%)", opacity: 1 - fl * 0.8 }} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}><div style={{ fontFamily: "OswaldV", fontWeight: 200, fontSize: 300, color: "white", letterSpacing: 14, opacity: p * (1 - ip(t, 54.12, 54.2, 0, 1, E.lin)), transform: `scale(${1 + (t - 50.6) * 0.012})`, textShadow: "0 0 90px rgba(120,175,240,.5)" }}>90<span style={{ color: BUZ }}>+2'</span></div></AbsoluteFill>
    <AbsoluteFill style={{ background: "white", opacity: fl * 0.42 }} /></AbsoluteFill>); };

/* 41.3 – 50.6 : forma. Önce bütün stat (gerçek geniş fotoğraf), sonra isim */
const Forma: React.FC = () => { const t = useT();
  if (t < 46.6) return <AbsoluteFill><Foto s="formag" a={42.2} b={46.6} p={[0.47, 0.34, 1.62]} q={[0.52, 0.42, 1.06]} d={0.02} /><Flas n={16} g={0.7} s={13} /></AbsoluteFill>;
  return <AbsoluteFill><Foto s="forma" a={46.6} b={51} p={[0.62, 0.52, 1.34]} q={[0.55, 0.47, 1.12]} d={0.035} /><Flas n={26} g={0.9} s={33} /></AbsoluteFill>; };

/* 50.4 – 53.7 : sırt sırta */
const Duello: React.FC = () => { const t = useT(), u = t - 50.2;
  return (<AbsoluteFill style={{ background: KOYU }}><Res s="f32.jpg" k={1.2} y={-u * 6} f="blur(3px) brightness(.9)" org="50% 30%" /><Duman y={260} o={0.14} />
    <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(190,30,70,.20), transparent 42%, transparent 58%, rgba(40,120,220,.24))" }} />
    <Kat s="m10" ax={230} ay={400} x={660 - u * 16} y={560} k={0.98 + u * 0.008} /><Kat s="r10" ax={300} ay={400} x={1270 + u * 16} y={530} k={0.98 + u * 0.008} />
    <Sis bas={50.4} o={0.36} y={300} k={1.5} /><AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 45%, rgba(4,6,11,.95) 90%)" }} /></AbsoluteFill>); };

/* 53.5 – 59.8 : aynı ülke */
const Ayni: React.FC = () => { const t = useT(), u = t - 53.5;
  const cerceve = (c: React.ReactNode, a: number, b: number) => t >= a && t < b && <AbsoluteFill>{c}</AbsoluteFill>;
  return (<AbsoluteFill style={{ background: "#000" }}>
    {cerceve(<Sequence from={Math.round(53.5 * FPS)} layout="none"><OffthreadVideo muted src={D("r26.mp4")} style={{ width: "100%", height: "100%", filter: "saturate(.55) contrast(1.12) brightness(.72)", transform: `translateY(118px) scale(${1.14 + u * 0.012})` }} /></Sequence>, 53.5, 55.55)}
    {cerceve(<><Res s="f26.jpg" k={1.15} x={-(u - 2) * 5} f="blur(4px)" /><Kat s="m26" ax={640} ay={330} x={840 + (u - 2) * 4} y={470} k={1.12 + (u - 2) * 0.012} f="brightness(.86) saturate(.8)" /></>, 55.55, 57.4)}
    {cerceve(<Sequence from={Math.round(57.4 * FPS)} layout="none"><OffthreadVideo muted src={D("s5.mp4")} style={{ width: "100%", height: "100%", filter: "contrast(1.25) brightness(.6)", transform: `scale(${1.12 + (t - 57.4) * 0.02})`, transformOrigin: "55% 40%" }} /><AbsoluteFill style={{ background: "#0A1A33", mixBlendMode: "color", opacity: 0.5 }} /></Sequence>, 57.4, 60)}
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 72% 85% at 50% 48%, transparent 40%, rgba(2,4,8,.88) 100%)" }} /></AbsoluteFill>); };

/* 60 – 68 : başlık */
const Baslik: React.FC = () => { const t = useT(), p = ip(t, 60.9, 63.6, 0, 1, E.out);
  return (<AbsoluteFill style={{ background: "#000" }}><AbsoluteFill style={{ background: "radial-gradient(ellipse 50% 42% at 50% 50%, rgba(70,115,180,.42), transparent 75%)", opacity: p }} /><Sis bas={60.6} o={0.42} k={1.5} y={120} /><Toz n={30} seed={200} o={p} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: p, fontFamily: "OswaldV", color: "white" }}>
      <div style={{ fontWeight: 500, fontSize: 210, letterSpacing: 34 + (1 - p) * 40, lineHeight: 1.15, marginRight: -34, transform: `scale(${1 + (t - 61) * 0.006})`, textShadow: "0 0 80px rgba(120,175,240,.45)" }}>23 NİSAN</div>
      <div style={{ width: 520 * ip(t, 62.4, 64.2, 0, 1, E.out), height: 2, background: ALTIN, margin: "26px 0 30px" }} />
      <div style={{ fontWeight: 300, fontSize: 40, letterSpacing: 16, color: ALTIN, opacity: ip(t, 62.8, 64.2, 0, 1), marginRight: -16 }}>RONALDO VE MESSI'NİN HİKÂYESİ</div></AbsoluteFill></AbsoluteFill>); };

export const Kay: React.FC<{ s: number; children: React.ReactNode }> = ({ s, children }) => <Sequence from={Math.round(s * FPS)} layout="none">{children}</Sequence>;
export const Acilis: React.FC<{ ses?: boolean }> = ({ ses }) => { const f = useCurrentFrame();
  return (<AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
    <Goster a={6.0} b={13.6} gir={0.9} cik={0.5}><Ikisi /></Goster><Goster a={0} b={6.6} cik={0.7}><Isiklar /></Goster>
    <Goster a={13.4} b={20.95}><Penalti /></Goster>
    <Kay s={1}><Goster a={20.7} b={25} gir={0.8} cik={1}><Kacirdi /></Goster><Goster a={24.5} b={29.3} cik={1}><Sifir /></Goster>
      <Goster a={MON} b={MON + 9 * ADIM}><Yillar /></Goster><Goster a={33.15} b={56.7}><Madrid /></Goster></Kay>
    <Kay s={15.4}><Goster a={42.2} b={50.8} cik={0.6}><Forma /></Goster><Goster a={50.4} b={53.5} gir={0.6}><Duello /></Goster>
      <Goster a={53.5} b={60} cik={0.8}><Ayni /></Goster><Goster a={60} b={67.6} cik={1.6}><Baslik /></Goster></Kay>
    <div style={{ position: "absolute", inset: -512, backgroundImage: `url(${D("gren.png")})`, backgroundPosition: `${Math.floor(rnd(f) * 512)}px ${Math.floor(rnd(f + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.17 }} />
    <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: BANT, background: "#000" }} /><div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: BANT, background: "#000" }} />
    {ses && <Audio src={D("miks.wav")} />}
  </AbsoluteFill>); };
export const DuelloComposition = () => <Composition id="Duello0" component={Acilis} durationInFrames={SURE * FPS} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
