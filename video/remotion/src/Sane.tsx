// Leroy Sane: 18 milyon euro, 7 gol. Shorts standardı (Ucl.tsx yöntemi): her geçiş görüntüdeki bir nesneyle, rakamlar nesneyle.
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./sane_kelimeler.json";
import OLCU from "./sane_olcu.json";

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Barlow", url: staticFile("BarlowCondensed-ExtraBoldItalic.ttf") });

const FPS = 60, SURE = 27.6, W = 1080, H = 1920;
const ALTIN = "#FFC23A", BUZ = "#7FD8FF", ZEMIN = "#05070D", KREM = "#F4E7C3";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) =>
  interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
// yerçekimiyle düşüş + küçük sekme
const dus = (t: number, a: number, hedef: number, yuk = 700) => { const g = 16000, h = yuk, T = Math.sqrt((2 * h) / g), d = t - a; if (d < 0) return null;
  if (d < T) return hedef - h + 0.5 * g * d * d; const e = d - T, v = 520, tb = (2 * v) / g; if (e < tb) return hedef - (v * e - 0.5 * g * e * e); return hedef; };

/* ---------- temel katmanlar ---------- */
type Ad = "portre" | "sevinc" | "uzgun" | "okan";
const Kat: React.FC<{ s: Ad; ax: number; ay: number; x: number; y: number; k: number; r?: number; f?: string; o?: number }> = ({ s, ax, ay, x, y, k, r = 0, f, o = 1 }) => {
  const [, , w, h] = OLCU[s] as number[];
  return <Img src={staticFile(`sane/${s}.png`)} style={{ position: "absolute", left: 0, top: 0, width: w, height: h, maxWidth: "none", transformOrigin: `${ax}px ${ay}px`,
    transform: `translate(${x - ax}px, ${y - ay}px) rotate(${r}deg) scale(${k})`, filter: f, opacity: o }} />;
};
const Fon: React.FC<{ s: string; k?: number; x?: number; y?: number; o?: number; f?: string }> = ({ s, k = 1.06, x = 0, y = 0, o = 1, f }) => (
  <Img src={staticFile(`sane/${s}.jpg`)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: `translate(${x}px, ${y}px) scale(${k})`, opacity: o, filter: f }} />);
const Duman: React.FC<{ y: number; hiz?: number; o?: number; renk?: string; k?: number }> = ({ y, hiz = 40, o = 0.3, renk = "white", k = 1.4 }) => {
  const t = useT();
  return <div style={{ position: "absolute", left: -500, top: y, width: 2400, height: 1200, backgroundColor: renk, opacity: o, transform: `translateX(${-t * hiz + 300}px) scale(${k})`,
    WebkitMaskImage: `url(${staticFile("sane/duman.png")})`, WebkitMaskSize: "1600px 1200px", WebkitMaskRepeat: "repeat-x" }} />;
};
const Toz: React.FC<{ n?: number; renk?: string; seed?: number; hiz?: number }> = ({ n = 26, renk = "white", seed = 0, hiz = 1 }) => {
  const t = useT();
  return <>{Array.from({ length: n }, (_, i) => { const a = rnd(i + seed), b = rnd(i * 3 + seed + 9), z = 0.4 + rnd(i * 7 + seed) * 1.6;
    const y = ((b * 2100 - t * 70 * z * hiz) % 2100 + 2100) % 2100 - 90;
    return <div key={i} style={{ position: "absolute", left: a * W + Math.sin(t * 0.8 + i) * 24 * z, top: y, width: 5 * z, height: 5 * z, borderRadius: 9, background: renk, opacity: 0.15 + 0.4 * rnd(i * 11 + seed), filter: z > 1.5 ? "blur(3px)" : undefined }} />; })}</>;
};
const Yagmur: React.FC<{ n?: number }> = ({ n = 70 }) => {
  const t = useT();
  return <>{Array.from({ length: n }, (_, i) => { const z = 0.5 + rnd(i * 5) * 1.5, y = ((rnd(i * 3) * 2300 + t * 1900 * z) % 2300) - 200;
    return <div key={i} style={{ position: "absolute", left: rnd(i) * 1180 - 50 - y * 0.12, top: y, width: 2 * z, height: 60 * z, background: "linear-gradient(180deg, transparent, rgba(200,220,255,.55))", transform: "rotate(7deg)", opacity: 0.25 + 0.3 * rnd(i * 9) }} />; })}</>;
};
const Golge: React.FC<{ g?: string }> = ({ g }) => <AbsoluteFill style={{ background: g ?? "linear-gradient(180deg, rgba(5,7,13,.6) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,0) 58%, rgba(5,7,13,.9) 100%)" }} />;
const Yaz: React.FC<{ x: number; y: number; b: number; renk?: string; aile?: string; style?: React.CSSProperties; children: React.ReactNode }> = ({ x, y, b, renk = "white", aile = "Anton", style, children }) => (
  <div style={{ position: "absolute", left: x, top: y, fontFamily: aile, fontSize: b, lineHeight: 1, color: renk, whiteSpace: "nowrap", transform: "translate(-50%,-50%)", letterSpacing: aile === "Anton" ? -b * 0.012 : 1, ...style }}>{children}</div>);
