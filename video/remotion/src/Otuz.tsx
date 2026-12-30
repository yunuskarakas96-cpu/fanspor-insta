// Ronaldo-Messi 36 maç: "Neon Gece" tasarım dili
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./otuz_kelimeler.json";
import OLCU from "./otuz_olcu.json";
import HARF from "./ornek_harf.json";

const EXT = "U+0100-02BA", LAT = "U+0000-00FF,U+2000-206F,U+20AC";
for (const [f, n] of [["Dar", "dar"], ["Genis", "genis"]]) { loadFont({ family: f, url: staticFile(`otuz/${n}-latin.ttf`), unicodeRange: LAT }); loadFont({ family: f, url: staticFile(`otuz/${n}-latin-ext.ttf`), unicodeRange: EXT }); }

const FPS = 60, SURE = 76.5, W = 1080, H = 1920;
const LIME = "#C8FF00", ZEMIN = "#040906";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const s = (p: string) => staticFile(`otuz/${p}`);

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
const Golge: React.FC<{ g?: string }> = ({ g }) => <AbsoluteFill style={{ background: g ?? "linear-gradient(180deg, rgba(4,9,6,.55) 0%, rgba(4,9,6,0) 26%, rgba(4,9,6,0) 58%, rgba(4,9,6,.9) 100%)" }} />;
const Cevir: React.FC<{ a: number; b: number; children: React.ReactNode }> = ({ a, b, children }) => { const t = useT(); return t >= a - 1e-6 && t < b ? <AbsoluteFill style={{ overflow: "hidden" }}>{children}</AbsoluteFill> : null; };


const Logo: React.FC<{ ad: string; x: number; y: number; h: number; r?: number; o?: number; f?: string }> = ({ ad, x, y, h, r = 0, o = 1, f }) => { const [w, H0] = OLCU[("l_" + ad) as keyof typeof OLCU], b = (h * w) / H0;
  return <Img src={s(`l_${ad}.png`)} style={{ position: "absolute", left: x - b / 2, top: y - h / 2, width: b, height: h, transform: `rotate(${r}deg)`, opacity: o, filter: f ?? "drop-shadow(0 24px 40px rgba(0,0,0,.7))" }} />; };

