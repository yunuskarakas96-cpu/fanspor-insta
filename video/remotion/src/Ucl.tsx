// Ronaldo 140 / Messi 129. Tek akış: her geçiş görüntünün içindeki bir nesneyle yapılır (efekt geçişi yok).
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./ucl_kelimeler.json";
import OLCU from "./ucl_olcu.json";
import NOKTA from "./ucl_nokta.json";

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Barlow", url: staticFile("BarlowCondensed-ExtraBoldItalic.ttf") });

const FPS = 60, SURE = 27.7, W = 1080, H = 1920;
const BUZ = "#5CD6FF", BORDO = "#FF3D6E", ALTIN = "#FFC857", ZEMIN = "#05070D";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) =>
  interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
// yaylı oturma (0→1, hafif aşma)
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };

/* ---------- temel katmanlar ---------- */
type Ad = keyof typeof OLCU;
// Görseldeki (ax, ay) noktasını ekrandaki (x, y) noktasına koyar
const Kat: React.FC<{ s: Ad; ax: number; ay: number; x: number; y: number; k: number; r?: number; f?: string; o?: number; style?: React.CSSProperties }> = ({ s, ax, ay, x, y, k, r = 0, f, o = 1, style }) => {
  const [, , w, h] = OLCU[s];
  return <Img src={staticFile(`ucl/${s}.png`)} style={{ position: "absolute", left: 0, top: 0, width: w, height: h, maxWidth: "none", transformOrigin: `${ax}px ${ay}px`,
    transform: `translate(${x - ax}px, ${y - ay}px) rotate(${r}deg) scale(${k})`, filter: f, opacity: o, ...style }} />;
};
const Fon: React.FC<{ s: string; k?: number; x?: number; y?: number; o?: number }> = ({ s, k = 1.06, x = 0, y = 0, o = 1 }) => (
  <Img src={staticFile(`ucl/${s}.jpg`)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: `translate(${x}px, ${y}px) scale(${k})`, opacity: o }} />);
const Duman: React.FC<{ y: number; hiz?: number; o?: number; renk?: string; k?: number }> = ({ y, hiz = 40, o = 0.3, renk = "white", k = 1.4 }) => {
  const t = useT();
  return <div style={{ position: "absolute", left: -500, top: y, width: 2400, height: 1200, backgroundColor: renk, opacity: o, transform: `translateX(${-t * hiz + 300}px) scale(${k})`,
    WebkitMaskImage: `url(${staticFile("ucl/duman.png")})`, WebkitMaskSize: "1600px 1200px", WebkitMaskRepeat: "repeat-x" }} />;
};
const Toz: React.FC<{ n?: number; renk?: string; seed?: number; hiz?: number }> = ({ n = 26, renk = "white", seed = 0, hiz = 1 }) => {
  const t = useT();
  return <>{Array.from({ length: n }, (_, i) => { const a = rnd(i + seed), b = rnd(i * 3 + seed + 9), z = 0.4 + rnd(i * 7 + seed) * 1.6;
    const y = ((b * 2100 - t * 70 * z * hiz) % 2100 + 2100) % 2100 - 90;
    return <div key={i} style={{ position: "absolute", left: a * W + Math.sin(t * 0.8 + i) * 24 * z, top: y, width: 5 * z, height: 5 * z, borderRadius: 9, background: renk, opacity: 0.15 + 0.4 * rnd(i * 11 + seed), filter: z > 1.5 ? "blur(3px)" : undefined }} />; })}</>;
};
const Golge: React.FC<{ g?: string }> = ({ g }) => <AbsoluteFill style={{ background: g ?? "linear-gradient(180deg, rgba(5,7,13,.55) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,0) 58%, rgba(5,7,13,.88) 100%)" }} />;
const Yaz: React.FC<{ x: number; y: number; b: number; renk?: string; aile?: string; style?: React.CSSProperties; children: React.ReactNode }> = ({ x, y, b, renk = "white", aile = "Anton", style, children }) => (
  <div style={{ position: "absolute", left: x, top: y, fontFamily: aile, fontSize: b, lineHeight: 1, color: renk, whiteSpace: "nowrap", transform: "translate(-50%,-50%)", letterSpacing: aile === "Anton" ? -b * 0.012 : 1, ...style }}>{children}</div>);
// Kelime maskeden yükselerek girer
const Yuksel: React.FC<{ t: number; a: number; x: number; y: number; b: number; renk?: string; aile?: string; c?: number; golge?: string; children: React.ReactNode }> = ({ t, a, x, y, b, renk, aile, c, golge, children }) => {
  const p = ip(t, a, a + 0.42, 0, 1), q = c ? ip(t, c, c + 0.22, 0, 1, E.in) : 0;
  return <Yaz x={x} y={y} b={b} renk={renk} aile={aile} style={{ overflow: "hidden", padding: `${b * 0.16}px ${b * 0.1}px`, opacity: t < a || q >= 1 ? 0 : 1 }}>
    <span style={{ display: "inline-block", transform: `translateY(${(1 - p) * 125 - q * 125}%) rotate(${(1 - p) * 5}deg)`, transformOrigin: "0 100%", textShadow: golge }}>{children}</span></Yaz>;
};
const Top: React.FC<{ x: number; y: number; d: number; r?: number; o?: number; f?: string }> = ({ x, y, d, r = 0, o = 1, f }) => (
  <Img src={staticFile("ucl/top.png")} style={{ position: "absolute", left: x - d / 2, top: y - d / 2, width: d, height: d, transform: `rotate(${r}deg)`, opacity: o, filter: f }} />);