const Yuksel: React.FC<{ t: number; a: number; x: number; y: number; b: number; renk?: string; aile?: string; c?: number; golge?: string; children: React.ReactNode }> = ({ t, a, x, y, b, renk, aile, c, golge = "0 10px 40px rgba(0,0,0,.75)", children }) => {
  const p = ip(t, a, a + 0.42, 0, 1), q = c ? ip(t, c, c + 0.22, 0, 1, E.in) : 0;
  return <Yaz x={x} y={y} b={b} renk={renk} aile={aile} style={{ overflow: "hidden", padding: `${b * 0.16}px ${b * 0.1}px`, opacity: t < a || q >= 1 ? 0 : 1 }}>
    <span style={{ display: "inline-block", transform: `translateY(${(1 - p) * 125 - q * 125}%) rotate(${(1 - p) * 5}deg)`, transformOrigin: "0 100%", textShadow: golge }}>{children}</span></Yaz>;
};
// gol = parlayan sarı-kırmızı bilye
const Bilye: React.FC<{ x: number; y: number; d: number; renk?: string; o?: number; g?: number }> = ({ x, y, d, renk = ALTIN, o = 1, g = 0 }) => (
  <div style={{ position: "absolute", left: x - d / 2, top: y - d / 2, width: d, height: d, borderRadius: "50%", opacity: o, background: `radial-gradient(circle at 34% 28%, #fff 0%, ${renk} 36%, #B3001B 82%, rgba(0,0,0,.6) 115%)`, boxShadow: g ? `0 0 ${g}px ${renk}` : undefined }} />);
const Yuva: React.FC<{ x: number; y: number; d: number; o?: number }> = ({ x, y, d, o = 1 }) => (
  <div style={{ position: "absolute", left: x - d / 2, top: y - d / 2, width: d, height: d, borderRadius: 99, border: "3px dashed rgba(255,255,255,.4)", boxSizing: "border-box", opacity: o }} />);
// 1 deste = 1 milyon euro
const Deste: React.FC<{ x: number; y: number; w?: number; h?: number; r?: number; o?: number; f?: string; sx?: number }> = ({ x, y, w = 220, h = 62, r = 0, o = 1, f, sx = 1 }) => (
  <div style={{ position: "absolute", left: x - w / 2, top: y - h / 2, width: w, height: h, borderRadius: h * 0.08, opacity: o, filter: f, transformOrigin: "0 50%",
    transform: `rotate(${r}deg) scaleX(${sx})`, background: `repeating-linear-gradient(180deg, ${KREM} 0px, #E9D49A ${h * 0.06}px, ${KREM} ${h * 0.12}px)`,
    boxShadow: "0 10px 22px rgba(0,0,0,.55), inset 0 0 0 2px rgba(120,90,30,.35)" }}>
    <div style={{ position: "absolute", left: "38%", width: "24%", top: 0, bottom: 0, background: "linear-gradient(90deg,#8B6A24,#C9A356,#8B6A24)" }} />
    <div style={{ position: "absolute", left: "8%", top: "50%", transform: "translateY(-50%)", fontFamily: "Anton", fontSize: h * 0.62, color: "rgba(110,80,20,.55)" }}>€</div>
  </div>);