/* ---------- kapak dilinde yazı: sola yaslı, 960 px'e oturan, maskeden yükselen satırlar ---------- */
const en = (x: string) => [...x].reduce((n, c) => n + ((HARF as Record<string, number>)[c] ?? 0.5) - 0.008 + (c === " " ? 0.1 : 0), 0);
const Satir: React.FC<{ a: number; c?: number; y: number; m?: number; renk?: string; x?: number; g?: number; children: string }> = ({ a, c, y, m = 250, renk = "white", x = 60, g = 960, children }) => {
  const t = useT(), b = Math.min(m, g / en(children)), p = ip(t, a, a + 0.55, 0, 1), q = c ? ip(t, c, c + 0.25, 0, 1, E.in) : 0;
  if (t < a || q >= 1) return null; // y = satırın alt çizgisi
  return <div style={{ position: "absolute", left: x - 12, top: y - b * 1.12, height: b * 1.36, padding: "0 12px", overflow: "hidden", whiteSpace: "nowrap", fontFamily: "Dar", fontSize: b, lineHeight: 1.36, letterSpacing: "-.008em", wordSpacing: ".1em", color: renk }}><span style={{ display: "inline-block", transform: `translateY(${(1 - p) * 112 - q * 112}%)`, textShadow: "0 8px 40px rgba(0,0,0,.55)" }}>{children}</span></div>;
};
const Et: React.FC<{ a: number; c?: number; y: number; x?: number; b?: number; renk?: string; children: string }> = ({ a, c, y, x = 60, b = 42, renk = "white", children }) => {
  const t = useT(), p = ip(t, a, a + 0.5, 0, 1), q = c ? ip(t, c, c + 0.2, 1, 0, E.lin) : 1; if (t < a || q <= 0) return null;
  return <div style={{ position: "absolute", left: x, top: y - b * 0.7, display: "flex", alignItems: "center", gap: 22, opacity: q }}><div style={{ width: 80 * p, height: 11, background: LIME }} /><span style={{ fontFamily: "Genis", fontSize: b, lineHeight: 1.4, letterSpacing: ".04em", color: renk, whiteSpace: "nowrap", clipPath: `inset(0 ${(1 - p) * 100}% 0 0)`, textShadow: "0 2px 14px rgba(0,0,0,.8)" }}>{children}</span></div>;
};
const Orta: React.FC<{ x: number; y: number; b: number; renk?: string; aile?: string; o?: number; k?: number; style?: React.CSSProperties; children: React.ReactNode }> = ({ x, y, b, renk = "white", aile = "Dar", o = 1, k = 1, style, children }) => <div style={{ position: "absolute", left: x, top: y, fontFamily: aile, fontSize: b, lineHeight: 1, color: renk, whiteSpace: "nowrap", opacity: o, transform: `translate(-50%,-50%) scale(${k})`, fontVariantNumeric: "tabular-nums", ...style }}>{children}</div>;
// çim yeşili gece stadı + bulanık dev kulüp logosu
const Sahne: React.FC<{ a: number; bg?: 1 | 2; logo?: boolean; ad?: string; lx?: number; ly?: number; isik?: number; children?: React.ReactNode }> = ({ a, bg = 1, logo = true, ad = "galatasaray", lx = 800, ly = 560, isik = 1, children }) => {
  const t = useT(), u = t - a;
  return <AbsoluteFill style={{ background: ZEMIN }}><Fon s={`bg${bg}`} k={1.12 + u * 0.012} f={`brightness(${1.75 * isik})`} x={-u * 5} /><AbsoluteFill style={{ background: `radial-gradient(60% 34% at 50% 32%, rgba(120,255,120,${0.2 * isik}), transparent)` }} />
    {logo && <Logo ad={ad} x={lx + u * 6} y={ly - u * 4} h={860} r={-7 + u * 0.4} o={0.6 * isik} f="blur(8px)" />}<Duman y={500} o={0.13 * isik} renk="#8CFFA0" hiz={60} />{children}</AbsoluteFill>;
};
const Alt: React.FC<{ g?: number }> = ({ g = 1 }) => <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(4,9,6,.45) 0%, rgba(4,9,6,0) 16%, rgba(4,9,6,0) 46%, rgba(4,9,6,${0.6 * g}) 60%, rgba(4,9,6,${0.86 * g}) 71%, #040906 87%)` }} />;
const GOLGE = "contrast(1.05) drop-shadow(0 0 40px rgba(0,0,0,.45))";
// geçiş: çapraz silme + ucunda ince neon ışık
const EGIM = 26;
const Gec: React.FC<{ a: number; b: number; yon?: 1 | -1; d?: number; children: React.ReactNode }> = ({ a, b, yon = 1, d = 0.5, children }) => {
  const t = useT(); if (t < a || t >= b) return null; const p = a <= 0 ? 1 : ip(t, a, a + d, 0, 1, E.io), s0 = p * (100 + EGIM), X = (v: number) => (yon > 0 ? v : 100 - v);
  return <><AbsoluteFill style={{ overflow: "hidden", clipPath: p < 1 ? `polygon(${X(0)}% 0, ${X(s0)}% 0, ${X(s0 - EGIM)}% 100%, ${X(0)}% 100%)` : undefined }}><AbsoluteFill style={{ transform: p < 1 ? `scale(${1.09 - 0.09 * p})` : undefined }}>{children}</AbsoluteFill></AbsoluteFill>
    {p > 0 && p < 1 && <svg width={W} height={H} style={{ position: "absolute", filter: `drop-shadow(0 0 22px ${LIME})` }}><line x1={(X(s0) * W) / 100} y1={0} x2={(X(s0 - EGIM) * W) / 100} y2={H} stroke={LIME} strokeWidth={9} /></svg>}</>;
};
const Cam: React.FC<{ x: number; y: number; w: number; h: number; p: number; vurgu?: boolean; children?: React.ReactNode }> = ({ x, y, w, h, p, vurgu, children }) => p <= 0 ? null : <div style={{ position: "absolute", left: x, top: y + (1 - p) * 90, width: w, height: h, opacity: Math.min(1, p * 1.6), borderRadius: 28, boxSizing: "border-box", background: vurgu ? "linear-gradient(160deg, rgba(200,255,0,.17), rgba(8,22,12,.82) 55%)" : "linear-gradient(160deg, rgba(255,255,255,.13), rgba(8,18,12,.82) 55%)", border: `2px solid ${vurgu ? "rgba(200,255,0,.6)" : "rgba(255,255,255,.2)"}`, boxShadow: "0 40px 90px rgba(0,0,0,.5)" }}>{children}</div>;