/* ---------- 1. açılış: iki yarı çarpışır (0 – 2.2) ---------- */
const Acilis: React.FC = () => {
  const t = useT();
  const gir = ip(t, 0, 0.3, 110, 0), cik = ip(t, 1.88, 2.26, 0, 1, E.in);
  const m = yay(t, 0.74, 22, 0.7), iz = 1 + t * 0.03;
  const kapa = ip(t, 0.72, 0.86, 1, 0, E.lin);
  return (<>
    <div style={{ position: "absolute", inset: 0, clipPath: "polygon(0 0,1080px 0,1080px 868px,0 1068px)", transform: `translate(${cik * 330}px, ${-gir - cik * 1250}px)` }}>
      <Fon s="bg_mavi" k={1.15 * iz} /><Duman y={200} o={0.22} renk="#8FDBFF" />
      <Kat s="r_kupa" ax={437} ay={555} x={352 - t * 10} y={452} k={0.9 * iz} />
      <AbsoluteFill style={{ background: "linear-gradient(172deg, rgba(5,7,13,0) 38%, rgba(5,10,25,.92) 54%)" }} />
      <Yaz x={306} y={842} b={330} style={{ transform: `translate(-50%,-50%) scale(${1 + 0.35 * Math.exp(-t * 16)})`, textShadow: "0 10px 40px rgba(0,60,120,.8)" }}>140</Yaz>
    </div>
    <div style={{ position: "absolute", inset: 0, clipPath: "polygon(0 1080px,1080px 880px,1080px 1920px,0 1920px)", transform: `translate(${-cik * 330}px, ${gir + cik * 1250}px)` }}>
      <Fon s="bg_bordo" k={1.15 * iz} y={260} /><Duman y={1000} o={0.2} renk="#FF8FB0" />
      <Kat s="m_portre" ax={640} ay={420} x={385 + t * 10} y={1330} k={0.86 * iz} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(5,7,13,0) 62%, rgba(20,3,10,.95) 88%)" }} />
      <Yaz x={826} y={1330} b={330} style={{ transform: `translate(-50%,-50%) scale(${2.1 - 1.1 * m})`, opacity: Math.min(1, m * 3), textShadow: "0 10px 40px rgba(120,0,40,.8)" }}>129</Yaz>
      <AbsoluteFill style={{ background: "#05070D", opacity: 0.62 * kapa }} />
    </div>
    <div style={{ position: "absolute", left: -60, top: 969, width: 1200, height: 7, background: `linear-gradient(90deg, ${BUZ}, white 50%, ${BORDO})`, transform: `rotate(-10.5deg) scaleX(${1 - cik})`, boxShadow: "0 0 40px rgba(160,220,255,.9)", opacity: 1 - ip(t, 1.88, 2.0, 0, 1, E.lin) }} />
  </>);
};

/* ---------- 2. tünel: Ronaldo yürür, kameranın önünü kapatır (2 – 5.35) ---------- */
const Tunel: React.FC = () => {
  const t = useT(), u = t - 1.9;
  const kap = ip(t, 4.66, 5.08, 0, 1, Easing.bezier(0.6, 0, 0.8, 0.6)), git = ip(t, 5.06, 5.42, 0, 1, Easing.bezier(0.3, 0.3, 0.6, 1)), ustu = t < 5.08;
  const arka = 1.12 + u * 0.022 + kap * 0.1;
  // fotoğraf koordinatı → ekran: 1080/997
  const o = 1.0833, [bx, by] = OLCU.c_ronaldo;
  const ax = 830 * 2 - bx, ay = 1150 * 2 - by;
  return (<AbsoluteFill>
    {ustu && <AbsoluteFill style={{ background: ZEMIN }}><Img src={staticFile("ucl/c_bg.jpg")} style={{ position: "absolute", width: 1080, height: 1920, transformOrigin: "35% 62%", transform: `translateX(${u * 7}px) scale(${arka})`, filter: `brightness(${ip(t, 3.85, 4.5, 1, 0.45, E.yum)})` }} />
    <Yuksel t={t} a={2.98} x={540} y={318} b={320} golge="0 20px 60px rgba(0,0,0,.6)">KİM</Yuksel>
    <Yuksel t={t} a={3.26} x={540} y={694} b={330} renk={BUZ} golge="0 20px 60px rgba(0,0,0,.6)">ÖNDE?</Yuksel>
    <Duman y={900} o={0.16} hiz={90} />
    <Golge /></AbsoluteFill>}
    <Kat s="c_ronaldo" ax={ax} ay={ay} x={830 * o + 20 - u * 22 - kap * 420 - git * 3400} y={1150 * o + 40 + kap * 130} k={(o / 2) * (1.06 + u * 0.03 + kap * kap * 7)} f={kap > 0.05 ? `blur(${kap * 9}px)` : undefined} />
  </AbsoluteFill>);
};

