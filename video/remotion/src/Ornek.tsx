// ÖRNEK: arda-ronaldo-rekor, "Neon Gece" tasarım dili (kullanıcı onayı bekliyor, kalıcı değil)
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./ornek_kelimeler.json";
import OLCU from "./ornek_olcu.json";
import HARF from "./ornek_harf.json";

const EXT = "U+0100-02BA", LAT = "U+0000-00FF,U+2000-206F,U+20AC";
for (const [f, n] of [["Dar", "dar"], ["Genis", "genis"]]) { loadFont({ family: f, url: staticFile(`ornek/${n}-latin.ttf`), unicodeRange: LAT }); loadFont({ family: f, url: staticFile(`ornek/${n}-latin-ext.ttf`), unicodeRange: EXT }); }

const FPS = 60, SURE = 45.2, W = 1080, H = 1920;
const LIME = "#C8FF00", ZEMIN = "#040906";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const s = (p: string) => staticFile(`ornek/${p}`);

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
const Sahne: React.FC<{ a: number; bg?: 1 | 2; logo?: boolean; lx?: number; ly?: number; isik?: number; children?: React.ReactNode }> = ({ a, bg = 1, logo = true, lx = 800, ly = 560, isik = 1, children }) => {
  const t = useT(), u = t - a;
  return <AbsoluteFill style={{ background: ZEMIN }}><Fon s={`bg${bg}`} k={1.12 + u * 0.012} f={`brightness(${1.75 * isik})`} x={-u * 5} /><AbsoluteFill style={{ background: `radial-gradient(60% 34% at 50% 32%, rgba(120,255,120,${0.2 * isik}), transparent)` }} />
    {logo && <Logo ad="real-madrid" x={lx + u * 6} y={ly - u * 4} h={860} r={-7 + u * 0.4} o={0.6 * isik} f="blur(8px)" />}<Duman y={500} o={0.13 * isik} renk="#8CFFA0" hiz={60} />{children}</AbsoluteFill>;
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

/* 1. kanca: kapak canlanır */
const Kanca: React.FC = () => {
  const t = useT(), w = Math.round(ip(t, 2.76, 3.95, 0, 17, E.yum)), r = ip(t, 0.95, 1.5, 0, 1), d = ip(t, 3.95, 4.3, 0, 1);
  return <Sahne a={0}>
    {r > 0 && <Kat s="ronaldo" ax={755} ay={0} x={790 + (1 - r) * 420 + d * 40} y={320 - t * 3} k={0.58} f={`grayscale(1) brightness(${0.62 - 0.3 * d}) blur(${1 + d * 3}px)`} o={r} />}
    <Kat s="parmak" ax={527} ay={0} x={432 - 102 * r + d * 40} y={300 - t * 6} k={0.75 + t * 0.012} f={GOLGE} /><Alt />
    <Et a={-1} y={1030}>REAL MADRID REKORU</Et><Satir a={-1} c={2.6} y={1290}>ARDA GÜLER</Satir><Satir a={-1} c={2.6} y={1510} renk={LIME}>RONALDO'YU GEÇTİ</Satir>
    {t > 2.8 && <><Satir a={2.8} y={1290}>SADECE</Satir><Satir a={2.95} y={1510} renk={LIME} m={262}>{`${w} HAFTADA`}</Satir></>}
  </Sahne>;
};
/* 2. sana bakar */
const Rakam: React.FC = () => {
  const t = useT(), u = t - 4.62, k = Math.floor(t * 18);
  return <Sahne a={4.62} bg={2} logo={false}>
    {[0, 1].map((i) => <Orta key={i} x={i ? 800 : 280} y={560 - ((t * 1500 + i * 400) % 260) + 130} b={980} renk={LIME} o={0.2} style={{ filter: "blur(5px)" }}>{Math.floor(rnd(k + i * 9) * 10)}</Orta>)}
    <Kat s="isaret" ax={665} ay={0} x={560} y={250 - u * 10} k={0.86 + u * 0.05} f={GOLGE} /><Alt />
    <Et a={4.76} y={1120}>BU RAKAMA</Et><Satir a={5.2} y={1500} renk={LIME} m={300}>İNANMAYACAKSIN</Satir>
  </Sahne>;
};
/* 3. skor */
const Skor: React.FC = () => {
  const t = useT(), g = ip(t, 6.5, 7.1, 0, 1), n = Math.min(3, Math.max(0, Math.floor((t - 8.95) / 0.16) + 1)), v = Math.exp(-Math.max(0, t - 9.27) * 6) * (t > 9.27 ? 1 : 0), kz = ip(t, 9.44, 9.9, 0, 1);
  return <Sahne a={6.3} logo={false}>
    <Logo ad="real-madrid" x={540} y={560 - (t - 6.3) * 8} h={700 * (0.94 + 0.06 * g)} o={g} f="drop-shadow(0 40px 70px rgba(0,0,0,.6))" /><Alt g={0.7} />
    <Et a={6.5} y={1025}>LA LIGA · 17. HAFTA</Et>
    <Cam x={60} y={1080} w={960} h={410} p={ip(t, 6.7, 7.3, 0, 1)} vurgu={kz > 0.4}>
      <div style={{ position: "absolute", left: 50, right: 50, top: 204, height: 2, background: "rgba(255,255,255,.2)" }} />
      <div style={{ position: "absolute", left: 50, top: 60, fontFamily: "Dar", fontSize: 116, lineHeight: 1, color: `rgba(255,255,255,${1 - kz * 0.45})`, opacity: ip(t, 7.6, 7.9, 0, 1) }}>DEPORTIVO</div><div style={{ position: "absolute", left: 50, top: 256, fontFamily: "Dar", fontSize: 116, lineHeight: 1, color: "white" }}>REAL MADRID</div>
      <Orta x={850} y={112} b={170} renk="rgba(255,255,255,.55)" o={t > 8.9 ? 1 : 0.25}>0</Orta><Orta x={850} y={308} b={190} renk={LIME} k={1 + v * 0.25} o={n ? 1 : 0.25} style={{ textShadow: `0 0 ${60 * v + 20}px rgba(200,255,0,.5)` }}>{n}</Orta></Cam>
  </Sahne>;
};
/* 4. Mbappé 2 gol, pas Arda'dan */
const Pas: React.FC = () => {
  const t = useT(), u = t - 10.25, z = ip(t, 12.5, 13.6, 0, 1, E.io);
  return <Sahne a={10.25} bg={2}>
    <Kat s="sarilma" ax={840 + 438 * z} ay={330} x={500 + 60 * z} y={600 - u * 4} k={0.94 + z * 0.24 + u * 0.01} f={GOLGE} /><Alt />
    <Et a={10.45} c={12.45} y={1045}>DOĞUM GÜNÜNDE</Et><Satir a={10.4} c={12.45} y={1310}>MBAPPÉ</Satir><Satir a={11.6} c={12.45} y={1510} renk={LIME}>2 GOL</Satir>
    <Et a={12.65} y={1035}>65. DAKİKA · 2. GOL</Et><Satir a={13.05} y={1300}>ASİST</Satir><Satir a={13.55} y={1510} renk={LIME}>ARDA GÜLER</Satir>
  </Sahne>;
};
/* 5. ışık söner, yanar */
const Asil: React.FC = () => {
  const t = useT(), u = t - 14.4, i = ip(t, 14.8, 15.6, 0, 1, E.yum), s0 = ip(t, 14.6, 16.2, -40, 140, E.lin);
  return <Sahne a={14.4} isik={0.25 + 0.5 * i}>
    <Kat s="portre" ax={564} ay={0} x={540} y={260 - u * 8} k={1.02 + u * 0.03} f={`brightness(${0.1 + 0.95 * i}) contrast(1.05) drop-shadow(0 0 2px rgba(200,255,0,.8)) drop-shadow(0 0 26px rgba(200,255,0,.35))`} />
    <AbsoluteFill style={{ background: `linear-gradient(105deg, transparent ${s0 - 16}%, rgba(220,255,190,.2) ${s0}%, transparent ${s0 + 16}%)`, mixBlendMode: "screen" }} /><Alt />
    <Satir a={14.78} y={1300}>ASIL HİKÂYE</Satir><Satir a={15.5} y={1505} renk={LIME}>BAŞKA</Satir>
  </Sahne>;
};
/* 6. 21 net gol fırsatı: rakam Arda'nın arkasında yükselir */
const Yirmi: React.FC = () => {
  const t = useT(), u = t - 16.2, n = Math.round(ip(t, 16.9, 18.1, 0, 21, E.yum)), v = t > 18.1 ? Math.exp(-(t - 18.1) * 5) : 0;
  return <Sahne a={16.2} bg={2} logo={false}>
    <Orta x={540} y={560} b={1000} renk={LIME} k={1 + v * 0.06} style={{ letterSpacing: "-.03em", textShadow: `0 0 ${80 + v * 120}px rgba(200,255,0,.45)` }}>{n}</Orta>
    <Kat s="bakis" ax={595} ay={0} x={540} y={520 - u * 9} k={0.8 + u * 0.012} f={GOLGE} /><Alt />
    <Et a={16.45} y={1095}>LA LIGA 2026-27</Et><Satir a={18.2} y={1320} m={230}>NET GOL FIRSATI</Satir>
    <div style={{ position: "absolute", left: 60, top: 1420, width: 960, display: "flex", gap: 10 }}>{Array.from({ length: 21 }, (_, i) => <div key={i} style={{ flex: 1, height: 58, borderRadius: 8, background: i < n ? LIME : "rgba(255,255,255,.14)", boxShadow: i < n ? "0 0 22px rgba(200,255,0,.35)" : undefined, transform: `scaleY(${i < n ? 1 : 0.55})` }} />)}</div>
  </Sahne>;
};
/* 7. yüzyıl: sezonlar akar, 2026-27'de durur */
const Yuzyil: React.FC = () => {
  const t = useT(), u = t - 19.75, p = ip(t, 20.0, 22.7, 0, 26, E.yum), ulas = ip(t, 23.1, 23.6, 0, 1);
  return <Sahne a={19.75}>
    <div style={{ position: "absolute", left: 70, top: 0, bottom: 0, width: 420, WebkitMaskImage: "linear-gradient(180deg, transparent 8%, black 24%, black 42%, transparent 56%)" }}>{Array.from({ length: 27 }, (_, i) => { const y = 650 + (i - p) * 132, a = i === 26, s = Math.abs(i - p) < 0.5; return y < -80 || y > 1300 ? null : <div key={i} style={{ position: "absolute", left: 0, top: y - 60, fontFamily: "Dar", fontSize: a ? 116 : 96, lineHeight: "120px", color: a ? LIME : s ? "white" : "rgba(255,255,255,.34)", whiteSpace: "nowrap", transformOrigin: "0 50%", transform: `scale(${s ? 1.12 : 1})` }}>{`${2000 + i}-${String((i + 1) % 100).padStart(2, "0")}`}</div>; })}</div>
    <Kat s="parmak" ax={527} ay={0} x={850} y={330 - u * 6} k={0.82 + u * 0.01} f={GOLGE} /><Alt />
    <Et a={20.05} y={1025}>BU YÜZYILDA</Et><Satir a={20.64} c={22.9} y={1290}>HİÇBİR</Satir><Satir a={21.08} c={22.9} y={1510} renk={LIME}>REAL MADRIDLİ</Satir>
    {t > 23 && <><Satir a={23.16} y={1290}>BU SAYIYA</Satir><Satir a={23.62} y={1510} renk={LIME}>ULAŞAMADI</Satir></>}<div style={{ opacity: ulas }} />
  </Sahne>;
};
/* 8-9. önceki zirve: siluet, sonra ışık */
const Zirve: React.FC = () => {
  const t = useT(), u = t - 24.5, i = ip(t, 26.1, 26.5, 0, 1), y2 = ip(t, 27.3, 27.9, 0, 1, E.io), v = t > 28.92 ? Math.exp(-(t - 28.92) * 5) : 0;
  return <Sahne a={24.5} bg={2} isik={0.3 + 0.7 * i} lx={820}>
    {t > 28.8 && <Orta x={540} y={560} b={1000} renk="white" o={ip(t, 28.86, 29.0, 0, 0.95)} k={1 + v * 0.07} style={{ letterSpacing: "-.03em", textShadow: "0 0 90px rgba(255,255,255,.3)" }}>20</Orta>}
    <Kat s="ronaldo" ax={755} ay={0} x={540} y={(t > 28.8 ? 520 * ip(t, 28.8, 29.1, 0.5, 1, E.io) + 0 : 260) - u * 5} k={0.76 + u * 0.008} f={`brightness(${0.03 + 1.12 * i}) drop-shadow(0 0 2px rgba(200,255,0,${0.8 * (1 - i)})) drop-shadow(0 0 28px rgba(200,255,0,${0.4 * (1 - i)}))`} /><Alt />
    <Satir a={24.7} c={25.95} y={1300}>ÖNCEKİ ZİRVE</Satir><Satir a={25.28} c={25.95} y={1505} renk={LIME}>KİMDEYDİ?</Satir>
    {t > 26 && <><Satir a={26.16} c={27.2} y={1290}>CRISTIANO</Satir><Satir a={26.6} c={27.2} y={1510} renk={LIME} m={262}>RONALDO</Satir></>}
    {y2 > 0 && <><Et a={27.4} y={1045}>RONALDO'NUN EN İYİSİ</Et><Satir a={27.45} y={1310}>2010-11</Satir><Satir a={28.9} y={1510} renk={LIME}>20 FIRSAT</Satir></>}
  </Sahne>;
};
/* 10. haftalar: 38 kutuya karşı 17 kutu */
const Hafta: React.FC = () => {
  const t = useT(), r = Math.round(ip(t, 30.3, 31.4, 0, 38, E.lin)), a = Math.round(ip(t, 32.75, 33.45, 0, 17, E.lin)), ar = ip(t, 31.95, 32.5, 0, 1), y = t > 33.5 ? Math.exp(-(t - 33.5) * 5) : 0;
  const kart = (x: number, n: number, top: number, renk: string, ad: string, sayi: number, p: number, vur: boolean) => <Cam x={x} y={700} w={465} h={790} p={p} vurgu={vur}>
    <div style={{ position: "absolute", left: 36, top: 34, fontFamily: "Dar", fontSize: 82, lineHeight: 1, color: "white" }}>{ad}</div><div style={{ position: "absolute", left: 36, top: 126, fontFamily: "Genis", fontSize: 27, letterSpacing: ".04em", color: "rgba(255,255,255,.65)" }}>{`${sayi} NET GOL FIRSATI`}</div>
    <div style={{ position: "absolute", left: 36, top: 196, width: 393, display: "grid", gridTemplateColumns: "repeat(7,1fr)", gap: 10 }}>{Array.from({ length: 38 }, (_, i) => <div key={i} style={{ height: 47, borderRadius: 9, background: i < n ? renk : "rgba(255,255,255,.08)", boxShadow: i < n && vur ? "0 0 18px rgba(200,255,0,.4)" : undefined }} />)}</div>
    <div style={{ position: "absolute", left: 34, bottom: 24, display: "flex", alignItems: "baseline", gap: 16 }}><span style={{ fontFamily: "Dar", fontSize: 168, lineHeight: 1, color: renk, display: "inline-block", transform: `scale(${vur ? 1 + y * 0.12 : 1})`, transformOrigin: "0 100%" }}>{n}</span><span style={{ fontFamily: "Genis", fontSize: 40, color: "white" }}>HAFTA</span></div></Cam>;
  return <Sahne a={29.55} logo={false}>
    <Kat s="ronaldo" ax={755} ay={0} x={300} y={170} k={0.5} f={`grayscale(${ar}) brightness(${0.95 - ar * 0.35})`} /><Kat s="bakis" ax={595} ay={0} x={790} y={200 - ar * 20} k={0.62} f={`brightness(${0.03 + ar}) drop-shadow(0 0 2px rgba(200,255,0,${0.8 * (1 - ar)})) drop-shadow(0 0 24px rgba(200,255,0,${0.35 * (1 - ar)}))`} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,9,6,.5) 0%, rgba(4,9,6,0) 12%, rgba(4,9,6,0) 26%, rgba(4,9,6,.9) 48%, #040906 100%)" }} />
    {kart(60, r, 0, "#E9EFE6", "RONALDO", 20, ip(t, 29.7, 30.3, 0, 1), false)}{kart(555, a, 0, LIME, "ARDA", 21, ip(t, 29.85, 30.45, 0, 1) * (0.55 + 0.45 * ar), ar > 0.3)}
  </Sahne>;
};
/* 11-12. sezon karnesi, asist > 2 x gol */
const Karne: React.FC = () => {
  const t = useT(), u = t - 34.2, z = ip(t, 37.4, 37.72, 0, 1, E.io);
  const st = (x: number, a: number, n: number, yz: string, v: boolean) => { const p = ip(t, a - 0.1, a + 0.45, 0, 1); return <Cam x={x} y={1120} w={305} h={370} p={p * (1 - z)} vurgu={v}><Orta x={150} y={150} b={230} renk={v ? LIME : "white"}>{Math.round(n * ip(t, a - 0.05, a + 0.4, 0, 1))}</Orta><Orta x={150} y={300} b={46} aile="Genis">{yz}</Orta></Cam>; };
  const dizi = (n: number, y: number, a: number, renk: string, yz: string, dolu: boolean) => <><Orta x={0} y={y - 62} b={36} aile="Genis" o={ip(t, a, a + 0.3, 0, 1)} style={{ left: 60, transform: "translate(0,-50%)", letterSpacing: ".04em" }}>{yz}</Orta><div style={{ position: "absolute", left: 60, top: y - 28, display: "flex", gap: 13 }}>{Array.from({ length: 13 }, (_, i) => { const p = yay(t, a + i * 0.045, 18, 0.7); return <div key={i} style={{ width: 61.8, height: 92, borderRadius: 12, transform: `scale(${i < n ? p : Math.min(1, p) * 0.9})`, background: i < n ? renk : "rgba(255,255,255,.07)", boxShadow: i < n && dolu ? "0 0 22px rgba(200,255,0,.4)" : undefined }} />; })}</div></>;
  return <Sahne a={34.2} bg={2}>
    <Kat s="isaret" ax={665} ay={0} x={540} y={250 - u * 5} k={0.84 + u * 0.012} f={GOLGE} /><Alt g={1 + z * 0.1} />
    {z < 1 && <div style={{ opacity: 1 - z }}><Et a={34.4} y={1060}>BU SEZON · TÜM MAÇLAR</Et></div>}{st(60, 34.9, 22, "MAÇ", false)}{st(387, 35.8, 6, "GOL", false)}{st(714, 36.5, 13, "ASİST", true)}
    {t > 37.5 && <>{dizi(6, 1150, 37.72, "#E9EFE6", "6 GOL", false)}{dizi(13, 1330, 38.3, LIME, "13 ASİST", true)}<Satir a={38.88} y={1535} m={150} renk="white">İKİ KATINDAN FAZLA</Satir></>}
  </Sahne>;
};
const Final: React.FC = () => {
  const t = useT(), u = t - 40.3, son = ip(t, 43.15, 43.5, 0, 1, E.io), metin = "Bence 30", tus = Math.floor(Math.max(0, (t - 43.6) / 0.08)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><Sahne a={40.3}>
    <Orta x={250} y={470} b={430} renk="white" o={ip(t, 41.1, 41.5, 0, 0.95)}>21</Orta><svg width={W} height={H} style={{ position: "absolute" }}><path d="M250 730 L250 1010" stroke={LIME} strokeWidth={0} /></svg><Orta x={830} y={480} b={560} renk={LIME} o={ip(t, 41.9, 42.2, 0, 1)} k={1 + 0.04 * Math.sin(t * 7)} style={{ textShadow: "0 0 90px rgba(200,255,0,.55)" }}>?</Orta>
    <Kat s="bakis" ax={595} ay={0} x={540} y={420 - u * 7} k={0.86 + u * 0.012} f={GOLGE} /><Alt />
    <Et a={40.8} y={950}>SEZON SONUNDA</Et><Satir a={41.9} y={1190} m={210}>BU REKOR</Satir><Satir a={42.26} y={1375} renk={LIME} m={210}>KAÇA ÇIKAR?</Satir>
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
const SON_YAZI = 43.2;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < Math.min((SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04, p[p.length - 1].e + 0.45));
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.12, 0, 1), h = p.map((k) => k.w).join(" ").length;
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1588, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Dar", fontSize: h > 24 ? 62 : 72, lineHeight: 1.3, color: t >= k.s - 0.03 && t < k.e + 0.1 ? LIME : "white", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95), 0 0 6px rgba(0,0,0,.9)" }}>{k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr").replace("CRİSTİANO", "CRISTIANO").replace("LİGA", "LIGA").replace("DEPORTİVO", "DEPORTIVO")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
export const Ornek: React.FC<{ ses?: boolean }> = ({ ses = true }) => {
  const f = useCurrentFrame(), t = f / FPS;
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Gec a={0} b={5.2}><Kanca /></Gec><Gec a={4.62} b={6.9}><Rakam /></Gec><Gec a={6.3} b={10.8} yon={-1}><Skor /></Gec><Gec a={10.25} b={14.95}><Pas /></Gec><Gec a={14.4} b={16.8} yon={-1}><Asil /></Gec>
    <Gec a={16.2} b={20.3}><Yirmi /></Gec><Gec a={19.75} b={25.1} yon={-1}><Yuzyil /></Gec><Gec a={24.5} b={30.1}><Zirve /></Gec><Gec a={29.55} b={34.75} yon={-1}><Hafta /></Gec><Gec a={34.2} b={40.85}><Karne /></Gec><Gec a={40.3} b={99} yon={-1}><Final /></Gec>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 90% 72% at 50% 46%, transparent 58%, rgba(0,0,0,.4) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${s("gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.13 }} />
    <Altyazi />
    <div style={{ position: "absolute", left: 0, bottom: 0, height: 8, width: `${(t / SURE) * 100}%`, background: LIME, boxShadow: "0 0 18px rgba(200,255,0,.7)" }} />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 70, left: 60, width: 100 }} />
    {ses && <Audio src={s("miks.wav")} />}
  </AbsoluteFill>);
};
export const OrnekComposition = () => <Composition id="Ornek" component={Ornek} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