/* ---------- sinema: derinlikli fotoğraf ve klip ---------- */
const MASK = "linear-gradient(#000 66%, rgba(0,0,0,.55) 82%, transparent 99%)";
const Derin: React.FC<{ s: string; kat?: boolean; fx: number; fy: number; x: number; y: number; k: number; a: number; z?: number; pan?: number; h?: number; f?: string }> = ({ s: ad, kat, fx, fy: fy0, x, y, k, a, z = 0.018, pan = 0, h = 1360, f = "" }) => {
  const t = useT(), u = Math.max(0, t - a), [w, H0] = OLCU[ad as keyof typeof OLCU], fy = (fy0 * (H0 - 400) + 400) / H0, st = (m: number, p: number): React.CSSProperties => ({ position: "absolute", left: x - fx * w, top: y - fy * H0, width: w, height: H0, maxWidth: "none", transformOrigin: `${fx * 100}% ${fy * 100}%`, transform: `translate(${pan * u * p}px, 0) scale(${k * m})` });
  return <div style={{ position: "absolute", left: 0, top: 0, width: W, height: h, overflow: "hidden", WebkitMaskImage: MASK }}><Img src={s(`${ad}.jpg`)} style={{ ...st(1 + z * u * (kat ? 0.45 : 1), kat ? 0.3 : 1), filter: `contrast(1.05) saturate(.94) ${kat ? "brightness(.86) blur(2px)" : ""} ${f}` }} />{kat && <Img src={s(`${ad}_k.png`)} style={{ ...st(1.006 + z * u, 1), filter: `contrast(1.06) saturate(.97) ${f}` }} />}
    <AbsoluteFill style={{ background: "#0e8a3c", mixBlendMode: "soft-light", opacity: 0.4 }} /></div>;
};
const Klip: React.FC<{ ad: string; n: number; a: number; hiz?: number }> = ({ ad, n, a, hiz = 0.85 }) => {
  const t = useT(), i = Math.max(0, Math.min(n - 1, Math.floor((t - a) * 30 * hiz + 1e-4)));
  return <div style={{ position: "absolute", left: 0, top: 0, width: W, height: 1360, overflow: "hidden", WebkitMaskImage: MASK }}><Img src={s(`${ad}_${String(i).padStart(3, "0")}.jpg`)} style={{ position: "absolute", left: 0, top: 0, width: 1224, height: 1360, marginLeft: -72, transform: `scale(${1 + (t - a) * 0.012})`, filter: "contrast(1.06) saturate(.92)" }} /><AbsoluteFill style={{ background: "#0e8a3c", mixBlendMode: "soft-light", opacity: 0.2 }} /></div>;
};
const Yum: React.FC<{ a: number; b?: number; d?: number; children: React.ReactNode }> = ({ a, b = 999, d = 0.45, children }) => { const t = useT(); if (t < a || t >= b) return null; const p = ip(t, a, a + d, 0, 1, E.lin); return <AbsoluteFill style={{ opacity: p, background: ZEMIN }}>{children}</AbsoluteFill>; };
const Zem: React.FC<{ children: React.ReactNode }> = ({ children }) => <AbsoluteFill style={{ background: ZEMIN }}>{children}<Duman y={760} o={0.09} renk="#8CFFA0" hiz={45} /><AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,9,6,.62) 0%, rgba(4,9,6,0) 15%, rgba(4,9,6,0) 48%, rgba(4,9,6,.55) 62%, rgba(4,9,6,.86) 74%, #040906 88%)" }} /></AbsoluteFill>;
const Iki: React.FC<{ a: number; sol: React.ReactNode; sag: React.ReactNode }> = ({ a, sol, sag }) => { const t = useT(), p = ip(t, a, a + 0.7, 0, 1, E.io), k = (1 - p) * 90; return <><div style={{ position: "absolute", inset: 0, clipPath: "polygon(0 0, 55% 0, 46% 72%, 0 72%)", transform: `translateX(${-k}px)` }}>{sol}</div><div style={{ position: "absolute", inset: 0, clipPath: "polygon(55% 0, 100% 0, 100% 72%, 46% 72%)", transform: `translateX(${k}px)` }}>{sag}</div>
  <svg width={W} height={H} style={{ position: "absolute", filter: `drop-shadow(0 0 16px ${LIME})`, WebkitMaskImage: "linear-gradient(#000 45%, transparent 68%)" }}><line x1={594} y1={0} x2={594 - 97.2 * p} y2={1382 * p} stroke={LIME} strokeWidth={7} /></svg></>; };