/* ---------- 3-4. Ballon d'Or: topun içine gir, Ronaldo'nun topundan çık (4.95 – 8.7) ---------- */
const YIL_M = ["2009", "2010", "2011", "2012", "2015", "2019", "2021", "2023"], YIL_R = ["2008", "2013", "2014", "2016", "2017"];
const Taki: React.FC<{ yil: string[]; bas: number; ad: number; cy: number; o: number }> = ({ yil, bas, ad, cy, o }) => {
  const t = useT(), n = yil.length;
  return <>{yil.map((y, i) => { const a = bas + i * ad, p = yay(t, a, 17, 0.55); if (t < a) return null;
    const sol = Math.ceil(n / 2), sg = i >= sol, x = sg ? 940 : 140, yy = cy + (sg ? i - sol : i) * 212;
    return <div key={y} style={{ opacity: o }}><Top x={x} y={yy + (1 - p) * 160} d={140 * p} r={(1 - p) * -200} f="drop-shadow(0 14px 18px rgba(0,0,0,.6)) brightness(1.35)" />
      <Yaz x={x} y={yy + 98} b={48} aile="Barlow" renk={ALTIN} style={{ opacity: ip(t, a + 0.12, a + 0.3, 0, 1) }}>{y}</Yaz></div>; })}</>;
};
const Odul: React.FC = () => {
  const t = useT();
  const KES = 7.3, dal = ip(t, 6.86, KES, 0, 1, Easing.bezier(0.7, 0, 0.95, 0.6)), cik = ip(t, KES, 7.86, 0, 1);
  const g = ip(t, 5.02, 5.7, 0, 1);
  const as = ip(t, 8.32, 8.62, 0, 1, E.in); // sahne yukarı kayar, toplar düşmeye devam eder
  if (t < KES) {
    const k = (0.86 + (t - 5) * 0.025) * Math.pow(8.4, dal);
    return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
      <Fon s="bg_altin" k={1.2 + dal * 0.6} /><Duman y={500} o={0.2} renk={ALTIN} />
      <Yaz x={540} y={470} b={760} renk={ALTIN} style={{ transform: `translate(-50%,-50%) scale(${(1.25 - 0.25 * yay(t, 5.5, 20, 0.7)) * (1 + dal * 1.5)})`, opacity: ip(t, 5.48, 5.58, 0, 1, E.lin) * (1 - dal), textShadow: "0 0 120px rgba(255,170,50,.55)" }}>8</Yaz>
      <Kat s="m_top" ax={556} ay={985} x={540 + (1 - g) * 260 * (1 - dal)} y={1500 - dal * 540} k={k} f={dal > 0.4 ? `blur(${(dal - 0.4) * 9}px)` : undefined} />
      <Taki yil={YIL_M} bas={5.56} ad={0.085} cy={500} o={1 - ip(t, 6.86, 7.02, 0, 1, E.lin)} />
      <Golge g={`linear-gradient(180deg, rgba(5,7,13,.35) 0%, rgba(5,7,13,0) 25%, rgba(5,7,13,0) 68%, rgba(5,7,13,${0.92 * (1 - dal)}) 92%)`} />
    </AbsoluteFill>);
  }
  const k = 0.8 * Math.pow(7.7, 1 - cik) + (t - KES) * 0.02;
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", transform: `translateY(${-as * 1920}px)` }}>
    <Fon s="bg_altin" k={1.7 - cik * 0.5} /><Duman y={500} o={0.2} renk={ALTIN} />
    <Yaz x={540} y={470} b={760} renk="white" style={{ opacity: ip(t, 7.62, 7.74, 0, 1, E.lin), transform: `translate(-50%,-50%) scale(${1.3 - 0.3 * yay(t, 7.66, 20, 0.7)})`, textShadow: "0 0 120px rgba(255,170,50,.45)" }}>5</Yaz>
    <Kat s="r_top" ax={412} ay={951} x={540 - cik * 125} y={960 + cik * 500} k={k} f={cik < 0.5 ? `blur(${(0.5 - cik) * 9}px)` : undefined} />
    <Taki yil={YIL_R} bas={7.72} ad={0.075} cy={560} o={1} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.35) 0%, rgba(5,7,13,0) 25%, rgba(5,7,13,0) 68%, rgba(5,7,13,.92) 92%)" />
  </AbsoluteFill>);
};

