// "23 Nisan" açılış bölümü (0). 1920x1080, 24 fps, 2.39 sinemaskop.
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import OLCU from "./duello_olcu.json";
import DIREK from "./duello_direk.json";
loadFont({ family: "OswaldV", url: staticFile("Oswald.ttf"), weight: "200 700" });

const FPS = 24, SURE = 68, W = 1920, H = 1080, BANT = 138;
const KOYU = "#04060B", BUZ = "#9FD3FF", ALTIN = "#E9C988";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.6, 0, 0.9, 0.4), io: Easing.bezier(0.65, 0, 0.35, 1), sin: Easing.bezier(0.37, 0, 0.63, 1), lin: (x: number) => x };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.sin) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const D = (s: string) => staticFile(`duello/${s}`);

type Ad = keyof typeof OLCU;
const Kat: React.FC<{ s: Ad; ax: number; ay: number; x: number; y: number; k: number; f?: string; o?: number; style?: React.CSSProperties }> = ({ s, ax, ay, x, y, k, f, o = 1, style }) => {
  const [, , w, h] = OLCU[s];
  return <Img src={D(`${s}.png`)} style={{ position: "absolute", left: 0, top: 0, width: w, height: h, maxWidth: "none", transformOrigin: `${ax}px ${ay}px`, transform: `translate(${x - ax}px,${y - ay}px) scale(${k})`, filter: f, opacity: o, ...style }} />; };
const Res: React.FC<{ s: string; k?: number; x?: number; y?: number; o?: number; f?: string; org?: string }> = ({ s, k = 1, x = 0, y = 0, o = 1, f, org = "50% 50%" }) => (
  <Img src={D(s)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transformOrigin: org, transform: `translate(${x}px,${y}px) scale(${k})`, opacity: o, filter: f }} />);
