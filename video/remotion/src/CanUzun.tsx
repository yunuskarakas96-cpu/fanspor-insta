// fenerbahce-golcu: @fanspor.tr Shorts
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./canuzun_kelimeler.json";
import OLCU from "./canuzun_olcu.json";

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Barlow", url: staticFile("BarlowCondensed-ExtraBoldItalic.ttf") });

const FPS = 60, SURE = 31.8, W = 1080, H = 1920;
const ALTIN = "#FFC93C", ZEMIN = "#05070D", KIRMIZI = "#E30A17";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const s = (p: string) => staticFile(`canuzun/${p}`);

/* ---------- temel ---------- */
const Kat: React.FC<{ s: keyof typeof OLCU; ax: number; ay: number; x: number; y: number; k: number; r?: number; f?: string; o?: number }> = ({ s: ad, ax, ay, x, y, k, r = 0, f, o = 1 }) => {
  const [w, h] = OLCU[ad];
  return <Img src={s(`${ad}.png`)} style={{ position: "absolute", left: 0, top: 0, width: w, height: h, maxWidth: "none", transformOrigin: `${ax}px ${ay}px`, transform: `translate(${x - ax}px, ${y - ay}px) rotate(${r}deg) scale(${k})`, filter: f, opacity: o }} />;
};
// fotoğraftaki (ax, ay) noktasını ekranda (x, y)'ye oturtur
const Foto: React.FC<{ ad: string; w: number; ax: number; ay: number; x: number; y: number; k: number; f?: string; r?: number }> = ({ ad, w, ax, ay, x, y, k, f, r = 0 }) => (
  <Img src={s(`${ad}.jpg`)} style={{ position: "absolute", left: 0, top: 0, width: w, maxWidth: "none", transformOrigin: `${ax}px ${ay}px`, transform: `translate(${x - ax}px, ${y - ay}px) rotate(${r}deg) scale(${k})`, filter: f }} />);
const Fon: React.FC<{ s: string; k?: number; x?: number; y?: number; o?: number; f?: string }> = ({ s: ad, k = 1.06, x = 0, y = 0, o = 1, f }) => (
  <Img src={s(`${ad}.jpg`)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: `translate(${x}px, ${y}px) scale(${k})`, opacity: o, filter: f }} />);
const Duman: React.FC<{ y: number; hiz?: number; o?: number; renk?: string; k?: number }> = ({ y, hiz = 40, o = 0.3, renk = "white", k = 1.4 }) => {
  const t = useT();
  return <div style={{ position: "absolute", left: -300, top: y, width: 1700, height: 1200, backgroundColor: renk, opacity: o, transform: `scale(${k})`, WebkitMaskPosition: `${-t * hiz}px 0px`, WebkitMaskImage: `url(${s("duman.png")})`, WebkitMaskSize: "3200px 1200px", WebkitMaskRepeat: "repeat-x" }} />;
};
const Golge: React.FC<{ g?: string }> = ({ g }) => <AbsoluteFill style={{ background: g ?? "linear-gradient(180deg, rgba(5,7,13,.55) 0%, rgba(5,7,13,0) 26%, rgba(5,7,13,0) 58%, rgba(5,7,13,.9) 100%)" }} />;
const Yaz: React.FC<{ x: number; y: number; b: number; renk?: string; aile?: string; style?: React.CSSProperties; children: React.ReactNode }> = ({ x, y, b, renk = "white", aile = "Anton", style, children }) => (
  <div style={{ position: "absolute", left: x, top: y, fontFamily: aile, fontSize: b, lineHeight: 1, color: renk, whiteSpace: "nowrap", transform: "translate(-50%,-50%)", letterSpacing: aile === "Anton" ? -b * 0.012 : 1, ...style }}>{children}</div>);