/* ---------- 5. toplar düşüp üst üste yığılır: 8'e 5 (8.32 – 10.62) ---------- */
const Yigin: React.FC = () => {
  const t = useT(), gel = ip(t, 8.32, 8.66, 1, 0, E.out);
  const D = 134, ZY = 1490;
  const dus = (a: number, hedef: number) => { const g = 9500, h = hedef + 500, T = Math.sqrt((2 * h) / g), d = t - a; if (d < 0) return -9999;
    if (d < T) return hedef - h + 0.5 * g * d * d; const e = d - T, v = 620; const tb = (2 * v) / g; if (e < tb) return hedef - (v * e - 0.5 * g * e * e); return hedef; };
  const sut = (n: number, x: number, bas: number, ad: number, vur: number) => Array.from({ length: n }, (_, i) => {
    const y = dus(bas + i * ad, ZY - D / 2 - i * (D - 5)), v = i >= vur ? ip(t, 9.42 + (i - vur) * 0.07, 9.6 + (i - vur) * 0.07, 0, 1) : 0;
    const son = ip(t, 9.42, 9.7, 0, 1);
    return <Top key={i} x={x + (rnd(i + n) - 0.5) * 7} y={y} d={D * (1 + 0.06 * v)} r={rnd(i * 5 + n) * 360 + Math.min(0, y - 900) * 0.2} f={vur < 9 ? (v ? `drop-shadow(0 0 ${26 * v}px rgba(255,200,80,.95)) brightness(${1.4 + 0.2 * v})` : `brightness(${1.4 - 0.75 * son})`) : `brightness(${1.4 - 0.5 * son})`} />; });
  const say = (n: number, bas: number, ad: number) => Math.max(0, Math.min(n, Math.floor((t - bas - 0.42) / ad) + 1));
  const sx = 400, rx = 690, ust = ZY - 8 * (D - 5);
  return (<AbsoluteFill style={{ background: ZEMIN, transform: `translateY(${gel * 1920}px)`, overflow: "hidden" }}>
    <Fon s="bg_altin" k={1.25 + (t - 8.3) * 0.02} o={0.55} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 45% at 50% 62%, rgba(255,180,70,.18), rgba(5,7,13,.75) 100%)" }} />
    {[0, 1].map((i) => <div key={i} style={{ position: "absolute", inset: 0, clipPath: i ? "inset(0 0 0 545px)" : "inset(0 545px 0 0)", WebkitMaskImage: "linear-gradient(180deg, #000 45%, transparent 82%)" }}>
      <Kat s={i ? "r_top" : "m_top"} ax={i ? 640 : 480} ay={250} x={i ? 985 : 95} y={i ? 760 : 700} k={(i ? 1.35 : 1.6) + (t - 8.3) * 0.03} f="grayscale(.35) brightness(.58)" /></div>)}
    <div style={{ position: "absolute", left: 90, right: 90, top: ZY, height: 5, background: "linear-gradient(90deg, transparent, rgba(255,215,140,.9), transparent)" }} />
    {sut(8, sx, 8.03, 0.07, 5)}{sut(5, rx, 8.12, 0.09, 99)}
    <Yaz x={sx} y={ust - 135} b={250} renk={ALTIN} style={{ opacity: say(8, 8.03, 0.07) ? 1 : 0, textShadow: "0 0 60px rgba(255,170,50,.6)" }}>{say(8, 8.03, 0.07)}</Yaz>
    <Yaz x={rx} y={ZY - 5 * (D - 5) - 135} b={250} style={{ opacity: say(5, 8.12, 0.09) ? 1 : 0 }}>{say(5, 8.12, 0.09)}</Yaz>
    <Yaz x={sx} y={ZY + 48} b={58} aile="Barlow">MESSI</Yaz><Yaz x={rx} y={ZY + 48} b={58} aile="Barlow">RONALDO</Yaz>
    {/* fark: sadece üstteki 3 topun yanında */}
    <div style={{ position: "absolute", left: sx + 98, top: ust, width: 6, height: 3 * (D - 5) - 8, borderRadius: 6, background: ALTIN, transformOrigin: "50% 100%", transform: `scaleY(${ip(t, 9.5, 9.85, 0, 1)})` }} />
    <Yuksel t={t} a={9.6} x={sx + 255} y={ust + 34} b={150} renk={ALTIN}>+3</Yuksel>
    <Toz renk={ALTIN} n={16} />
  </AbsoluteFill>);
};

/* ---------- 6-7. karanlık, gözler, sonra odak kayması (10.62 – 13.55) ---------- */
const Goz: React.FC = () => {
  const t = useT();
  const ac = ip(t, 10.66, 10.95, 0, 1), ac2 = ip(t, 11.72, 12.3, 0, 1, E.io);
  const ust = 860 - ac * 120 - ac2 * 760, alt = 860 + ac * 120 + ac2 * 1100;
  const k = 2.05 - ac2 * 1.2 + (t - 10.6) * 0.03, uz = ip(t, 12.2, 13.5, 0, 1, E.yum);
  return (<AbsoluteFill style={{ background: "#020306" }}>
    <div style={{ position: "absolute", inset: 0, clipPath: `polygon(0 ${ust + 26}px,1080px ${ust - 26}px,1080px ${alt - 26}px,0 ${alt + 26}px)` }}>
      <Fon s="bg_mavi" k={1.3} o={0.5} />
      <div style={{ position: "absolute", inset: 0, opacity: ip(t, 11.8, 12.1, 0, 1, E.lin), WebkitMaskImage: `linear-gradient(180deg, #000 ${1050 - uz * 150}px, transparent ${1330 - uz * 210}px)` }}>
        <Kat s="m_portre" ax={640} ay={900} x={775 + uz * 45} y={1130 - uz * 90} k={0.66 - uz * 0.3} f={`blur(${uz * 5}px) brightness(${0.85 - uz * 0.45}) grayscale(${0.3 + uz * 0.7})`} /></div>
      <Duman y={780} o={0.25 * ac2} renk="#8FBFE0" hiz={70} />
      <Kat s="r_portre" ax={820} ay={390} x={540 - ac2 * 190} y={860 - ac2 * 190} k={k} />
      <Golge />
    </div>
    <Yuksel t={t} a={10.66} c={11.62} x={540} y={520} b={210}>AMA</Yuksel>
    <Yuksel t={t} a={10.95} c={11.66} x={540} y={1190} b={150} renk={BUZ}>BİR RAKAM VAR</Yuksel>
    <Yuksel t={t} a={12.22} x={250} y={1168} b={150}>HİÇ</Yuksel>
    <Yuksel t={t} a={12.46} x={446} y={1400} b={186} renk={BUZ} golge="0 8px 40px rgba(0,0,0,.7)">YETİŞEMEDİ</Yuksel>
  </AbsoluteFill>);
};