// 36 maçlık çizgi: hikâye ilerledikçe dolar
const RAY: [number, number][] = [[5.92, 1], [17.12, 3], [28.04, 9], [29.95, 10], [34.96, 20], [39.76, 32], [43.41, 33], [46.72, 36]];
const Ray: React.FC = () => {
  const t = useT(), g = ip(t, 5.92 - 0.2, 5.92 + 0.5, 0, 1) * ip(t, 64.64 - 0.2, 64.64 + 0.3, 1, 0); if (g <= 0) return null;
  let v = 0, n = 0, son = 0; for (const [a, k] of RAY) if (t >= a) { v = n + (k - n) * ip(t, a, a + 0.8, 0, 1, E.yum); n = k; son = a; } const no = Math.max(1, Math.round(v)), h = Math.exp(-Math.max(0, t - son - 0.6) * 3);
  return <div style={{ position: "absolute", left: 0, top: 0, opacity: g }}><div style={{ position: "absolute", left: 660, width: 360, top: 82, textAlign: "right", fontFamily: "Genis", fontSize: 34, letterSpacing: ".04em", color: "white", textShadow: "0 2px 14px rgba(0,0,0,.9)", whiteSpace: "nowrap" }}>MAÇ <span style={{ color: LIME, display: "inline-block", minWidth: 50 }}>{no}</span> / 36</div>
    {Array.from({ length: 36 }, (_, i) => <div key={i} style={{ position: "absolute", left: 196 + i * 23, top: 146, width: 15, height: i === no - 1 ? 26 : 16, marginTop: i === no - 1 ? -5 : 0, borderRadius: 4, background: i < no ? LIME : "rgba(255,255,255,.28)", boxShadow: i === no - 1 ? `0 0 ${14 + 16 * h}px ${LIME}` : undefined }} />)}</div>;
};
/* 1 */
const Kanca: React.FC = () => <Zem><Derin s="walk" kat fx={0.52} fy={0.46} x={560} y={600} k={0.74} a={0} z={0.02} pan={-3} /></Zem>;
const KancaY: React.FC = () => <><Et a={-1} c={3.58} y={1015}>36 MAÇ, SADECE 1 GOL FARK</Et><Satir a={-1} c={3.53} y={1290} m={236}>RONALDO</Satir><Satir a={-1} c={3.58} y={1510} renk={LIME} m={236}>MESSI</Satir><Satir a={3.68} y={1290} m={250}>36 KEZ</Satir><Satir a={4.03} y={1510} renk={LIME}>KARŞI KARŞIYA</Satir></>;
/* 2: 23 Nisan 2008 */
const Ilk: React.FC = () => { const A = 5.92 - 0.35; return <><Zem><Iki a={A} sol={<Derin s="gencr" fx={0.45} fy={0.2} x={285} y={430} k={0.62} a={A} />} sag={<Derin s="gencm" fx={0.45} fy={0.42} x={800} y={600} k={0.62} a={A} />} /></Zem>
  <Et a={5.92} c={9.26} y={1015}>23 NİSAN 2008 · CAMP NOU</Et><Satir a={6.02} c={9.21} y={1290} m={230}>İLK</Satir><Satir a={6.32} c={9.26} y={1510} renk={LIME} m={215}>KARŞILAŞMA</Satir>
  <Satir a={9.36} y={1300} g={440} m={170}>RONALDO</Satir><Satir a={9.66} y={1500} g={440} m={185} renk={LIME}>23 YAŞ</Satir><Satir a={11.04} x={590} y={1300} g={430} m={170}>MESSI</Satir><Satir a={11.29} x={590} y={1500} g={430} m={185} renk={LIME}>20 YAŞ</Satir></>; };