const Cevir: React.FC<{ a: number; b: number; children: React.ReactNode }> = ({ a, b, children }) => { const t = useT(); return t >= a - 1e-6 && t < b ? <AbsoluteFill>{children}</AbsoluteFill> : null; };
const binlik = (n: number) => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".");

/* ---------- 1. açılış: 18 deste yağar, 7 gol bilyesi dizilir (0 – 2.36) ---------- */
const BX = (i: number) => 540 + (i - 3) * 104, BY = 990;
const DUV = (i: number) => ({ x: 540 + ((i % 3) - 1) * 236, y: 1470 - Math.floor(i / 3) * 70 });
const Acilis: React.FC = () => {
  const t = useT();
  const dal = ip(t, 1.98, 2.36, 0, 1, Easing.bezier(0.7, 0, 0.95, 0.6)), k = Math.pow(26, dal);
  const sayac = Math.min(18, Math.max(0, Math.floor((t - 0.05) / 0.05)));
  return (<AbsoluteFill style={{ transformOrigin: `${BX(6)}px ${BY}px`, transform: `scale(${k})`, filter: dal > 0.3 ? `blur(${(dal - 0.3) * 6}px)` : undefined }}>
    <Fon s="bg_altin" k={1.15 + t * 0.03} /><Duman y={300} o={0.22} renk={ALTIN} />
    <Kat s="portre" ax={415} ay={0} x={540} y={600 - t * 12} k={1.15 + t * 0.02} f={`brightness(${0.9 - 0.2 * ip(t, 1.3, 1.6, 0, 1)})`} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.75) 0%, rgba(5,7,13,0) 26%, rgba(5,7,13,0) 55%, rgba(5,7,13,.85) 100%)" />
    {Array.from({ length: 18 }, (_, i) => { const p = DUV(i), y = dus(t, 0.05 + i * 0.05, p.y, 1500); return y === null ? null : <Deste key={i} x={p.x + (rnd(i) - 0.5) * 10} y={y} r={(rnd(i + 3) - 0.5) * 5} />; })}
    <Yaz x={540} y={230} b={150} renk={ALTIN} style={{ textShadow: "0 0 60px rgba(255,170,40,.6)", transform: `translate(-50%,-50%) scale(${1 + 0.06 * Math.exp(-((t * 20) % 1) * 4) * (sayac < 18 ? 1 : 0)})` }}>{binlik(sayac * 1e6)} €</Yaz>
    {Array.from({ length: 7 }, (_, i) => { const p = yay(t, 1.36 + i * 0.07, 18, 0.55); return p > 0 && <Bilye key={i} x={BX(i)} y={BY} d={86 * p} g={30} />; })}
    <Yuksel t={t} a={1.36} x={540} y={410} b={170}>7 GOL</Yuksel>
  </AbsoluteFill>);
};

/* ---------- 2. bilyenin içinden çıkılır: sevinç (2.3 – 5.6) ---------- */
const Biri: React.FC = () => {
  const t = useT(), ac = ip(t, 2.3, 2.75, 0, 1), kap = ip(t, 5.1, 5.5, 0, 1, Easing.bezier(0.6, 0, 0.8, 0.6)), ustu = t < 5.36;
  const r = ac * 1500;
  return (<AbsoluteFill style={{ WebkitMaskImage: ac < 1 ? `radial-gradient(circle at ${BX(6)}px ${BY}px, #000 ${r}px, transparent ${r + 2}px)` : undefined }}>
    {ustu && <><Fon s="bg_kirmizi" k={1.35 - (t - 2.3) * 0.04} /><Duman y={500} o={0.2} renk="#FF9A7A" hiz={80} />
      <Yuksel t={t} a={2.42} x={540} y={300} b={140}>HER BİRİ İÇİN</Yuksel>
      <Yuksel t={t} a={3.9} x={540} y={520} b={250} renk={ALTIN}>NE ÖDEDİ?</Yuksel></>}
    <Kat s="sevinc" ax={569} ay={500} x={560 - kap * 300} y={1300 - (t - 2.3) * 10 + kap * 260} k={(0.95 + (t - 2.3) * 0.02) * (1 + kap * kap * 8)} f={kap > 0.05 ? `blur(${kap * 10}px)` : undefined} />
    {ustu && <Golge />}
    {ac < 1 && <div style={{ position: "absolute", left: BX(6) - r, top: BY - r, width: 2 * r, height: 2 * r, borderRadius: "50%", boxShadow: `0 0 60px 20px ${ALTIN}`, opacity: 1 - ac }} />}
  </AbsoluteFill>);
};