/* ---------- 8-9-10. goller uçuşup 140 olur; kupa sabit kalır, dünya değişir (13.4 – 18.1) ---------- */
const VUR = 15.5, DEG = 16.3;
const Bilye: React.FC<{ x: number; y: number; d: number; renk: string; o?: number; g?: number }> = ({ x, y, d, renk, o = 1, g = 0 }) => (
  <div style={{ position: "absolute", left: x - d / 2, top: y - d / 2, width: d, height: d, borderRadius: "50%", opacity: o, background: `radial-gradient(circle at 34% 28%, #fff 0%, ${renk} 38%, rgba(0,0,0,.55) 115%)`, boxShadow: g ? `0 0 ${g}px ${renk}` : undefined }} />);
const Goller: React.FC = () => {
  const t = useT();
  if (t < VUR) {
    const top = ip(t, 14.55, 15.46, 0, 1, Easing.bezier(0.8, 0, 0.6, 1));
    return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
      <Fon s="bg_mavi" k={1.5 + (t - 13.3) * 0.12} o={0.28 + 0.2 * top} />
      <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 44%, rgba(40,130,220,.35), transparent 60%)" }} />
      {NOKTA.map(([nx, ny], i) => { const s = rnd(i + 1), a = s * 6.283 + i, R = 330 + rnd(i + 50) * 900;
        const z = 1 - ((rnd(i + 90) + (t - 13.3) * 0.42) % 1), pr = 0.22 / (z * 0.95 + 0.05);
        const ux = 540 + Math.cos(a) * R * pr * 1.2, uy = 850 + Math.sin(a) * R * pr * 1.5;
        const g = Math.min(1, Math.max(0, top * 1.35 - s * 0.35)), q = g * g * (3 - 2 * g);
        const dn = Math.min(60, 9 + 13 * pr), son = Math.max(0, 1 - z * 1.0);
        return <Bilye key={i} x={ux + (540 + nx * 1.02 - ux) * q} y={uy + (720 + ny * 1.02 - uy) * q} d={dn + (31 - dn) * q} renk={BUZ} o={q > 0 ? Math.max(q, Math.min(1, son * 1.6)) : Math.min(1, son * 1.6)} g={q > 0.8 ? 22 : 0} />; })}
      <Yuksel t={t} a={13.4} c={14.62} x={540} y={760} b={134}>ŞAMPİYONLAR LİGİ</Yuksel>
      <Yuksel t={t} a={14.12} c={14.72} x={540} y={960} b={210} renk={BUZ}>GOLLERİ</Yuksel>
    </AbsoluteFill>);
  }
  const m = t >= DEG;
  // kupa iki karede de aynı noktada: kesme, kupanın üstünde yapılır
  const px = 372 + ip(t, DEG - 0.25, DEG + 0.55, 0, 1, E.io) * 210, py = 1000 - (t - VUR) * 12, ks = 1 + (t - VUR) * 0.028 + 0.16 * Math.exp(-(t - VUR) * 9);
  const cik = ip(t, 17.74, 18.02, 0, 1, E.in);
  const n = m ? 129 : 140, vt = m ? 16.76 : VUR, v = m ? yay(t, vt, 20, 0.7) : 1;
  const parla = Math.exp(-(t - VUR) * 7);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Fon s={m ? "bg_bordo" : "bg_mavi"} k={1.2 + (t - VUR) * 0.03} o={0.95} />
    <Duman y={600} o={0.3} renk={m ? "#FF7FA5" : "#8FDBFF"} hiz={120} />
    <Yaz x={540} y={m ? 440 : 480} b={m ? 560 : 620} renk={m ? "white" : "white"} style={{ transform: `translate(-50%,-50%) scale(${m ? 1.5 - 0.5 * v : 1 + 0.22 * Math.exp(-(t - VUR) * 12)})`, opacity: m ? ip(t, vt - 0.02, vt + 0.05, 0, 1, E.lin) : 1, textShadow: `0 0 ${70 + parla * 160}px ${m ? BORDO : BUZ}` }}>{n}</Yaz>
    {m ? <Kat s="m_kupa" ax={464} ay={598} x={px} y={py + 90} k={0.93 * ks} /> : <Kat s="r_kupa" ax={437} ay={555} x={px} y={py + 90} k={0.832 * ks} />}
    <Duman y={1200} o={0.3} renk={m ? "#FF7FA5" : "#8FDBFF"} hiz={200} k={1.2} />
    <Toz renk={m ? "#FFC0D0" : "#CFF2FF"} n={30} hiz={3} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.4) 0%, rgba(5,7,13,0) 22%, rgba(5,7,13,0) 64%, rgba(5,7,13,.92) 90%)" />
    <AbsoluteFill style={{ background: ZEMIN, opacity: cik }} />
  </AbsoluteFill>);
};

