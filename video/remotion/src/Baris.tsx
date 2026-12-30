// Barış Alper: "Neon Gece" tasarım dili
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./baris_kelimeler.json";
import OLCU from "./baris_olcu.json";
import HARF from "./ornek_harf.json";

const EXT = "U+0100-02BA", LAT = "U+0000-00FF,U+2000-206F,U+20AC";
for (const [f, n] of [["Dar", "dar"], ["Genis", "genis"]]) { loadFont({ family: f, url: staticFile(`baris/${n}-latin.ttf`), unicodeRange: LAT }); loadFont({ family: f, url: staticFile(`baris/${n}-latin-ext.ttf`), unicodeRange: EXT }); }

const FPS = 60, SURE = 38.4, W = 1080, H = 1920;
const LIME = "#C8FF00", ZEMIN = "#040906";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const s = (p: string) => staticFile(`baris/${p}`);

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

/* 1. kanca: 2 milyondan 40 milyona */
const Kanca: React.FC = () => {
  const t = useT(), v = Math.round(ip(t, 2.75, 3.7, 2, 40, E.yum)), z = t > 3.7 ? Math.exp(-(t - 3.7) * 5) : 0;
  return <Sahne a={0} bg={2}>
    <Kat s="gol" ax={475} ay={0} x={470 + t * 4} y={300 - t * 7} k={0.86 + t * 0.012 + z * 0.02} f={GOLGE} /><Alt />
    <Et a={-1} c={2.6} y={1030}>GALATASARAY'A MALİYETİ</Et><Et a={2.75} y={1030}>KONUŞULAN RAKAM</Et><Satir a={-1} y={1285}>BARIŞ ALPER</Satir>
    <Satir a={-1} y={1510} renk={LIME} m={236}>{`${v} MİLYON €`}</Satir>
  </Sahne>;
};
/* 2. iki talip */
const Talip: React.FC = () => {
  const t = useT(), u = t - 4.2, g = yay(t, 4.3, 13, 0.7), n = ip(t, 6.5, 7.05, 0, 1, E.io), q = yay(t, 6.62, 13, 0.7);
  return <Sahne a={4.2} logo={false}>
    <Logo ad="crystal-palace" x={540 - 262 * n} y={345 - u * 4 + n * 20} h={(470 - 90 * n) * (0.7 + 0.3 * Math.min(1.1, g))} o={Math.min(1, g * 2)} f="drop-shadow(0 30px 60px rgba(0,0,0,.6))" />
    {q > 0 && <Logo ad="newcastle" x={802 + (1 - Math.min(1, q)) * 500} y={370 - u * 4} h={385} f="drop-shadow(0 30px 60px rgba(0,0,0,.6))" />}
    <Kat s="bakis" ax={880} ay={0} x={540} y={590 - u * 9} k={0.72 + u * 0.008} f={GOLGE} /><Alt g={1.08} />
    <Et a={4.3} c={6.45} y={1070}>PREMIER LEAGUE</Et><Satir a={4.32} c={6.45} y={1290}>CRYSTAL PALACE</Satir><Satir a={5.08} c={6.45} y={1510} renk={LIME} m={190}>İSTİYOR</Satir>
    <Et a={6.6} y={1070}>İDDİA</Et><Satir a={6.64} y={1290} m={230}>NEWCASTLE DA</Satir><Satir a={7.28} y={1510} renk={LIME}>ŞARTLARI SORDU</Satir>
  </Sahne>;
};
/* 3. menajer: uçuş hattı */
const Menajer: React.FC = () => {
  const t = useT(), u = t - 8.35, p = ip(t, 8.75, 9.95, 0, 1, E.io), P0 = [905, 800], P1 = [560, 180], P2 = [205, 430], B = (k: number) => [0, 1].map((i) => (1 - k) ** 2 * P0[i] + 2 * k * (1 - k) * P1[i] + k * k * P2[i]);
  const b = B(p), b2 = B(Math.min(1, p + 0.01)), ac = (Math.atan2(b2[1] - b[1], b2[0] - b[0]) * 180) / Math.PI, yol = Array.from({ length: 61 }, (_, i) => B((i / 60) * p)).map((q, i) => (i ? "L" : "M") + q.map((v) => v.toFixed(1)).join(" ")).join(""), tam = Array.from({ length: 61 }, (_, i) => B(i / 60)).map((q, i) => (i ? "L" : "M") + q.join(" ")).join(""), k2 = ip(t, 11.0, 11.5, 0, 1, E.io);
  const son = p > 0.98 ? P2 : b;
  return <Sahne a={8.35} bg={2} logo={k2 > 0.5} ad="crystal-palace" lx={760} ly={500}>
    <div style={{ position: "absolute", inset: 0, opacity: 1 - k2 }}><svg width={W} height={H} style={{ position: "absolute" }}>
      <path d={tam} fill="none" stroke="rgba(255,255,255,.28)" strokeWidth={7} strokeDasharray="4 24" strokeLinecap="round" /><path d={yol} fill="none" stroke={LIME} strokeWidth={13} strokeLinecap="round" style={{ filter: `drop-shadow(0 0 16px ${LIME})` }} />
      <g transform={`translate(${P0[0]} ${P0[1]})`}><circle r={86 + 5 * Math.sin(t * 5)} fill="rgba(200,255,0,.25)" /><circle r={74} fill="#E30A17" stroke="white" strokeWidth={6} /><circle cx={-12} r={36} fill="white" /><circle cx={-3} r={29} fill="#E30A17" /><path d="M0 -16L3.8 -5.200L15.200 -4.900L6.100 2L9.400 13L0 6.500L-9.400 13L-6.100 2L-15.200 -4.900L-3.800 -5.200Z" transform="translate(32 0) rotate(-90)" fill="white" /></g>
      <g transform={`translate(${P2[0]} ${P2[1]}) scale(${1 + 0.12 * Math.sin(Math.PI * ip(t, 9.85, 10.25, 0, 1))})`}><circle r={86 + 5 * Math.sin(t * 5 + 1)} fill="rgba(200,255,0,.25)" opacity={p} /><clipPath id="ing"><circle r={74} /></clipPath><g clipPath="url(#ing)"><rect x={-80} y={-80} width={160} height={160} fill="white" /><rect x={-15} y={-80} width={30} height={160} fill="#CE1124" /><rect x={-80} y={-15} width={160} height={30} fill="#CE1124" /></g><circle r={74} fill="none" stroke="white" strokeWidth={6} /></g>
      <g transform={`translate(${son[0]} ${son[1]}) rotate(${ac + 90}) scale(5.4)`} opacity={p > 0.02 && p < 0.985 ? 1 : 0}><path d="M0 -12C1.500 -12 2 -9.500 2 -7.500V-3L12 4V6.500L2 3.500V8.500L5 11V13L0 11.500L-5 13V11L-2 8.500V3.500L-12 6.500V4L-2 -3V-7.500C-2 -9.500 -1.500 -12 0 -12Z" fill="white" style={{ filter: "drop-shadow(0 2px 3px rgba(0,0,0,.6))" }} /></g></svg>
      <Orta x={870} y={935} b={70}>İSTANBUL</Orta><Orta x={225} y={575} b={84} renk={LIME} o={ip(t, 9.6, 9.9, 0, 1)}>İNGİLTERE</Orta></div>
    {k2 > 0 && <Kat s="ant" ax={480} ay={0} x={470 - (1 - k2) * 800} y={300 - u * 5} k={0.92 + u * 0.008} f={GOLGE} />}<Alt />
    <Et a={8.5} c={10.95} y={1015}>TUNCAY MALDAN</Et><Satir a={8.48} c={10.95} y={1290} m={205}>MENAJERİ</Satir><Satir a={9.4} c={10.95} y={1510} renk={LIME}>YOLA ÇIKTI</Satir>
    <Et a={11.2} y={1070}>MENAJERİ AÇIKLADI</Et><Satir a={11.28} y={1290}>CRYSTAL PALACE</Satir><Satir a={12.8} y={1510} renk={LIME}>BARIŞ'I SORDU</Satir>
  </Sahne>;
};
/* 4. sürpriz: kapalı arma */
const KALKAN = "M0 -210C70 -180 130 -172 185 -176V20C185 130 95 190 0 235C-95 190 -185 130 -185 20V-176C-130 -172 -70 -180 0 -210Z";
const Surpriz: React.FC = () => {
  const t = useT(), u = t - 14.05, g = ip(t, 16.3, 16.9, 0, 1, E.io), q = yay(t, 17.4, 12, 0.6), i = ip(t, 14.6, 15.4, 0, 1), n = 0.5 + 0.5 * Math.sin(t * 6);
  return <Sahne a={14.05} isik={0.35 + 0.65 * i} logo={false}>
    <div style={{ opacity: 1 - g }}><Kat s="onden" ax={735} ay={0} x={540} y={300 - u * 8} k={0.86 + u * 0.012} f={`brightness(${0.08 + 0.95 * i}) contrast(1.05) drop-shadow(0 0 2px rgba(200,255,0,.8)) drop-shadow(0 0 26px rgba(200,255,0,.35))`} /></div>
    {g > 0 && <Logo ad="galatasaray" x={540 - 262 * Math.min(1, Math.max(0, q))} y={600 - (t - 16.3) * 5} h={560 - 150 * Math.min(1, Math.max(0, q))} o={g * (1 - 0.35 * Math.min(1, Math.max(0, q)))} f="drop-shadow(0 30px 60px rgba(0,0,0,.6))" />}
    {q > 0 && <svg width={W} height={H} style={{ position: "absolute" }}><g transform={`translate(790 ${600 - (t - 16.3) * 5}) scale(${1.12 * q})`} style={{ filter: `drop-shadow(0 0 ${26 + 22 * n}px rgba(200,255,0,.75))` }}><path d={KALKAN} fill="#07150B" stroke={LIME} strokeWidth={13} strokeLinejoin="round" /></g></svg>}{q > 0 && <Orta x={790} y={600 - (t - 16.3) * 5} b={330} renk={LIME} k={q}>?</Orta>}
    <Alt />
    <Satir a={14.56} c={16.25} y={1290}>ASIL</Satir><Satir a={14.88} c={16.25} y={1510} renk={LIME} m={190}>SÜRPRİZ</Satir>
    <Et a={16.5} y={1025}>GALATASARAY'DAN DAHA ÇOK</Et><Satir a={17.25} y={1290} m={200}>SEVİNECEK</Satir><Satir a={18.05} y={1510} renk={LIME}>BİR KULÜP VAR</Satir>
  </Sahne>;
};
/* 5. Keçiörengücü ve yüzde 20 */
const Keci: React.FC = () => {
  const t = useT(), u = t - 18.9, k2 = ip(t, 21.15, 21.6, 0, 1, E.io), y = ip(t, 21.35, 21.75, 0, 1), v = t > 21.75 ? Math.exp(-(t - 21.75) * 5) : 0;
  return <Sahne a={18.9} bg={2} logo={false}>
    <Logo ad="keciorengucu" x={790 + u * 6} y={520} h={640} o={0.75} f="blur(3px) brightness(.95)" />
    {k2 < 1 && <div style={{ opacity: 1 - k2, transform: `translateX(${-k2 * 260}px)` }}><Kat s="keci" ax={605} ay={0} x={400} y={300 - u * 9} k={1.02 + u * 0.012} f={GOLGE} /></div>}
    {k2 > 0 && <div style={{ opacity: Math.min(1, k2 * 1.6), transform: `translateX(${(1 - k2) * 420}px)` }}><Kat s="keci2" ax={960} ay={0} x={500} y={290 - (t - 21.2) * 9} k={0.86 + (t - 21.2) * 0.012 + v * 0.015} f={GOLGE} /></div>}<Alt />
    <Et a={19.05} c={21.3} y={1070}>ESKİ TAKIMI</Et><Satir a={19.7} c={21.3} y={1310} renk={LIME}>KEÇİÖRENGÜCÜ</Satir>
    <Et a={21.4} y={985}>SATIŞTAN KEÇİÖRENGÜCÜ</Et><Satir a={20.84} c={21.3} y={1510} m={190}>BONSERVİSTEN</Satir>{y > 0 && <><Satir a={21.45} y={1290} m={236}>YÜZDE 20</Satir><Satir a={22.0} y={1510} renk={LIME}>PAY ALACAK</Satir></>}
  </Sahne>;
};
/* 6. hesap: 40 kutunun 8'i kasaya iner */
const Hesap: React.FC = () => {
  const t = useT(), dol = Math.round(ip(t, 23.2, 23.95, 0, 40, E.lin)), ind = (i: number) => ip(t, 24.75 + i * 0.13, 25.4 + i * 0.13, 0, 1, E.io), say = Math.min(8, Math.max(0, Array.from({ length: 8 }, (_, i) => ind(i)).filter((x) => x >= 0.97).length)), v = t > 26.4 ? Math.exp(-(t - 26.4) * 5) : 0;
  return <Sahne a={22.8} logo={false}>
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,9,6,.3), rgba(4,9,6,.55) 60%, #040906 92%)" }} />
    <Et a={23.0} y={262}>SATIŞ OLURSA</Et><Satir a={23.2} y={478} m={190}>40 MİLYON €</Satir>
    <Cam x={60} y={520} w={960} h={450} p={ip(t, 22.95, 23.45, 0, 1)}>{null}</Cam>
    {Array.from({ length: 40 }, (_, i) => { const kol = i % 10, sat = Math.floor(i / 10), x = 100 + kol * 89.5, y = 560 + sat * 96, sec = sat === 3 && kol < 8, m = sec ? ind(kol) : 0, hx = 318 + (kol % 4) * 0, tx = 100 + kol * 55 + hx * 0; return <div key={i} style={{ position: "absolute", left: x + (tx - x) * m * 0 + (520 - x) * m, top: y + (1210 - y) * m - Math.sin(Math.PI * m) * 40, width: 74, height: 80, borderRadius: 13, opacity: m > 0.93 ? 1 - (m - 0.93) / 0.07 : 1, transform: `scale(${1 - 0.35 * m})`, background: i < dol ? (sec && t > 24.4 ? LIME : "#E9EFE6") : "rgba(255,255,255,.08)", boxShadow: sec && t > 24.4 ? "0 0 26px rgba(200,255,0,.6)" : undefined }} />; })}
    <Cam x={60} y={1040} w={960} h={440} p={ip(t, 23.95, 24.5, 0, 1)} vurgu>
      <Logo ad="keciorengucu" x={190} y={220} h={300} o={1} f="drop-shadow(0 30px 60px rgba(0,0,0,.6))" /><div style={{ position: "absolute", left: 370, top: 44, fontFamily: "Genis", fontSize: 34, letterSpacing: ".04em", color: "white" }}>KEÇİÖRENGÜCÜ'NÜN KASASI</div>
      <div style={{ position: "absolute", left: 370 - 6, top: 108, fontFamily: "Dar", fontSize: 300, lineHeight: 1, color: LIME, transform: `scale(${1 + v * 0.08})`, transformOrigin: "0 60%", textShadow: "0 0 60px rgba(200,255,0,.45)" }}>{say}</div><div style={{ position: "absolute", left: 370 + 175, top: 270, fontFamily: "Dar", fontSize: 106, lineHeight: 1, color: "white", whiteSpace: "nowrap" }}>MİLYON €</div></Cam>
  </Sahne>;
};
/* 7. Galatasaray ne diyor */
const Yonetim: React.FC = () => {
  const t = useT(), u = t - 28.35;
  return <Sahne a={28.35} bg={2} lx={760} ly={620}>
    <Kat s="selam" ax={560} ay={0} x={540} y={250 - u * 6} k={0.92 + u * 0.01} f={GOLGE} /><Alt />
    <Et a={28.6} c={30.1} y={1070}>PEKİ</Et><Satir a={28.8} c={30.1} y={1290}>GALATASARAY</Satir><Satir a={29.36} c={30.1} y={1510} renk={LIME} m={190}>NE DİYOR?</Satir>
    <Et a={30.2} c={31.65} y={1070}>ŞU AN</Et><Satir a={30.45} c={31.65} y={1290}>RESMİ TEKLİF</Satir><Satir a={31.05} c={31.65} y={1510} renk={LIME} m={270}>YOK</Satir>
    <Et a={31.75} y={1070}>İDDİA · YÖNETİMİN TAVRI</Et><Satir a={32.7} y={1290}>DEVRE ARASINDA</Satir><Satir a={33.4} y={1510} renk={LIME}>SATMAK İSTEMİYOR</Satir>
  </Sahne>;
};
const Final: React.FC = () => {
  const t = useT(), u = t - 34.5, son = ip(t, 36.4, 36.75, 0, 1, E.io), metin = "Bence ", tus = Math.floor(Math.max(0, (t - 36.85) / 0.08)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><Sahne a={34.5}>
    <Kat s="onden" ax={735} ay={0} x={540} y={270 - u * 8} k={0.88 + u * 0.012} f={GOLGE} /><Alt />
    <Et a={34.7} y={955}>BARIŞ ALPER</Et><Satir a={35.04} y={1190} m={210}>40 MİLYONA</Satir><Satir a={35.58} y={1385} renk={LIME} m={215}>SATILMALI MI?</Satir>
  </Sahne>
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
const SON_YAZI = 36.45;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < Math.min((SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04, p[p.length - 1].e + 0.45));
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.12, 0, 1), h = p.map((k) => k.w).join(" ").length;
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1588, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Dar", fontSize: h > 24 ? 62 : 72, lineHeight: 1.3, color: t >= k.s - 0.03 && t < k.e + 0.1 ? LIME : "white", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95), 0 0 6px rgba(0,0,0,.9)" }}>{k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr").replace("CRİSTİANO", "CRISTIANO").replace("LİGA", "LIGA").replace("DEPORTİVO", "DEPORTIVO")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
export const Baris: React.FC<{ ses?: boolean }> = ({ ses = true }) => {
  const f = useCurrentFrame(), t = f / FPS;
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Gec a={0} b={4.8}><Kanca /></Gec><Gec a={4.2} b={8.95}><Talip /></Gec><Gec a={8.35} b={14.65} yon={-1}><Menajer /></Gec><Gec a={14.05} b={19.5}><Surpriz /></Gec><Gec a={18.9} b={23.4} yon={-1}><Keci /></Gec>
    <Gec a={22.8} b={28.95}><Hesap /></Gec><Gec a={28.35} b={35.1} yon={-1}><Yonetim /></Gec><Gec a={34.5} b={99}><Final /></Gec>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 90% 72% at 50% 46%, transparent 58%, rgba(0,0,0,.4) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${s("gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.13 }} />
    <Altyazi />
    <div style={{ position: "absolute", left: 0, bottom: 0, height: 8, width: `${(t / SURE) * 100}%`, background: LIME, boxShadow: "0 0 18px rgba(200,255,0,.7)" }} />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 70, left: 60, width: 100 }} />
    {ses && <Audio src={s("miks.wav")} />}
  </AbsoluteFill>);
};
export const BarisComposition = () => <Composition id="Baris" component={Baris} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