const Yuksel: React.FC<{ t: number; a: number; x: number; y: number; b: number; renk?: string; aile?: string; c?: number; golge?: string; children: React.ReactNode }> = ({ t, a, x, y, b, renk, aile, c, golge = "0 10px 40px rgba(0,0,0,.8), 0 3px 8px rgba(0,0,0,.5)", children }) => {
  const p = ip(t, a, a + 0.36, 0, 1), q = c ? ip(t, c, c + 0.2, 0, 1, E.in) : 0;
  return <Yaz x={x} y={y} b={b} renk={renk} aile={aile} style={{ overflow: "hidden", padding: `${b * 0.16}px ${b * 0.12}px`, opacity: t < a || q >= 1 ? 0 : 1 }}>
    <span style={{ display: "inline-block", transform: `translateY(${(1 - p) * 125 - q * 125}%) rotate(${(1 - p) * 5}deg)`, transformOrigin: "0 100%", textShadow: golge }}>{children}</span></Yaz>;
};
const Cak: React.FC<{ t: number; a: number; x: number; y: number; b: number; renk?: string; r?: number; golge?: string; children: React.ReactNode }> = ({ t, a, x, y, b, renk, r = 0, golge = "0 14px 50px rgba(0,0,0,.85)", children }) => {
  const p = yay(t, a, 19, 0.6); return t < a ? null : <Yaz x={x} y={y} b={b} renk={renk} style={{ transform: `translate(-50%,-50%) rotate(${r}deg) scale(${1.75 - 0.75 * p})`, textShadow: golge }}>{children}</Yaz>;
};
const Cevir: React.FC<{ a: number; b: number; children: React.ReactNode }> = ({ a, b, children }) => { const t = useT(); return t >= a - 1e-6 && t < b ? <AbsoluteFill style={{ overflow: "hidden" }}>{children}</AbsoluteFill> : null; };


const Logo: React.FC<{ ad: string; x: number; y: number; h: number; r?: number; o?: number; f?: string }> = ({ ad, x, y, h, r = 0, o = 1, f }) => { const [w, H0] = OLCU[("l_" + ad) as keyof typeof OLCU], b = (h * w) / H0;
  return <Img src={s(`l_${ad}.png`)} style={{ position: "absolute", left: x - b / 2, top: y - h / 2, width: b, height: h, transform: `rotate(${r}deg)`, opacity: o, filter: f ?? "drop-shadow(0 24px 40px rgba(0,0,0,.7))" }} />; };
const Damga: React.FC<{ t: number; a: number; x: number; y: number; b: number; r?: number; renk?: string; children: React.ReactNode }> = ({ t, a, x, y, b, r = -7, renk = KIRMIZI, children }) => { const p = yay(t, a, 20, 0.6); return t < a ? null :
  <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) rotate(${r}deg) scale(${2.2 - 1.2 * p})`, opacity: Math.min(1, p * 3), background: renk, borderRadius: b * 0.16, padding: `${b * 0.06}px ${b * 0.3}px`, fontFamily: "Anton", fontSize: b, lineHeight: 1.28, color: "white", whiteSpace: "nowrap", boxShadow: "0 24px 60px rgba(0,0,0,.6)" }}>{children}</div>; };
const Carpi: React.FC<{ x: number; y: number; b: number; p: number }> = ({ x, y, b, p }) => p <= 0 ? null : <svg width={b} height={b} viewBox="0 0 100 100" style={{ position: "absolute", left: x - b / 2, top: y - b / 2, filter: "drop-shadow(0 10px 20px rgba(0,0,0,.7))" }}><path d="M12 12L88 88M88 12L12 88" stroke={KIRMIZI} strokeWidth={13} strokeLinecap="round" strokeDasharray={216} strokeDashoffset={216 * (1 - p)} /></svg>;
const Kart: React.FC<{ x: number; y: number; k?: number; r?: number; o?: number; children: React.ReactNode }> = ({ x, y, k = 1, r = 0, o = 1, children }) => (
  <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) rotate(${r}deg) scale(${k})`, opacity: o, background: "#F7F3EA", borderRadius: 22, padding: "16px 26px 18px", boxShadow: "0 20px 50px rgba(0,0,0,.55)", whiteSpace: "nowrap" }}>
    <div style={{ width: 120, height: 12, background: KIRMIZI, borderRadius: 6, marginBottom: 10 }} /><div style={{ fontFamily: "Anton", fontSize: 54, lineHeight: 1.15, color: "#14161D" }}>{children}</div></div>);