/* ---------- 11. her bilye bir gol: 140 yuva, 129 dolu, 11 boş (17.78 – 19.9) ---------- */
const Fark: React.FC = () => {
  const t = useT(), C = 78, X0 = 540 - 4.5 * C, Y0 = 1440;
  const on = ip(t, 18.66, 18.8, 0, 1, E.lin), b11 = yay(t, 18.7, 18, 0.62);
  const kay = ip(t, 18.55, 19.0, 0, 1, E.io);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", opacity: ip(t, 17.8, 17.95, 0, 1, E.lin) }}>
    <Fon s="bg_mavi" k={1.3} o={0.2 + 0.25 * on} />
    <div style={{ position: "absolute", inset: 0, transformOrigin: "540px 400px", transform: `translateY(${kay * 330}px) scale(${1.02 + (t - 17.8) * 0.015})` }}>
      {Array.from({ length: 140 }, (_, i) => { const c = i % 10, r = Math.floor(i / 10), x = X0 + c * C, y = Y0 - r * C, fz = i >= 129;
        const a = 17.72 + Math.pow(i / 140, 0.75) * 0.72 + rnd(i) * 0.05, p = ip(t, a, a + 0.26, 0, 1);
        const f = fz ? yay(t, 18.66 + (i - 129) * 0.018, 18, 0.5) : 0;
        return <React.Fragment key={i}>
          <div style={{ position: "absolute", left: x - 27, top: y - 27, width: 54, height: 54, borderRadius: 99, border: `2.5px solid ${fz ? "rgba(92,214,255,.75)" : "rgba(255,255,255,.1)"}`, opacity: ip(t, 17.8, 18.05, 0, 1) }} />
          {fz ? (f > 0 && <Bilye x={x} y={y} d={58 * f} renk={BUZ} g={40} />) :
            p > 0 && <Bilye x={x + (1 - p) * (rnd(i + 5) - 0.5) * 900} y={y - (1 - p) * 1500} d={54} renk={BORDO} o={1 - 0.62 * on} />}
        </React.Fragment>; })}
    </div>
    <div style={{ position: "absolute", inset: 0, opacity: 1 - kay }}><Yaz x={540} y={262} b={64} aile="Barlow" renk="#FF9DB6">HER BİLYE 1 GOL</Yaz></div>
    <Yaz x={540} y={370} b={440} renk={BUZ} style={{ transform: `translate(-50%,-50%) scale(${1.7 - 0.7 * b11})`, opacity: Math.min(1, b11 * 3), textShadow: "0 0 90px rgba(60,170,255,.9)" }}>11</Yaz>
    <Yuksel t={t} a={18.92} x={540} y={645} b={104} aile="Barlow">GOL FARK</Yuksel>
  </AbsoluteFill>);
};

/* ---------- 12. kupalar: yıllar tek tek asılır, 5'e 4 (19.62 – 22.2) ---------- */
const Kupalar: React.FC = () => {
  const t = useT(), ac = ip(t, 19.6, 19.98, 0, 1, E.io);
  const R = ["2008", "2014", "2016", "2017", "2018"], M = ["2006", "2009", "2011", "2015"];
  const satir = (y: string, i: number, sag: boolean, a: number) => { const p = yay(t, a, 16, 0.6), renk = sag ? BORDO : BUZ;
    return <div key={y} style={{ position: "absolute", left: sag ? 560 : 60, top: 700 + i * 148, width: 460, height: 124, overflow: "hidden", opacity: t < a ? 0 : 1, transform: `perspective(900px) rotateX(${(1 - p) * -95}deg)`, transformOrigin: "50% 0" ,
      background: `linear-gradient(${sag ? 270 : 90}deg, ${sag ? "rgba(255,61,110,.34)" : "rgba(92,214,255,.32)"}, rgba(10,14,24,.55))`, borderLeft: sag ? undefined : `8px solid ${renk}`, borderRight: sag ? `8px solid ${renk}` : undefined }}>
      <Yaz x={226} y={62} b={96} style={{ letterSpacing: 4 }}>{y}</Yaz></div>; };
  const s5 = yay(t, 21.08, 20, 0.6), s4 = yay(t, 21.4, 20, 0.6);
  return (<div style={{ position: "absolute", inset: 0, clipPath: `polygon(0 ${1068 - ac * 1300}px,1080px ${868 - ac * 1300}px,1080px ${880 + ac * 1300}px,0 ${1080 + ac * 1300}px)` }}>
    <AbsoluteFill style={{ background: ZEMIN }} />
    <div style={{ position: "absolute", inset: 0, clipPath: "polygon(0 0,560px 0,520px 1920px,0 1920px)" }}><Fon s="bg_mavi" k={1.25} o={0.7} /><Kat s="r_kupa" ax={855} ay={600} x={270} y={420} k={0.72 + (t - 19.6) * 0.012} /></div>
    <div style={{ position: "absolute", inset: 0, clipPath: "polygon(560px 0,1080px 0,1080px 1920px,520px 1920px)" }}><Fon s="bg_bordo" k={1.25} o={0.7} /><Kat s="m_top" ax={480} ay={250} x={815} y={400} k={0.95 + (t - 19.6) * 0.012} /></div>
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(5,7,13,.1) 22%, rgba(5,7,13,.86) 38%, rgba(5,7,13,.94) 100%)" }} />
    {R.map((y, i) => satir(y, i, false, 19.84 + i * 0.13))}{M.map((y, i) => satir(y, i, true, 19.92 + i * 0.13))}
    <div style={{ position: "absolute", left: 560, top: 700 + 4 * 148, width: 460, height: 124, border: "3px dashed rgba(255,255,255,.28)", boxSizing: "border-box", opacity: ip(t, 20.6, 20.9, 0, 1) }} />
    <AbsoluteFill style={{ background: ZEMIN, opacity: 0.72 * ip(t, 21.04, 21.2, 0, 1, E.lin) }} />
    <Yaz x={290} y={1020} b={820} renk={BUZ} style={{ transform: `translate(-50%,-50%) scale(${1.6 - 0.6 * s5})`, opacity: Math.min(1, s5 * 3), textShadow: "0 0 90px rgba(60,170,255,.7)" }}>5</Yaz>
    <Yaz x={790} y={1020} b={820} style={{ transform: `translate(-50%,-50%) scale(${1.6 - 0.6 * s4})`, opacity: Math.min(1, s4 * 3), textShadow: "0 0 90px rgba(255,61,110,.7)" }}>4</Yaz>
  </div>);
};