/* ---------- 3. imza, sonra sözleşme kâğıdına dalış (5.36 – 9.0) ---------- */
const Imza: React.FC = () => {
  const t = useT(), u = t - 5.36, dal = ip(t, 8.3, 8.95, 0, 1, Easing.bezier(0.6, 0, 0.9, 0.7));
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <div style={{ position: "absolute", inset: 0, transformOrigin: "930px 1850px", transform: `scale(${(1.0 + u * 0.022) * Math.pow(14, dal)})` }}>
      <Img src={staticFile("sane/imza.jpg")} style={{ position: "absolute", left: -60, top: -107, width: 1200, height: 2134, maxWidth: "none" }} />
    </div>
    <Golge g={`linear-gradient(180deg, rgba(5,7,13,${0.8 * (1 - dal)}) 0%, rgba(5,7,13,0) 34%, rgba(5,7,13,0) 70%, rgba(5,7,13,${0.5 * (1 - dal)}) 100%)`} />
    <div style={{ opacity: 1 - ip(t, 8.3, 8.5, 0, 1, E.lin) }}>
      <Yuksel t={t} a={5.84} x={540} y={250} b={200}>LEROY SANE</Yuksel>
      <Yuksel t={t} a={6.96} x={540} y={420} b={84} aile="Barlow" renk={ALTIN}>BAYERN ➜ GALATASARAY</Yuksel>
      <Yuksel t={t} a={7.52} x={540} y={520} b={64} aile="Barlow">BÜYÜK UMUTLARLA</Yuksel>
    </div>
    <AbsoluteFill style={{ background: KREM, opacity: ip(t, 8.7, 8.95, 0, 1, E.lin) }} />
  </AbsoluteFill>);
};