const FBS = "#FFE100", LAC = "#0B2A6B";
// fiyat grafiği: 60'tan 35'e çakılır
const Dusus: React.FC = () => {
  const t = useT(), d = ip(t, 0.15, 2.5, 0, 1, Easing.bezier(0.5, 0, 0.2, 1)), v = Math.round(60 - 25 * d), pts: [number, number][] = [[-20, 520], [170, 470], [300, 640], [430, 600], [610, 980], [740, 930], [930, 1330], [1100, 1400]], c = ip(t, 3.86, 4.14, 0, 1, E.in);
  const yol = pts.map((p, i) => (i ? "L" : "M") + p.join(" ")).join("");
  return (<AbsoluteFill style={{ background: ZEMIN }}><div style={{ position: "absolute", inset: 0, transform: `translateY(${c * -500}px) scale(${1 + c * 0.5})` }}>
    <Fon s="bg_fb" k={1.15 + t * 0.01} f="brightness(.55) saturate(.5)" /><Duman y={400} o={0.22} renk="#FF6A6A" hiz={90} />
    <svg width={W} height={H} style={{ position: "absolute" }}><defs><linearGradient id="k" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stopColor="rgba(227,10,23,.55)" /><stop offset="1" stopColor="rgba(227,10,23,0)" /></linearGradient><clipPath id="ac"><rect x={0} y={0} width={1080 * Math.max(0.06, d)} height={H} /></clipPath></defs>
      {[500, 750, 1000, 1250].map((y) => <line key={y} x1={0} x2={W} y1={y} y2={y} stroke="rgba(255,255,255,.1)" strokeWidth={3} />)}
      <g clipPath="url(#ac)"><path d={yol + "L1100 1700L-20 1700Z"} fill="url(#k)" /><path d={yol} fill="none" stroke={KIRMIZI} strokeWidth={20} strokeLinejoin="round" /></g></svg>
    <Kat s="can" ax={640} ay={0} x={540} y={560 - t * 7} k={0.82 + t * 0.01} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.78) 0%, rgba(5,7,13,.2) 30%, rgba(5,7,13,0) 46%, rgba(5,7,13,.35) 62%, rgba(5,7,13,1) 86%)" />
    <Yuksel t={t} a={-0.5} x={575} y={165} b={140}>CAN UZUN</Yuksel>
    <Yaz x={360} y={400} b={330} renk={d > 0.98 ? ALTIN : "white"} style={{ textShadow: "0 14px 50px #000" }}>{v}</Yaz><Yaz x={790} y={440} b={126} style={{ textShadow: "0 10px 40px #000" }}>MİLYON €</Yaz>
    {t > 2.2 && <Damga t={t} a={2.26} x={540} y={1345} b={156}>-25 MİLYON €</Damga>}
  </div></AbsoluteFill>);
};
const Masa: React.FC = () => {
  const t = useT(), u = t - 4.0, l = yay(t, 5.02, 14, 0.55);
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_fb" k={1.1 + u * 0.03} f="brightness(1.35)" /><Duman y={500} o={0.26} renk={FBS} hiz={100} />
    {l > 0 && <><div style={{ position: "absolute", left: 540 - 300 * l, top: 1180, width: 600 * l, height: 80, borderRadius: "50%", background: "rgba(0,0,0,.6)", filter: "blur(18px)" }} /><Logo ad="fenerbahce" x={540} y={830 - (1 - Math.min(1, l)) * 1200} h={700 * (0.8 + 0.2 * l)} r={(1 - Math.min(1, l)) * 90} /></>}
    <Golge /><Yuksel t={t} a={4.24} x={575} y={210} b={170}>MASADA</Yuksel>{t > 5.05 && <Cak t={t} a={5.1} x={540} y={1390} b={178} renk={FBS}>FENERBAHÇE</Cak>}
  </AbsoluteFill>);
};
const Yazin: React.FC = () => {
  const t = useT(), u = t - 6.25, l = yay(t, 6.7, 14, 0.6), e = yay(t, 8.36, 14, 0.6), x = ip(t, 10.4, 10.7, 0, 1);
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_gs" k={1.15 + u * 0.015} f={`brightness(1.05) saturate(${1 - x})`} /><Duman y={400} o={0.24} renk="#FFB45A" hiz={90} />
    <Yuksel t={t} a={6.3} x={580} y={165} b={110} aile="Barlow">YAZIN NE OLDU?</Yuksel>
    {l > 0 && <Logo ad="galatasaray" x={270 - (1 - Math.min(1, l)) * 700} y={500} h={440} f={`saturate(${1 - x}) drop-shadow(0 24px 40px rgba(0,0,0,.7))`} />}
    {e > 0 && <Logo ad="eintracht-frankfurt" x={810 + (1 - Math.min(1, e)) * 700} y={510} h={360} />}
    <Kat s="can" ax={640} ay={0} x={540} y={800 - u * 6} k={0.72 + u * 0.006} f={`saturate(${1 - x * 0.8}) brightness(${1 - x * 0.3})`} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.5) 0%, rgba(5,7,13,0) 20%, rgba(5,7,13,0) 52%, rgba(5,7,13,.6) 68%, rgba(5,7,13,1) 86%)" />
    {t > 8.85 && <Cak t={t} a={8.9} x={540} y={1380} b={186} renk={ALTIN}>60 MİLYON €</Cak>}
    {t > 10.36 && <Damga t={t} a={10.4} x={540} y={960} b={230} r={-9}>OLMADI</Damga>}
  </AbsoluteFill>);
};
// istenen / teklif sütunları ve 10 milyonluk boşluk
const Fark: React.FC = () => {
  const t = useT(), u = t - 11.1, a = ip(t, 11.5, 12.6, 0, 1), b = ip(t, 14.2, 15.3, 0, 1), k = 26, TB = 1400, h1 = 35 * k * a, h2 = 25 * k * b, f = ip(t, 17.0, 17.4, 0, 1, E.io), n = 0.5 + 0.5 * Math.sin(t * 9);
  const sut = (x: number, h: number, v: number, c: string, logo: string, yz: string) => <><div style={{ position: "absolute", left: x - 160, top: TB - h, width: 320, height: h, background: c, borderRadius: "26px 26px 0 0", boxShadow: "0 0 70px rgba(0,0,0,.5), inset 0 6px 0 rgba(255,255,255,.4)" }} />{h > 40 && <><Yaz x={x} y={TB - h + 135} b={210} renk="white" style={{ textShadow: "0 8px 30px rgba(0,0,0,.6)" }}>{v}</Yaz><Logo ad={logo} x={x} y={TB - 170} h={210} /><Yaz x={x} y={TB - h - 60} b={72} aile="Barlow">{yz}</Yaz></>}</>;
  return (<AbsoluteFill style={{ background: "radial-gradient(circle at 50% 30%, #1B2C57, #060A16 75%)" }}><Duman y={300} o={0.18} renk="#8FB6FF" hiz={80} />
    <div style={{ position: "absolute", inset: 0, transform: `scale(${1 + u * 0.006})`, transformOrigin: "50% 70%" }}>
    {t < 14.4 && <div style={{ position: "absolute", inset: 0, WebkitMaskImage: "linear-gradient(180deg, black 1150px, transparent 1395px)", transform: `translateX(${ip(t, 14.0, 14.35, 0, 700, E.in) + (1 - ip(t, 11.15, 11.6, 0, 1)) * 700}px)` }}><Kat s="can" ax={640} ay={0} x={760} y={520} k={0.56} /></div>}
    {sut(290, h1, Math.round(35 * a), "linear-gradient(180deg,#E30A17,#5E0710)", "eintracht-frankfurt", f > 0 ? "" : "İSTENEN")}
    {t > 14.1 && sut(790, h2, Math.round(25 * b), `linear-gradient(180deg,#2B5FD9,${LAC})`, "fenerbahce", f > 0 ? "" : "TEKLİF")}
    {f > 0 && <><div style={{ position: "absolute", left: 630, top: TB - 35 * k, width: 320, height: 10 * k * f, border: `7px dashed ${FBS}`, borderRadius: 26, boxSizing: "border-box", background: `rgba(255,225,0,${0.1 + 0.14 * n})` }} />{t > 17.45 && <Cak t={t} a={17.5} x={790} y={TB - 30 * k} b={190} renk={FBS}>10?</Cak>}</>}
    <div style={{ position: "absolute", left: 60, top: TB, width: 960, height: 8, background: "rgba(255,255,255,.5)" }} /></div>
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.3) 0%, rgba(5,7,13,0) 20%, rgba(5,7,13,0) 74%, rgba(5,7,13,.95) 88%)" />
    <Yuksel t={t} a={11.3} c={16.9} x={585} y={165} b={130}>MİLYON EURO</Yuksel>{t < 16.8 && <Damga t={t} a={13.5} x={800} y={330} b={92} r={5}>İDDİA</Damga>}
    <Yuksel t={t} a={16.98} x={585} y={165} b={130}>ARADAKİ FARK</Yuksel><Yuksel t={t} a={17.6} x={540} y={330} b={150} renk={FBS}>10 MİLYON €</Yuksel>
  </AbsoluteFill>);
};
const Sezon: React.FC = () => {
  const t = useT(), u = t - 18.65, g = ip(t, 18.65, 19.0, 0, 1);
  const kut = (a: number, x: number, v: number, yz: string, c: string) => { const p = yay(t, a, 16, 0.62); return p <= 0 ? null : <div style={{ position: "absolute", left: x - 155, top: 1120, width: 310, height: 370, transform: `scale(${p})`, borderRadius: 34, background: "rgba(8,11,20,.9)", border: `5px solid ${c}`, boxSizing: "border-box" }}><Yaz x={150} y={140} b={230} renk={c}>{Math.round(v * ip(t, a, a + 0.4, 0, 1))}</Yaz><Yaz x={150} y={300} b={84}>{yz}</Yaz></div>; };
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_fb" k={1.2 + u * 0.012} /><Duman y={400} o={0.24} renk="#8FB6FF" hiz={90} />
    <Kat s="can" ax={640} ay={0} x={540 + (1 - g) * 900} y={330 - u * 7} k={0.94 + u * 0.01} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.55) 0%, rgba(5,7,13,0) 24%, rgba(5,7,13,0) 44%, rgba(5,7,13,.7) 64%, rgba(5,7,13,1) 84%)" />
    <Yuksel t={t} a={18.75} c={20.05} x={540} y={1250} b={210} renk={ALTIN}>DEĞER Mİ?</Yuksel><Yuksel t={t} a={20.2} x={585} y={165} b={130}>BU SEZON</Yuksel>
    {kut(20.72, 200, 14, "MAÇ", "#FFFFFF")}{kut(21.48, 540, 4, "GOL", FBS)}{kut(22.48, 880, 8, "ASİST", "#4F8BFF")}
  </AbsoluteFill>);
};
const Emre: React.FC = () => {
  const t = useT(), u = t - 24.05, g = ip(t, 24.05, 24.5, 0, 1), p = yay(t, 25.2, 15, 0.65), tel = t > 26.1 ? Math.sin(t * 60) * 7 * (Math.sin(t * 7) > 0 ? 1 : 0) : 0;
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_fb" k={1.25 + u * 0.014} f="brightness(1.15)" /><Duman y={400} o={0.25} renk={FBS} hiz={90} />
    <Kat s="emre" ax={560} ay={0} x={330 - (1 - g) * 900} y={420 - u * 7} k={0.92 + u * 0.01} />
    {p > 0 && <div style={{ position: "absolute", left: 610, top: 470, width: 390, height: 700, transform: `translateY(${(1 - Math.min(1, p)) * 1300}px) rotate(${5 + tel * 0.3}deg) translateX(${tel}px)`, borderRadius: 60, background: "#0B0E16", border: "10px solid #3B4254", boxSizing: "border-box", overflow: "hidden", boxShadow: "0 50px 110px rgba(0,0,0,.7)" }}>
      <div style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,#1E3C86,#0A1330)" }} /><div style={{ position: "absolute", left: 85, top: 70, width: 200, height: 200, borderRadius: 99, overflow: "hidden", background: "#C9D4EA", border: "6px solid white", boxSizing: "border-box" }}><Kat s="can" ax={640} ay={0} x={94} y={14} k={0.27} /></div>
      <Yaz x={185} y={330} b={66}>CAN UZUN</Yaz><Yaz x={185} y={400} b={44} aile="Barlow" renk="#A9BDE8">aranıyor...</Yaz>
      <div style={{ position: "absolute", left: 125, top: 500, width: 120, height: 120, borderRadius: 99, background: "#27B457", display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${1 + 0.08 * Math.sin(t * 12)})` }}><svg width={66} height={66} viewBox="0 0 24 24"><path fill="white" d="M6.600 10.800a15 15 0 0 0 6.600 6.600l2.200-2.200a1 1 0 0 1 1-.25 11.400 11.400 0 0 0 3.600.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.500a1 1 0 0 1 1 1c0 1.250.2 2.450.57 3.570a1 1 0 0 1-.25 1z" /></svg></div></div>}
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.6) 0%, rgba(5,7,13,0) 24%, rgba(5,7,13,0) 52%, rgba(5,7,13,.85) 74%, rgba(5,7,13,1) 88%)" />
    <Yuksel t={t} a={24.2} x={612} y={165} b={102}>EMRE BELÖZOĞLU</Yuksel>
    <Yuksel t={t} a={25.3} x={540} y={1255} b={140}>BİZZAT</Yuksel><Yuksel t={t} a={26.55} x={540} y={1430} b={184} renk={FBS}>GÖRÜŞECEK</Yuksel><Damga t={t} a={27.1} x={835} y={1215} b={78} r={6}>İDDİA</Damga>
  </AbsoluteFill>);
};
const Final: React.FC = () => {
  const t = useT(), u = t - 27.9, g = ip(t, 27.9, 28.25, 0, 1), son = ip(t, 30.55, 30.87, 0, 1, E.io), l = yay(t, 29.1, 13, 0.6), metin = "Bence ", tus = Math.floor(Math.max(0, (t - 30.95) / 0.07)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", clipPath: `polygon(0 0, ${g * 135}% 0, ${g * 135 - 35}% 100%, 0 100%)` }}><Fon s="bg_fb" k={1.15 + u * 0.015} f="brightness(1.3)" /><Duman y={400} o={0.25} renk={FBS} hiz={70} />
    {l > 0 && <Logo ad="fenerbahce" x={540} y={960} h={900 * l} o={0.9} f="brightness(.7) drop-shadow(0 0 80px rgba(255,220,60,.4))" />}
    <Kat s="can" ax={640} ay={0} x={540} y={620 - u * 8} k={0.84 + u * 0.012} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.82) 0%, rgba(5,7,13,.4) 26%, rgba(5,7,13,0) 40%, rgba(5,7,13,0) 58%, rgba(5,7,13,1) 88%)" />
    <Yuksel t={t} a={28.56} x={585} y={150} b={118}>CAN UZUN</Yuksel><Yuksel t={t} a={29.12} x={540} y={310} b={146} renk={FBS}>FENERBAHÇE'YE</Yuksel>{t > 29.74 && <Cak t={t} a={29.78} x={540} y={500} b={184}>GELMELİ Mİ?</Cak>}
  </AbsoluteFill>
    {son > 0 && <div style={{ position: "absolute", left: 120, top: 1400, width: 840, height: 140, borderRadius: 70, background: "rgba(248,250,255,.97)", boxShadow: "0 24px 70px rgba(0,0,0,.6)", transform: `translateY(${(1 - son) * 620}px)`, display: "flex", alignItems: "center", padding: "0 22px 0 26px", boxSizing: "border-box" }}>
      <Img src={staticFile("logo.png")} style={{ width: 92, height: 92, objectFit: "contain", background: ZEMIN, borderRadius: 99, padding: 8, boxSizing: "border-box" }} />
      <span style={{ fontFamily: "Barlow", fontSize: 58, marginLeft: 24, color: tus ? "#10131c" : "#7b8396", flex: 1, whiteSpace: "pre" }}>{tus ? metin.slice(0, tus) + (tus > 6 ? "..." : "") : "Yorum yaz"}<span style={{ opacity: imlec ? 1 : 0, color: "#2896FF" }}>|</span></span>
      <div style={{ width: 96, height: 96, borderRadius: 99, background: "#2896FF", display: "flex", alignItems: "center", justifyContent: "center" }}><svg width={48} height={48} viewBox="0 0 24 24"><path d="M12 20V5M5 11.5 12 4.5l7 7" stroke="white" strokeWidth={3.2} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg></div>
    </div>}
  </>);
};

/* ---------- altyazı ---------- */
type K = { w: string; s: number; e: number };
const SAYFA: K[][] = (() => { const o: K[][] = []; let c: K[] = []; (KEL as K[]).forEach((k, i) => { c.push(k); const n = (KEL as K[])[i + 1]; if (c.length === 3 && n && n.w.length <= 3 && /[.,]$/.test(n.w)) return; if (c.length >= 3 || /[.?!:,]$/.test(k.w)) { o.push(c); c = []; } }); if (c.length) o.push(c); return o; })();
const SON_YAZI = 30.58;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < Math.min((SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04, p[p.length - 1].e + 0.45));
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.12, 0, 1), h = p.map((k) => k.w).join(" ").length;
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1592, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Anton", fontSize: h > 24 ? 62 : 72, lineHeight: 1.3, color: t >= k.s - 0.03 && t < k.e + 0.1 ? ALTIN : "white", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95), 0 0 6px rgba(0,0,0,.9)" }}>{k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
const VURUS: [number, number][] = [[2.26, 16], [5.14, 16], [10.4, 16]];
export const CanUzun: React.FC<{ ses?: boolean }> = ({ ses = true }) => {
  const f = useCurrentFrame(), t = f / FPS; let x = 0, y = 0, z = 1;
  for (const [v, g] of VURUS) if (t >= v) { const d = t - v, e = Math.exp(-d * 11); x += Math.sin(d * 95) * g * e * 0.6; y += Math.cos(d * 80) * g * e; z += (g / 900) * e; }
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <AbsoluteFill style={{ transform: `translate(${x}px,${y}px) scale(${z + 0.004})` }}>
      <Cevir a={0} b={4.12}><Dusus /></Cevir><Cevir a={4.1} b={6.27}><Masa /></Cevir><Cevir a={6.25} b={11.12}><Yazin /></Cevir>
      <Cevir a={11.1} b={18.67}><Fark /></Cevir><Cevir a={18.65} b={24.07}><Sezon /></Cevir><Cevir a={24.05} b={28.3}><Emre /></Cevir><Cevir a={27.9} b={99}><Final /></Cevir>
    </AbsoluteFill>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 70% at 50% 46%, transparent 55%, rgba(0,0,0,.45) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${s("gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.17 }} />
    <Altyazi />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 100, width: 110, opacity: 0.95 }} />
    {ses && <Audio src={s("miks.wav")} />}
  </AbsoluteFill>);
};
export const CanUzunComposition = () => <Composition id="CanUzun" component={CanUzun} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