/* ---------- 13. ikisi yan yana, duman (22.05 – 24) ---------- */
const Ikili: React.FC = () => {
  const t = useT(), u = t - 22, bx = OLCU.ikili[0], by = OLCU.ikili[1];
  const g = ip(t, 21.86, 22.36, 0, 1, E.yum), k = 1.34 - u * 0.05;
  return (<><AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", WebkitMaskImage: g < 1 ? `linear-gradient(0deg, #000 ${g * 150 - 50}%, transparent ${g * 150}%)` : undefined }}>
    <Img src={staticFile("ucl/ikili_bg.jpg")} style={{ position: "absolute", width: 1080, height: 1920, transform: `scale(${1.12 - u * 0.012})` }} />
    <Duman y={300} o={0.35} renk="#FFB3C0" hiz={60} />
    <Yuksel t={t} a={22.46} x={540} y={400} b={250} golge="0 14px 50px rgba(90,0,20,.6)">HANGİSİ</Yuksel>
    <Yuksel t={t} a={22.84} x={540} y={640} b={176} renk="#FFE3A6" golge="0 14px 50px rgba(90,0,20,.6)">DAHA DEĞERLİ?</Yuksel>
    <Kat s="ikili" ax={715 - bx} ay={1500 - by} x={540} y={1260} k={0.75 * k} />
    <Duman y={1150} o={0.5} renk="#FF9AAA" hiz={170} k={1.3} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.3) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,0) 66%, rgba(5,7,13,.85) 95%)" />
  </AbsoluteFill>
    {g < 1 && [0, 1, 2].map((i) => <Duman key={i} y={2000 - g * 2900 + i * 160 - 500} o={0.95} renk={["#FF8FA3", "#E8617C", "#FFC2CC"][i]} hiz={[300, -200, 120][i]} k={1.5} />)}</>);
};