/* ---------- 4-5. sözleşme kartı + desteler: 9 + 3 = 12, sonra 18 (8.95 – 15.45) ---------- */
const DUS = (i: number) => (i < 9 ? 9.64 + i * 0.06 : i < 12 ? 11.28 + (i - 9) * 0.08 : 12.66 + (i - 12) * 0.2);
const Damga: React.FC<{ t: number; a: number; x: number; y: number; children: React.ReactNode }> = ({ t, a, x, y, children }) => {
  const p = yay(t, a, 20, 0.6); if (t < a) return null;
  return <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) rotate(-6deg) scale(${2.2 - 1.2 * p})`, opacity: Math.min(1, p * 3), border: "7px solid #C8102E", borderRadius: 14, padding: "6px 22px", fontFamily: "Anton", fontSize: 92, color: "#C8102E", whiteSpace: "nowrap", mixBlendMode: "multiply" }}>{children}</div>;
};
const ParaIc: React.FC = () => {
  const t = useT();
  const kart = ip(t, 8.95, 9.4, 0, 1), cik = ip(t, 12.36, 12.7, 0, 1, E.in);
  const ks = 3.2 - 2.2 * kart, kr = -2 * kart;
  const say = Array.from({ length: 18 }, (_, i) => i).filter((i) => { const p = DUV(i), y = dus(t, DUS(i), p.y); return y !== null && t > DUS(i) + 0.3; }).length;
  const son = yay(t, 14.16, 18, 0.6);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Fon s="bg_altin" k={1.3 + (t - 9) * 0.015} o={0.45} /><Duman y={900} o={0.18} renk={ALTIN} hiz={60} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 45% at 50% 70%, rgba(255,180,60,.18), rgba(5,7,13,.7) 100%)" }} />
    <div style={{ position: "absolute", left: 90, right: 90, top: 1503, height: 5, background: "linear-gradient(90deg, transparent, rgba(255,215,140,.9), transparent)" }} />
    {Array.from({ length: 18 }, (_, i) => { const p = DUV(i), y = dus(t, DUS(i), p.y, 900); return y === null ? null : <Deste key={i} x={p.x + (rnd(i) - 0.5) * 10} y={y} r={(rnd(i + 3) - 0.5) * 5} f={i >= 9 && i < 12 ? "brightness(1.12) saturate(1.3)" : undefined} />; })}
    {/* kart */}
    <div style={{ position: "absolute", left: 540 - 410, top: 560 - 380, width: 820, height: 760, background: KREM, borderRadius: 18, boxShadow: "0 40px 90px rgba(0,0,0,.6)", transformOrigin: "50% 50%",
      transform: `translateY(${-cik * 1400}px) rotate(${kr - cik * 8}deg) scale(${ks})`, overflow: "hidden" }}>
      <div style={{ position: "absolute", inset: 0, background: "repeating-linear-gradient(0deg, rgba(120,90,30,.05) 0 2px, transparent 2px 46px)" }} />
      <div style={{ position: "absolute", left: 50, top: 46, fontFamily: "Barlow", fontSize: 58, color: "#6E5016", letterSpacing: 3 }}>SÖZLEŞME</div>
      <div style={{ position: "absolute", left: 50, top: 116, fontFamily: "Barlow", fontSize: 34, color: "#9C7A3A" }}>LEROY SANE · GALATASARAY</div>
      <div style={{ position: "absolute", left: 50, right: 50, top: 172, height: 3, background: "#C9A356" }} />
      <div style={{ position: "absolute", left: 50, top: 210, fontFamily: "Barlow", fontSize: 50, color: "#3A2A0A" }}>YILLIK MAAŞ</div>
      <div style={{ position: "absolute", left: 50, top: 390, fontFamily: "Barlow", fontSize: 50, color: "#3A2A0A" }}>SADAKAT PRİMİ</div>
      <div style={{ position: "absolute", left: 50, right: 50, top: 560, height: 3, background: "#C9A356" }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 590, textAlign: "center", fontFamily: "Anton", fontSize: 96, color: "#1A1205", opacity: ip(t, 12.0, 12.15, 0, 1, E.lin), transform: `scale(${1.3 - 0.3 * yay(t, 12.0, 18, 0.6)})` }}>YILDA 12 MİLYON €</div>
      <Damga t={t} a={9.64} x={410} y={320}>9.000.000 €</Damga>
      <Damga t={t} a={11.28} x={410} y={500}>+3.000.000 €</Damga>
    </div>
    {/* sayaç */}
    <div style={{ opacity: ip(t, 12.66, 12.8, 0, 1, E.lin) }}>
      <Yuksel t={t} a={12.68} x={540} y={250} b={96} aile="Barlow">1,5 SEZONDA</Yuksel>
      <Yaz x={540} y={640} b={t < 14.16 ? 420 : 560} renk={ALTIN} style={{ transform: `translate(-50%,-50%) scale(${t < 14.16 ? 1 : 1.4 - 0.4 * son})`, textShadow: `0 0 ${80 + 160 * Math.exp(-(t - 14.16) * 6) * (t > 14.16 ? 1 : 0)}px rgba(255,170,40,.7)` }}>{t < 14.16 ? Math.max(say, 12) : 18}</Yaz>
      <Yuksel t={t} a={14.2} x={540} y={930} b={96} aile="Barlow">MİLYON €</Yuksel>
    </div>
    <Toz renk={ALTIN} n={18} />
  </AbsoluteFill>);
};
const Para: React.FC = () => {
  const t = useT(), ac = ip(t, 14.95, 15.45, 0, 1, E.io);
  if (ac <= 0) return <ParaIc />;
  return (<>{[0, 1].map((i) => <div key={i} style={{ position: "absolute", inset: 0, clipPath: i ? "inset(0 0 0 540px)" : "inset(0 540px 0 0)", transform: `translateX(${(i ? 1 : -1) * ac * 620}px)` }}><ParaIc /></div>)}
    {[0, 1].map((i) => <div key={"k" + i} style={{ position: "absolute", top: 0, bottom: 0, left: 540 + (i ? 1 : -1) * ac * 620 - 3, width: 6, background: `linear-gradient(180deg, transparent, ${ALTIN}, transparent)`, opacity: 1 - ac }} />)}</>);
};

/* ---------- 6. klip: ilk sezon 7 gol, 5 asist (15.0 – 17.65) ---------- */
const GX = (i: number) => 540 + (i - 3) * 105, GY = 390;
const Klip: React.FC = () => {
  const t = useT(), gri = ip(t, 17.35, 17.62, 0, 1, E.lin);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <div style={{ position: "absolute", inset: 0, transform: `scale(${1.06 + (t - 15) * 0.03})`, filter: `grayscale(${gri}) brightness(${1 - gri * 0.3})` }}>
      <Sequence from={Math.round(15.2 * FPS)} layout="none"><OffthreadVideo src={staticFile("sane/klip.mp4")} muted style={{ position: "absolute", width: 1080, height: 1920 }} /></Sequence>
      {t < 15.2 && <Img src={staticFile("sane/klip_son.jpg")} style={{ position: "absolute", width: 1080, height: 1920, opacity: 0 }} />}
      {t >= 15.2 + (OLCU.klip_sure as number) - 0.02 && <Img src={staticFile("sane/klip_son.jpg")} style={{ position: "absolute", width: 1080, height: 1920 }} />}
    </div>
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.85) 0%, rgba(5,7,13,.35) 40%, rgba(5,7,13,0) 55%, rgba(5,7,13,.7) 100%)" />
    <Yuksel t={t} a={15.25} x={540} y={200} b={92} aile="Barlow">İLK SEZON · LİG</Yuksel>
    {Array.from({ length: 7 }, (_, i) => { const p = yay(t, 16.08 + i * 0.05, 18, 0.55); return p > 0 && <Bilye key={i} x={GX(i)} y={GY} d={80 * p} g={26} />; })}
    <Yuksel t={t} a={16.1} x={540} y={560} b={150}>7 GOL</Yuksel>
    <Yuksel t={t} a={16.68} x={540} y={730} b={110} renk={BUZ}>5 ASİST</Yuksel>
  </AbsoluteFill>);
};

/* ---------- 7. bu sezon: bilyeler düşer, yuvalar boş kalır, 0 (17.62 – 20.35) ---------- */
const Sifir: React.FC = () => {
  const t = useT(), u = t - 17.62, dal = ip(t, 19.95, 20.35, 0, 1, Easing.bezier(0.7, 0, 0.95, 0.6));
  const s0 = yay(t, 18.48, 18, 0.6), hole = dal * 1400;
  return (<AbsoluteFill style={{ transformOrigin: "540px 820px", transform: `scale(${Math.pow(22, dal)})`, WebkitMaskImage: dal > 0 ? `radial-gradient(ellipse ${hole * 0.55}px ${hole}px at 540px 820px, transparent 98%, #000 100%)` : undefined }}>
    <Fon s="bg_gri" k={1.2 + u * 0.03} /><Yagmur />
    <Kat s="uzgun" ax={245} ay={0} x={540} y={600 - u * 10} k={0.95 + u * 0.025} f="grayscale(1) brightness(.62) contrast(1.1)" />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.8) 0%, rgba(5,7,13,.2) 32%, rgba(5,7,13,.1) 55%, rgba(5,7,13,.9) 100%)" />
    {Array.from({ length: 7 }, (_, i) => <Yuva key={i} x={GX(i)} y={GY} d={80} o={ip(t, 17.62, 17.8, 0, 1)} />)}
    {Array.from({ length: 7 }, (_, i) => { const a = 17.62 + i * 0.045, d = Math.max(0, t - a), y = GY + 0.5 * 5200 * d * d; return y < 2100 && <Bilye key={i} x={GX(i) + (rnd(i) - 0.5) * d * 160} y={y} d={80} o={1 - Math.min(1, d * 1.2)} />; })}
    <Yuksel t={t} a={17.72} c={18.2} x={540} y={600} b={150} renk={BUZ}>BU SEZON?</Yuksel>
    <Yaz x={540} y={820} b={760} style={{ opacity: t < 18.48 ? 0 : 1, transform: `translate(-50%,-50%) scale(${1.6 - 0.6 * s0})`, textShadow: "0 0 90px rgba(127,216,255,.55)" }}>0</Yaz>
    <Yuksel t={t} a={18.62} x={540} y={1260} b={110} aile="Barlow">GOL</Yuksel>
    <Yuksel t={t} a={19.24} x={540} y={1400} b={120} renk={BUZ}>0 ASİST</Yuksel>
  </AbsoluteFill>);
};