const Pen08: React.FC = () => <><Zem><Klip ad="pen08" n={81} a={11.73} hiz={1.12} /><Yum a={13.79} d={0.35}><Klip ad="yuz08" n={56} a={13.39} hiz={0.75} /></Yum></Zem>
  <Et a={12.28} c={14.1} y={1070}>MAÇIN BAŞI</Et><Satir a={12.98} c={14.1} y={1290} m={215}>PENALTI</Satir><Satir a={13.44} c={14.15} y={1510} renk={LIME} m={236}>KAÇTI</Satir>
  <Et a={14.3} y={1130}>BARCELONA · MANCHESTER UNITED</Et><Satir a={14.4} y={1490} renk={LIME} m={330}>0 - 0</Satir></>;
/* 3: Roma */
const Roma: React.FC = () => <><Zem><Derin s="roma" fx={0.32} fy={0.4} x={450} y={560} k={0.8} a={15.33} z={0.03} /><Yum a={20.11}><Derin s="romab" kat fx={0.5} fy={0.25} x={540} y={450} k={0.72} a={20.11} z={0.03} /></Yum></Zem>
  <Et a={15.73} c={19.02} y={1070}>27 MAYIS 2009 · ROMA</Et><Satir a={17.12} c={18.97} y={1290} m={200}>ŞAMPİYONLAR LİGİ</Satir><Satir a={17.72} c={19.02} y={1510} renk={LIME} m={215}>FİNALİ</Satir>
  <Et a={19.12} y={1050}>BARCELONA 2 - 0 MAN UNITED</Et><Satir a={19.22} y={1290} m={215}>GOL</Satir><Satir a={19.47} y={1510} renk={LIME} m={225}>MESSI</Satir></>;
/* 4: Madrid */
const Tanitim: React.FC = () => <><Zem><Derin s="tanitim" kat fx={0.53} fy={0.3} x={560} y={430} k={0.94} a={21.69} z={0.022} pan={4} /></Zem>
  <Et a={22.04} y={1070}>2009 YAZI</Et><Satir a={22.34} c={24.29} y={1290} m={215}>RONALDO</Satir><Satir a={22.84} c={24.34} y={1510} renk={LIME} m={215}>REAL MADRID'DE</Satir><Satir a={24.44} y={1290} m={215}>ARTIK</Satir><Satir a={24.74} y={1510} renk={LIME} m={225}>AYNI LİGDE</Satir></>;
/* 5-6: 2011 */
const Kral: React.FC = () => <><Zem><Derin s="kafa" fx={0.45} fy={0.14} x={500} y={420} k={0.85} a={25.69} z={0.028} /><Yum a={29.22} d={0.3}><Klip ad="kosu11" n={49} a={29.22} hiz={0.8} /></Yum></Zem>
  <Et a={26.04} y={1040}>20 NİSAN 2011 · KRAL KUPASI</Et><Satir a={26.54} c={27.94} y={1290} m={230}>FİNAL</Satir><Satir a={28.04} y={1290} m={205}>BU KEZ KAFAYLA</Satir><Satir a={29.07} y={1510} renk={LIME} m={225}>RONALDO</Satir></>;
const Cevap: React.FC = () => <><Zem><Derin s="bern" kat fx={0.4} fy={0.16} x={530} y={440} k={0.8} a={29.6} z={0.03} /><Yum a={31.65} d={0.3}><Klip ad="messi11" n={102} a={30.8} hiz={1.25} /></Yum></Zem>
  <Et a={29.95} y={1050}>BİR HAFTA SONRA · MADRID</Et><Satir a={30.25} y={1290} m={215}>MESSI'DEN</Satir><Satir a={31.9} y={1510} renk={LIME} m={215}>2 GOLLÜ CEVAP</Satir></>;