/* ---------- 14. final: top mu, kupa mı? + yorum kutusu (23.8 – son) ---------- */
const Final: React.FC = () => {
  const t = useT(), a = ip(t, 23.76, 24.02, 1, 0), b = ip(t, 24.52, 24.8, 1, 0), son = ip(t, 25.76, 26.1, 0, 1, E.io);
  const metin = "Bence ", tus = Math.floor(Math.max(0, (t - 26.2) / 0.075)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<>
    <div style={{ position: "absolute", inset: 0, clipPath: "polygon(0 0,1080px 0,1080px 868px,0 1068px)", transform: `translate(${-a * 400}px, ${-a * 1150}px)` }}>
      <Fon s="bg_altin" k={1.25} /><Duman y={100} o={0.25} renk={ALTIN} />
      <Top x={540} y={430 - son * 30} d={760 + (t - 23.8) * 22} r={(t - 23.8) * 7 - 12} f="drop-shadow(0 30px 60px rgba(0,0,0,.6))" />
      <AbsoluteFill style={{ background: "linear-gradient(170deg, rgba(5,7,13,0) 32%, rgba(20,10,0,.85) 53%)" }} />
      <Yaz x={430} y={858} b={168} renk={ALTIN} style={{ textShadow: "0 8px 40px rgba(0,0,0,.8)" }}>BALLON D'OR</Yaz>
    </div>
    <div style={{ position: "absolute", inset: 0, clipPath: "polygon(0 1080px,1080px 880px,1080px 1920px,0 1920px)", transform: `translate(${b * 400}px, ${b * 1150}px)` }}>
      <Fon s="bg_mavi" k={1.25} /><Duman y={1000} o={0.25} renk="#8FDBFF" />
      <Kat s="r_kupa" ax={437} ay={400} x={560} y={1330 - son * 20} k={1.12 + (t - 24.5) * 0.02} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(5,7,13,0) 58%, rgba(3,10,25,.96) 82%)" }} />
      <Yaz x={540} y={1505 - son * 92} b={128} renk="white" style={{ textShadow: "0 8px 40px rgba(0,0,0,.8)" }}>ŞAMPİYONLAR LİGİ</Yaz>
    </div>
    <div style={{ position: "absolute", left: -60, top: 969, width: 1200, height: 7, background: `linear-gradient(90deg, ${ALTIN}, white 50%, ${BUZ})`, transform: `rotate(-10.5deg) scaleX(${1 - b})`, boxShadow: "0 0 40px rgba(255,230,180,.9)" }} />
    {son > 0 && <div style={{ position: "absolute", left: 120, top: 1528, width: 840, height: 128, borderRadius: 64, background: "rgba(248,250,255,.97)", boxShadow: "0 24px 70px rgba(0,0,0,.6)", transform: `translateY(${(1 - son) * 480}px)`, display: "flex", alignItems: "center", padding: "0 20px 0 24px", boxSizing: "border-box" }}>
      <Img src={staticFile("logo.png")} style={{ width: 84, height: 84, objectFit: "contain", background: ZEMIN, borderRadius: 99, padding: 8, boxSizing: "border-box" }} />
      <span style={{ fontFamily: "Barlow", fontSize: 54, marginLeft: 24, color: tus ? "#10131c" : "#7b8396", flex: 1, whiteSpace: "pre" }}>{tus ? metin.slice(0, tus) + (tus > 6 ? "..." : "") : "Yorum yaz"}<span style={{ opacity: imlec ? 1 : 0, color: "#2896FF" }}>|</span></span>
      <div style={{ width: 88, height: 88, borderRadius: 99, background: "#2896FF", display: "flex", alignItems: "center", justifyContent: "center" }}>
        <svg width={44} height={44} viewBox="0 0 24 24"><path d="M12 20V5M5 11.5 12 4.5l7 7" stroke="white" strokeWidth={3.2} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg></div>
    </div>}
  </>);
};

/* ---------- altyazı ---------- */
type K = { w: string; s: number; e: number };
const SAYFA: K[][] = (() => { const o: K[][] = []; let c: K[] = []; (KEL as K[]).forEach((k) => { c.push(k); if (c.length >= 3 || /[.?!:,]$/.test(k.w)) { o.push(c); c = []; } }); if (c.length) o.push(c); return o; })();
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < (SAYFA[j + 1]?.[0].s ?? 25.8) - 0.04);
  if (i < 0 || t > 25.8) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.14, 0, 1);
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1600, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Anton", fontSize: 70, lineHeight: 1.3, color: t >= k.s - 0.03 ? (t < k.e + 0.1 ? BUZ : "white") : "rgba(255,255,255,.7)", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95)" }}>{k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr").replace("MESSİ", "MESSI").replace("BALLON D'OR", "BALLON D'OR")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
const VURUS: [number, number][] = [[0.76, 9], [VUR, 20], [18.7, 12]]; // tüm videoda yalnız 3 kamera vuruşu
const Goster: React.FC<{ a: number; b: number; children: React.ReactNode }> = ({ a, b, children }) => { const t = useT(); return t >= a - 1e-6 && t < b ? <AbsoluteFill>{children}</AbsoluteFill> : null; };
export const Ucl: React.FC<{ ses?: boolean; kapak?: boolean }> = ({ ses = true, kapak = false }) => {
  const f = useCurrentFrame(), t = f / FPS;
  let x = 0, y = 0, z = 1; for (const [v, g] of VURUS) if (t >= v) { const d = t - v; const e = Math.exp(-d * 11); x += Math.sin(d * 95) * g * e * 0.6; y += Math.cos(d * 80) * g * e; z += (g / 900) * e; }
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <AbsoluteFill style={{ transform: `translate(${x}px,${y}px) scale(${z + 0.004})` }}>
      <Goster a={4.95} b={8.64}><Odul /></Goster>
      <Goster a={1.86} b={5.44}><Tunel /></Goster>
      <Goster a={0} b={2.28}><Acilis /></Goster>
      <Goster a={8.32} b={10.62}><Yigin /></Goster>
      <Goster a={10.62} b={13.36}><Goz /></Goster>
      <Goster a={13.36} b={18.03}><Goller /></Goster>
      <Goster a={17.8} b={19.99}><Fark /></Goster>
      <Goster a={19.6} b={22.38}><Kupalar /></Goster>
      <Goster a={21.86} b={24.82}><Ikili /></Goster>
      <Goster a={23.76} b={99}><Final /></Goster>
    </AbsoluteFill>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 70% at 50% 46%, transparent 55%, rgba(0,0,0,.5) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${staticFile("ucl/gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.2 }} />
    {!kapak && <Altyazi />}
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 60, width: 110, opacity: 0.95 }} />
    {ses && <Audio src={staticFile("ucl/miks.wav")} />}
  </AbsoluteFill>);
};

export const UclComposition = () => <Composition id="Ucl" component={Ucl} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false, kapak: false }} />;