/* ---------- 8. 18 deste 7 gole bölünür: her gol 2,5 milyon (20.2 – 24.0) ---------- */
const PX = (i: number) => 540 + (i - 3) * 132, PY = 1370;
const Bolme: React.FC = () => {
  const t = useT(), s = yay(t, 22.4, 18, 0.6);
  const hedef = (k: number) => { if (k < 14) { const p = Math.floor(k / 2), j = k % 2; return { x: PX(p), y: PY - 82 - j * 38, w: 112 }; } return { x: 540, y: 1000, w: 112 }; };
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Fon s="bg_altin" k={1.35 - (t - 20.2) * 0.02} o={0.5} /><Duman y={700} o={0.2} renk={ALTIN} hiz={90} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 50% at 50% 65%, rgba(255,180,60,.16), rgba(5,7,13,.75) 100%)" }} />
    {Array.from({ length: 7 }, (_, i) => { const p = yay(t, 20.48 + i * 0.05, 18, 0.55); return p > 0 && <Bilye key={i} x={PX(i)} y={PY} d={92 * p} g={28} />; })}
    {Array.from({ length: 18 }, (_, k) => { const c = k % 3, r = Math.floor(k / 3), x0 = 540 + (c - 1) * 120, y0 = 470 - r * 40;
      const a = 20.9 + k * 0.035, p = ip(t, a, a + 0.5, 0, 1, E.io), h = hedef(k), x = x0 + (h.x - x0) * p, y = y0 + (h.y - y0) * p - Math.sin(p * Math.PI) * 200;
      const kay = k >= 14 ? ip(t, 21.5, 21.75, 1, 0, E.in) : 1;
      return kay > 0 && <Deste key={k} x={x} y={y} w={112} h={34} o={kay * ip(t, 20.2, 20.4, 0, 1)} r={(1 - p) * (rnd(k) - 0.5) * 8} />; })}
    {Array.from({ length: 7 }, (_, i) => { const g = ip(t, 21.62 + i * 0.04, 21.95 + i * 0.04, 0, 0.571); return g > 0 && <Deste key={"y" + i} x={PX(i)} y={PY - 82 - 2 * 38} w={112} h={34} sx={g / 0.571 * 0.571} />; })}
    {Array.from({ length: 7 }, (_, i) => <Yaz key={"e" + i} x={PX(i)} y={PY - 82 - 3 * 38 - 18} b={36} aile="Barlow" renk={ALTIN} style={{ opacity: ip(t, 22.4 + i * 0.04, 22.55 + i * 0.04, 0, 1, E.lin) }}>2,5M €</Yaz>)}
    <Yuksel t={t} a={20.46} x={540} y={250} b={110} aile="Barlow">ATTIĞI HER GOL</Yuksel>
    <Yaz x={540} y={590} b={380} renk={ALTIN} style={{ opacity: t < 22.4 ? 0 : 1, transform: `translate(-50%,-50%) scale(${1.5 - 0.5 * s})`, textShadow: "0 0 100px rgba(255,170,40,.7)" }}>2,5</Yaz>
    <Yuksel t={t} a={22.62} x={540} y={830} b={110} aile="Barlow">MİLYON EURO</Yuksel>
    <Toz renk={ALTIN} n={20} hiz={2} />
  </AbsoluteFill>);
};