/* 7 */
const Esit: React.FC = () => <><Zem><Derin s="ikili" fx={0.575} fy={0.3} x={540} y={500} k={0.9} a={33.04} z={0.024} /></Zem>
  <Et a={33.39} c={36.5} y={1015}>7 EKİM 2012 · CAMP NOU</Et><Satir a={34.96} c={36.45} y={1290} m={215}>İKİSİ DE</Satir><Satir a={35.36} c={36.5} y={1510} renk={LIME} m={215}>2 GOL ATTI</Satir>
  <Et a={36.6} y={1130}>BARCELONA · REAL MADRID</Et><Satir a={36.7} y={1490} renk={LIME} m={330}>2 - 2</Satir></>;
/* 8 */
const Forma: React.FC = () => <><Zem><Klip ad="forma17" n={96} a={37.7} hiz={0.759} /><Yum a={41.29} d={0.4}><Derin s="formam" fx={0.42} fy={0.42} x={500} y={590} k={1.0} a={41.04} z={0.02} pan={-5} /></Yum></Zem>
  <Et a={38.05} y={1060}>23 NİSAN 2017 · MADRID</Et><Satir a={39.56} c={40.94} y={1290} m={215}>SON ANDA</Satir><Satir a={40.01} c={40.99} y={1510} renk={LIME} m={225}>MESSI</Satir><Satir a={41.04} y={1290} m={215}>FORMASINI</Satir><Satir a={41.54} y={1510} renk={LIME} m={225}>GÖSTERDİ</Satir></>;
const Forma2: React.FC = () => <><Zem><Derin s="formar" kat fx={0.5} fy={0.25} x={540} y={560} k={0.66} a={43.06} z={0.03} /></Zem>
  <Et a={43.41} y={1070}>13 AĞUSTOS 2017 · BARSELONA</Et><Satir a={43.91} y={1290} m={215}>RONALDO DA</Satir><Satir a={44.88} y={1510} renk={LIME} m={225}>AYNISINI YAPTI</Satir></>;
/* 9: son maç */
const SonMac: React.FC = () => <><Zem><Derin s="camp" kat fx={0.5} fy={0.22} x={540} y={520} k={0.66} a={46.32} z={0.02} /><Yum a={50.5}><Klip ad="pen20" n={100} a={50.5} hiz={0.661} /></Yum><Yum a={54.46} d={0.25}><Klip ad="gol20" n={46} a={54.46} hiz={0.75} /></Yum></Zem>
  <Et a={46.72} c={50.7} y={1070}>8 ARALIK 2020 · CAMP NOU</Et><Satir a={46.92} c={50.65} y={1290} m={225}>SON</Satir><Satir a={47.27} c={50.7} y={1510} renk={LIME} m={215}>KARŞILAŞMA</Satir>
  <Et a={50.8} y={1070}>12 YIL SONRA</Et><Satir a={51.2} c={53.56} y={1290} m={215}>YİNE RONALDO</Satir><Satir a={52.77} c={53.6} y={1510} renk={LIME} m={215}>YİNE PENALTI</Satir><Satir a={53.68} y={1290} m={225}>BU KEZ ATTI</Satir><Satir a={54.61} y={1510} renk={LIME} m={225}>HEM DE 2 KEZ</Satir></>;