const Sis: React.FC<{ bas: number; o?: number; k?: number; y?: number; ters?: boolean }> = ({ bas, o = 0.4, k = 1.2, y = 0, ters }) => (
  <Sequence from={Math.round(bas * FPS)} layout="none"><OffthreadVideo muted src={D("sis.mp4")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", mixBlendMode: "screen", opacity: o, WebkitMaskImage: "linear-gradient(180deg, transparent 0%, #000 38%)", transform: `translateY(${y}px) scale(${ters ? -k : k},${k})` }} /></Sequence>);
const Duman: React.FC<{ y: number; hiz?: number; o?: number; renk?: string; k?: number }> = ({ y, hiz = 16, o = 0.2, renk = "#BFD8F0", k = 1.6 }) => { const t = useT();
  return <div style={{ position: "absolute", left: -800, top: y, width: 4400, height: 1200, backgroundColor: renk, opacity: o, transform: `translateX(${-t * hiz}px) scale(${k})`, WebkitMaskImage: `url(${D("duman.png")})`, WebkitMaskSize: "1600px 1200px", WebkitMaskRepeat: "repeat-x" }} />; };
const Toz: React.FC<{ n?: number; seed?: number; o?: number }> = ({ n = 34, seed = 0, o = 1 }) => { const t = useT();
  return <>{Array.from({ length: n }, (_, i) => { const z = 0.4 + rnd(i * 7 + seed) * 1.8, y = (((rnd(i * 3 + seed) * 1200 - t * 16 * z) % 1200) + 1200) % 1200 - 60;
    return <div key={i} style={{ position: "absolute", left: rnd(i + seed) * W + Math.sin(t * 0.5 + i) * 20 * z, top: y, width: 3.4 * z, height: 3.4 * z, borderRadius: 9, background: "#FFF3DC", opacity: o * (0.1 + 0.35 * rnd(i * 11 + seed)), filter: z > 1.6 ? "blur(2.5px)" : undefined }} />; })}</>; };
const Kart: React.FC<{ a: number; b: number; ust: string; alt?: string; y?: number; x?: number; hiza?: "left" | "center" | "right"; boy?: number }> = ({ a, b, ust, alt, y = 780, x = 170, hiza = "left", boy = 92 }) => { const t = useT(); if (t < a || t > b) return null;
  const p = ip(t, a, a + 1.4, 0, 1, E.out), o = p * (1 - ip(t, b - 0.7, b, 0, 1));
  return <div style={{ position: "absolute", left: hiza === "left" ? x : 0, right: hiza === "left" ? undefined : hiza === "right" ? x : 0, top: y, textAlign: hiza, opacity: o, color: "white", fontFamily: "OswaldV" }}>
    <div style={{ fontWeight: 300, fontSize: boy, letterSpacing: 10 + (1 - p) * 26, lineHeight: 1.1, textShadow: "0 0 40px rgba(0,0,0,.7)" }}>{ust}</div>
    {alt && <div style={{ fontWeight: 300, fontSize: 34, letterSpacing: 12, marginTop: 14, color: "#CFE6FF", textShadow: "0 0 14px rgba(0,0,0,.9)", opacity: ip(t, a + 0.6, a + 1.6, 0, 1) }}>{alt}</div>}</div>; };
const Goster: React.FC<{ a: number; b: number; gir?: number; cik?: number; children: React.ReactNode }> = ({ a, b, gir = 0, cik = 0, children }) => { const t = useT(); if (t < a - 1e-6 || t >= b) return null;
  return <AbsoluteFill style={{ opacity: (gir ? ip(t, a, a + gir, 0, 1) : 1) * (cik ? 1 - ip(t, b - cik, b, 0, 1) : 1) }}>{children}</AbsoluteFill>; };

/* 0 – 6.3 : karanlıkta ışıklar yanar */
const YAN = [1.25, 1.75, 2.1];
const Isiklar: React.FC = () => {
  const t = useT(), i = Math.min(DIREK.length - 1, Math.round(t * 24 * 0.92)), dx = DIREK[i][0] - 26, dy = DIREK[i][1];
  const guc = YAN.reduce((g, y, j) => g + (t >= y ? (t - y < 0.22 ? (Math.floor(t * 24) % 2 ? 0.25 : 1) : 1) * [0.4, 0.3, 0.3][j] : 0), 0);
  const nab = guc * (0.96 + 0.04 * Math.sin(t * 9)), k = 1.06 + t * 0.012;
  return (<AbsoluteFill style={{ background: "#000" }}><AbsoluteFill style={{ transform: `scale(${k})`, transformOrigin: "60% 45%", opacity: ip(t, 0.3, 1.2, 0, 1) }}>
    <OffthreadVideo muted playbackRate={0.92} src={D("s1.mp4")} style={{ width: "100%", height: "100%", filter: `grayscale(.75) contrast(1.35) brightness(${0.16 + 0.12 * guc})` }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, #071226 0%, #0A1A33 45%, #04070D 75%)", mixBlendMode: "color", opacity: 0.9 }} />
    <div style={{ position: "absolute", left: dx - 1500, top: dy - 1500, width: 3000, height: 3000, background: "radial-gradient(circle, rgba(200,226,255,.62) 0%, rgba(120,175,240,.28) 9%, rgba(60,110,190,.12) 24%, transparent 55%)", opacity: nab, mixBlendMode: "screen" }} />
    <div style={{ position: "absolute", left: dx - 1700, top: dy - 5, width: 3400, height: 10, background: "radial-gradient(ellipse, rgba(190,220,255,.9), transparent 62%)", opacity: nab * 0.75, mixBlendMode: "screen", filter: "blur(3px)" }} />
    {Array.from({ length: 16 }, (_, j) => { const lx = dx - 78 + (j % 8) * 22.5, ly = dy - 12 + Math.floor(j / 8) * 25; return t >= YAN[j % 3] && <div key={j} style={{ position: "absolute", left: lx - 15, top: ly - 15, width: 30, height: 30, borderRadius: 30, background: "radial-gradient(circle, white 22%, rgba(210,232,255,.75) 42%, transparent 72%)", opacity: guc }} />; })}
    <div style={{ position: "absolute", left: dx - 900, top: dy, width: 1800, height: 900, background: "conic-gradient(from 132deg at 50% 0%, transparent 0deg, rgba(150,195,250,.20) 20deg, rgba(180,215,255,.30) 48deg, rgba(150,195,250,.20) 76deg, transparent 96deg)", opacity: nab, mixBlendMode: "screen", WebkitMaskImage: "linear-gradient(180deg, #000 0%, transparent 95%)" }} />
  </AbsoluteFill><Duman y={330} o={0.16 * guc} hiz={30} /><Sis bas={1.3} o={0.32} y={260} k={1.4} /><Kart a={2.7} b={6.2} ust="23 NİSAN 2008" alt="CAMP NOU  ·  BARSELONA" y={735} /></AbsoluteFill>);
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

/* 13.4 – 20 : penaltı noktası */
const VUR = 19.6;
const Penalti: React.FC = () => {
  const t = useT(), yak = ip(t, 13.4, VUR, 0, 1, E.sin), v = Math.max(0, t - VUR), uc = Math.pow(Math.min(1, v / 0.3), 2.2);
  const td = 210 + yak * 95 + uc * 5200, tx = 960 - uc * 260, ty = 770 - yak * 8 - uc * 420, kare = v > 0 ? Math.floor(v * 110) % 16 : 0;
  const fig = ip(t, 15.7, 16.9, 0, 1);
  return (<AbsoluteFill style={{ background: "#010204" }}>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 60% 50% at 50% 44%, rgba(70,115,175,.5), rgba(8,14,26,.6) 60%, #010204 100%)" }} />
    {[[260, 250], [610, 205], [1310, 205], [1660, 250]].map(([x, y], i) => <div key={i} style={{ position: "absolute", left: x - 260, top: y - 260, width: 520, height: 520, background: "radial-gradient(circle, rgba(225,238,255,.95) 0%, rgba(160,200,250,.4) 9%, rgba(90,140,210,.12) 30%, transparent 62%)", filter: "blur(4px)", mixBlendMode: "screen" }} />)}
    <Duman y={150} o={0.2} hiz={22} />
    <Kat s="r10" ax={256} ay={1000} x={925} y={566 - yak * 6} k={0.31 + yak * 0.025} f="brightness(.05) blur(5px) drop-shadow(0 0 16px rgba(150,195,250,.75))" o={fig} />
    <div style={{ position: "absolute", left: -400, right: -400, top: 690, height: 640, transform: `perspective(900px) rotateX(42deg) scale(${1.06 + yak * 0.05})`, transformOrigin: "50% 0" }}><Img src={D("cim.jpg")} style={{ width: "100%", height: "100%", filter: "brightness(1.5)" }} />
      <div style={{ position: "absolute", left: "50%", top: 78, width: 330, height: 130, marginLeft: -165, borderRadius: "50%", background: "radial-gradient(ellipse, rgba(235,242,250,.92) 45%, rgba(235,242,250,.5) 62%, transparent 72%)" }} /></div>
    <AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 58%, rgba(120,165,220,.10) 63%, transparent 70%), radial-gradient(ellipse 62% 75% at 50% 62%, transparent 40%, rgba(1,2,4,.93) 100%)" }} />
    <div style={{ position: "absolute", left: 960 - td * 0.62, top: 770 + td * 0.38, width: td * 1.24, height: td * 0.24, borderRadius: "50%", background: "radial-gradient(ellipse, rgba(0,0,0,.92), transparent 70%)", opacity: 1 - uc }} />
    <Img src={D(`top${String(kare).padStart(2, "0")}.png`)} style={{ position: "absolute", left: tx - td / 2, top: ty - td / 2, width: td, height: td, filter: v > 0 ? `blur(${uc * 14}px)` : undefined }} />
    <Sis bas={14.2} o={0.22} y={330} k={1.3} /><Toz n={24} seed={40} />
    <AbsoluteFill style={{ background: "#000", opacity: ip(t, VUR + 0.22, VUR + 0.31, 0, 1, E.lin) }} />
  </AbsoluteFill>);
};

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
const Yillar: React.FC = () => { const t = useT(), i = Math.max(0, Math.min(8, Math.floor((t - MON) / ADIM + 1e-4))), u = (t - MON) / ADIM - i, kr = [0, 1, 2, 3, -1, 4, 5, 6, 7][i], yon = i % 2 ? 1 : -1;
  return (<AbsoluteFill style={{ background: "#000" }}>{kr >= 0 ? <Res s={`mo${kr}.jpg`} k={1.16 - u * 0.05} x={yon * (18 - u * 26)} /> : <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, rgba(225,238,255,.95), rgba(110,165,235,.35) 22%, #02040a 62%)" }} />}
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 75% 80% at 50% 50%, transparent 40%, rgba(2,4,9,.8) 100%)" }} />
    <div style={{ position: "absolute", left: 0, right: 0, bottom: 190, textAlign: "center", fontFamily: "OswaldV", fontWeight: 300, fontSize: 76, letterSpacing: 26, color: "white", textShadow: "0 0 30px #000" }}>{2009 + i}</div></AbsoluteFill>); };

/* 33.15 – 41 : Madrid, pamuk */
const Madrid: React.FC = () => { const t = useT(), u = t - 33.15, pat = Math.max(0, t - 40.72), fl = Math.exp(-pat * 2.4) * (pat > 0 ? 1 : 0);
  return (<AbsoluteFill style={{ background: KOYU }}><Res s="f20.jpg" k={1.15 + u * 0.004} x={-u * 4} f={`brightness(${1 + fl * 2.2})`} /><Duman y={200} o={0.12} />
    {Array.from({ length: 26 }, (_, i) => { const p = Math.max(0, Math.sin(t * (2 + rnd(i) * 3) + i * 7)); return <div key={i} style={{ position: "absolute", left: rnd(i + 3) * 1920, top: 140 + rnd(i * 5) * 420, width: 26, height: 26, borderRadius: 30, background: "radial-gradient(circle,#fff,rgba(190,215,255,.3) 40%,transparent 70%)", opacity: Math.pow(p, 14) * 0.8 + fl * rnd(i * 9) }} />; })}
    <Kat s="m17" ax={400} ay={360} x={1210 - u * 3} y={510} k={1.3 + u * 0.022} />
    <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(4,6,11,.85) 0%, rgba(4,6,11,.25) 42%, transparent 65%), linear-gradient(180deg, transparent 60%, rgba(4,6,11,.75) 92%)" }} />
    <Kart a={33.5} b={37.6} ust="23 NİSAN 2017" alt="SANTIAGO BERNABÉU  ·  MADRİD" y={690} />
    <AbsoluteFill style={{ background: "white", opacity: fl * 0.34 }} /></AbsoluteFill>); };

/* 42.4 – 50.6 : forma */
const Forma: React.FC = () => { const t = useT(), g = ip(t, 44.3, 48.2, 0, 1, Easing.bezier(0.5, 0, 0.15, 1)), u = t - 42.4;
  // 10 numaranın kumaşından başlar, bütün stada açılır
  const k = 2.7 - g * 1.93 - u * 0.004, x = 960 + g * 60, y = 560 - u * 14 * (1 - g) + g * 40;
  return (<AbsoluteFill style={{ background: KOYU }}><Res s="f21.jpg" k={1.5 - g * 0.36} y={-20} f={`blur(${5 - g * 2}px) brightness(${0.35 + g * 0.55})`} />
    {Array.from({ length: 34 }, (_, i) => { const p = Math.max(0, Math.sin(t * (2.4 + rnd(i) * 3) + i * 5)); return <div key={i} style={{ position: "absolute", left: rnd(i + 13) * 1920, top: 130 + rnd(i * 5 + 1) * 480, width: 34, height: 34, borderRadius: 30, background: "radial-gradient(circle,#fff,rgba(190,215,255,.35) 35%,transparent 70%)", opacity: g * Math.pow(p, 10) }} />; })}
    <Kat s="m_forma" ax={1070} ay={560} x={x} y={y} k={k} f={`brightness(${ip(t, 42.4, 43.6, 0.25, 0.8) + g * 0.22})`} />
    <Sis bas={45.2} o={0.25} y={280} k={1.5} /><AbsoluteFill style={{ background: "radial-gradient(ellipse 72% 85% at 55% 48%, transparent 45%, rgba(3,5,10,.85) 100%)" }} /><Toz n={30} seed={90} /></AbsoluteFill>); };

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

export const Acilis: React.FC<{ ses?: boolean }> = ({ ses }) => { const f = useCurrentFrame(), t = f / FPS;
  return (<AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
    <Goster a={6.0} b={13.6} gir={0.9} cik={0.5}><Ikisi /></Goster><Goster a={0} b={6.6} cik={0.7}><Isiklar /></Goster>
    <Goster a={13.4} b={20}><Penalti /></Goster>
    <Goster a={20.7} b={25} gir={0.8} cik={1}><Kacirdi /></Goster><Goster a={24.5} b={29.3} cik={1}><Sifir /></Goster>
    <Goster a={MON} b={MON + 9 * ADIM}><Yillar /></Goster><Goster a={33.15} b={41.9} cik={0.5}><Madrid /></Goster>
    <Goster a={42.4} b={50.8} gir={0.5} cik={0.6}><Forma /></Goster><Goster a={50.4} b={53.5} gir={0.6}><Duello /></Goster>
    <Goster a={53.5} b={60} cik={0.8}><Ayni /></Goster><Goster a={60} b={68} cik={1.6}><Baslik /></Goster>
    <div style={{ position: "absolute", inset: -512, backgroundImage: `url(${D("gren.png")})`, backgroundPosition: `${Math.floor(rnd(f) * 512)}px ${Math.floor(rnd(f + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.17 }} />
    <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: BANT, background: "#000" }} /><div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: BANT, background: "#000" }} />
    {ses && <Audio src={D("miks.wav")} />}{t < 0 && null}
  </AbsoluteFill>); };
export const DuelloComposition = () => <Composition id="Duello0" component={Acilis} durationInFrames={SURE * FPS} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