/* ---------- 9. final: Okan Buruk ve soru + yorum kutusu (23.75 – son) ---------- */
const Final: React.FC = () => {
  const t = useT(), u = t - 23.75, g = ip(t, 23.75, 24.25, 0, 1, E.yum), son = ip(t, 25.2, 25.55, 0, 1, E.io);
  const metin = "Bence ", tus = Math.floor(Math.max(0, (t - 25.7) / 0.075)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", WebkitMaskImage: g < 1 ? `linear-gradient(0deg, #000 ${g * 150 - 50}%, transparent ${g * 150}%)` : undefined }}>
    <Fon s="bg_tribun" k={1.2 - u * 0.01} /><Duman y={500} o={0.25} renk="#FFB08A" hiz={60} />
    <Kat s="portre" ax={415} ay={0} x={790 + u * 6} y={760} k={0.86 + u * 0.01} f="grayscale(.8) brightness(.45)" />
    <Kat s="okan" ax={245} ay={0} x={330 - u * 6} y={600} k={1.0 + u * 0.012} />
    <Duman y={1250} o={0.4} renk="#FF9A7A" hiz={170} k={1.3} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.75) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,0) 62%, rgba(5,7,13,.9) 92%)" />
    <Yuksel t={t} a={24.1} x={540} y={240} b={200}>SANE</Yuksel>
    <Yuksel t={t} a={24.4} x={540} y={440} b={190} renk={ALTIN}>GİTMELİ Mİ?</Yuksel>
  </AbsoluteFill>
    {g < 1 && [0, 1, 2].map((i) => <Duman key={i} y={2000 - g * 2900 + i * 160 - 500} o={0.95} renk={["#FFB36B", "#E8453C", "#FFD59A"][i]} hiz={[300, -200, 120][i]} k={1.5} />)}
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
const SON_YAZI = 25.15;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < (SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04);
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.14, 0, 1);
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1600, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Anton", fontSize: 70, lineHeight: 1.3, color: t >= k.s - 0.03 ? (t < k.e + 0.1 ? ALTIN : "white") : "rgba(255,255,255,.7)", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95)" }}>{k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
const VURUS: [number, number][] = [[14.16, 14], [18.48, 20], [22.4, 14]]; // tüm videoda yalnız 3 kamera vuruşu
export const Sane: React.FC<{ ses?: boolean; kapak?: boolean }> = ({ ses = true, kapak = false }) => {
  const f = useCurrentFrame(), t = f / FPS;
  let x = 0, y = 0, z = 1; for (const [v, g] of VURUS) if (t >= v) { const d = t - v; const e = Math.exp(-d * 11); x += Math.sin(d * 95) * g * e * 0.6; y += Math.cos(d * 80) * g * e; z += (g / 900) * e; }
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <AbsoluteFill style={{ transform: `translate(${x}px,${y}px) scale(${z + 0.004})` }}>
      <Cevir a={5.3} b={9.0}><Imza /></Cevir>
      <Cevir a={2.3} b={5.6}><Biri /></Cevir>
      <Cevir a={0} b={2.36}><Acilis /></Cevir>
      <Cevir a={14.9} b={17.65}><Klip /></Cevir>
      <Cevir a={8.94} b={15.45}><Para /></Cevir>
      <Cevir a={20.0} b={24.3}><Bolme /></Cevir>
      <Cevir a={17.62} b={20.35}><Sifir /></Cevir>
      <Cevir a={23.75} b={99}><Final /></Cevir>
    </AbsoluteFill>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 70% at 50% 46%, transparent 55%, rgba(0,0,0,.5) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${staticFile("sane/gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.2 }} />
    {!kapak && <Altyazi />}
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 60, width: 110, opacity: 0.95 }} />
    {ses && <Audio src={staticFile("sane/miks.wav")} />}
  </AbsoluteFill>);
};

export const SaneComposition = () => <Composition id="Sane" component={Sane} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false, kapak: false }} />;