/* 10: bilanço */
const Bilanco: React.FC = () => {
  const t = useT(), A = 55.76 - 0.35, g = ip(t, 59.95 - 0.1, 59.95 + 0.4, 0, 1), q = ip(t, 63.04 - 0.35, 63.04, 0, 1), S = (x: number, y: number, a: number, v: number, r: string, b = 200) => t < a ? null : <Orta x={x} y={y} b={b} renk={r} k={0.9 + 0.1 * Math.min(1.08, yay(t, a, 14, 0.7))} o={ip(t, a, a + 0.25, 0, 1)}>{Math.round(ip(t, a, a + 0.6, 0, v, E.yum))}</Orta>;
  return <><Zem><Iki a={A} sol={<Derin s="port_m" fx={0.5} fy={0.23} x={290} y={500} k={0.62} a={A} />} sag={<Derin s="port_r" fx={0.5} fy={0.22} x={810} y={500} k={0.62} a={A} />} /></Zem>
    <div style={{ opacity: 1 - q }}><Orta x={230} y={1010} b={78}>MESSI</Orta><Orta x={850} y={1010} b={78}>RONALDO</Orta>
      <Cam x={60} y={1075} w={960} h={220} p={ip(t, 57.04 - 0.4, 57.04 + 0.2, 0, 1)}>{null}</Cam>{S(230, 1190, 57.04 + 0.2, 16, LIME)}{t > 57.04 - 0.2 && <><Orta x={540} y={1160} b={44} aile="Genis">GALİBİYET</Orta><Orta x={540} y={1222} b={30} aile="Genis" renk="rgba(255,255,255,.75)">9 BERABERLİK</Orta></>}{S(850, 1190, 58.12 + 0.2, 11, "white")}
      <Cam x={60} y={1320} w={960} h={220} p={g}>{null}</Cam>{g > 0 && <Orta x={540} y={1430} b={44} aile="Genis" o={g}>GOL</Orta>}{S(230, 1435, 59.95 + 0.45, 22, LIME)}{S(850, 1435, 59.95 + 1.05, 21, "white")}</div>
    <Et a={62.94} y={1050}>12 YIL, 36 MAÇ</Et><Satir a={63.04} y={1290} m={215}>FARK SADECE</Satir><Satir a={63.49} y={1510} renk={LIME} m={250}>1 GOL</Satir></>;
};
/* 11: Monaco */
const Monaco: React.FC = () => <><Zem><Derin s="monaco" fx={0.485} fy={0.34} x={540} y={560} k={0.83} a={64.24} z={0.018} pan={-3} /></Zem>
  <Et a={64.74} y={1060}>MONACO, 2019 · RONALDO</Et><Satir a={67.88} y={1290} m={200}>"O BENİ İLERİ İTTİ</Satir><Satir a={69.12} y={1510} renk={LIME} m={215}>BEN DE ONU"</Satir></>;
/* 12 */
const Birlikte: React.FC = () => <><Zem><Derin s="camp" kat fx={0.52} fy={0.16} x={540} y={470} k={0.86} a={69.52} z={0.022} /></Zem>
  <Satir a={70.32} y={1290} m={215}>BİRBİRLERİNİ</Satir><Satir a={71.22} y={1510} renk={LIME} m={225}>BÜYÜTTÜLER</Satir></>;
const Final: React.FC = () => {
  const t = useT(), A = 72.28 - 0.35, son = ip(t, 74.16 - 0.1, 74.16 + 0.3, 0, 1, E.io), metin = "Bence ", tus = Math.floor(Math.max(0, (t - 74.16 - 0.35) / 0.08)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><Zem><Iki a={A} sol={<Derin s="port_r" kat fx={0.5} fy={0.22} x={285} y={470} k={0.66} a={A} />} sag={<Derin s="port_m" kat fx={0.5} fy={0.23} x={815} y={470} k={0.66} a={A} />} /></Zem>
    <Et a={72.28} y={950}>36 MAÇLIK DÜELLO</Et><Satir a={72.81} y={1175} m={215}>KAZANANI</Satir><Satir a={73.26} y={1380} renk={LIME} m={215}>SENCE KİM?</Satir>
    {son > 0 && <div style={{ position: "absolute", left: 120, top: 1400, width: 840, height: 140, borderRadius: 70, background: "rgba(248,250,255,.97)", boxShadow: "0 24px 70px rgba(0,0,0,.6)", transform: `translateY(${(1 - son) * 620}px)`, display: "flex", alignItems: "center", padding: "0 22px 0 26px", boxSizing: "border-box" }}>
      <Img src={staticFile("logo.png")} style={{ width: 92, height: 92, objectFit: "contain", background: ZEMIN, borderRadius: 99, padding: 8, boxSizing: "border-box" }} />
      <span style={{ fontFamily: "Genis", fontSize: 46, marginLeft: 24, color: tus ? "#10131c" : "#7b8396", flex: 1, whiteSpace: "pre" }}>{tus ? metin.slice(0, tus) + (tus > 9 ? "..." : "") : "Yorum yaz"}<span style={{ opacity: imlec ? 1 : 0, color: "#2E9E3F" }}>|</span></span>
      <div style={{ width: 96, height: 96, borderRadius: 99, background: LIME, display: "flex", alignItems: "center", justifyContent: "center" }}><svg width={48} height={48} viewBox="0 0 24 24"><path d="M12 20V5M5 11.5 12 4.5l7 7" stroke="#0A120C" strokeWidth={3.2} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg></div>
    </div>}
  </>);
};

/* ---------- altyazı ---------- */
type K = { w: string; s: number; e: number };
const SAYFA: K[][] = (() => { const o: K[][] = []; let c: K[] = []; (KEL as K[]).forEach((k, i) => { c.push(k); const n = (KEL as K[])[i + 1]; if (c.length === 3 && n && n.w.length <= 3 && /[.,]$/.test(n.w)) return; if (c.length >= 3 || /[.?!:,]$/.test(k.w)) { o.push(c); c = []; } }); if (c.length) o.push(c); return o; })();
const SON_YAZI = 74.11;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < Math.min((SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04, p[p.length - 1].e + 0.45));
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.12, 0, 1), h = p.map((k) => k.w).join(" ").length;
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1588, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Dar", fontSize: h > 24 ? 62 : 72, lineHeight: 1.3, color: t >= k.s - 0.03 && t < k.e + 0.1 ? LIME : "white", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95), 0 0 6px rgba(0,0,0,.9)" }}>{k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr").replace("CRİSTİANO", "CRISTIANO").replace("LİONEL", "LIONEL").replace("MESSİ", "MESSI").replace("MADRİD", "MADRID").replace("DEPORTİVO", "DEPORTIVO")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
export const Otuz: React.FC<{ ses?: boolean }> = ({ ses = true }) => {
  const f = useCurrentFrame(), t = f / FPS;
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Gec a={0} b={6.19} d={0.6} yon={-1}><Kanca /><KancaY /></Gec>
    <Gec a={5.57} b={12.35} d={0.6} yon={1}><Ilk /></Gec>
    <Yum a={11.73} b={16.0} d={0.5}><Pen08 /></Yum>
    <Gec a={15.38} b={22.31} d={0.6} yon={1}><Roma /></Gec>
    <Gec a={21.69} b={26.31} d={0.6} yon={-1}><Tanitim /></Gec>
    <Yum a={25.69} b={30.22} d={0.5}><Kral /></Yum>
    <Yum a={29.6} b={33.66} d={0.5}><Cevap /></Yum>
    <Gec a={33.04} b={38.32} d={0.6} yon={1}><Esit /></Gec>
    <Gec a={37.7} b={43.68} d={0.6} yon={-1}><Forma /></Gec>
    <Yum a={43.06} b={46.99} d={0.5}><Forma2 /></Yum>
    <Gec a={46.37} b={56.03} d={0.6} yon={-1}><SonMac /></Gec>
    <Gec a={55.41} b={64.91} d={0.6} yon={1}><Bilanco /></Gec>
    <Yum a={64.29} b={70.19} d={0.5}><Monaco /></Yum>
    <Yum a={69.57} b={72.55} d={0.5}><Birlikte /></Yum>
    <Gec a={71.93} b={99} d={0.6} yon={-1}><Final /></Gec>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 90% 72% at 50% 46%, transparent 58%, rgba(0,0,0,.4) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${s("gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.13 }} />
    <Ray /><Altyazi />
    <div style={{ position: "absolute", left: 0, bottom: 0, height: 8, width: `${(t / SURE) * 100}%`, background: LIME, boxShadow: "0 0 18px rgba(200,255,0,.7)" }} />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 70, left: 60, width: 100 }} />
    {ses && <Audio src={s("miks.wav")} />}
  </AbsoluteFill>);
};
export const OtuzComposition = () => <Composition id="Otuz" component={Otuz} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
