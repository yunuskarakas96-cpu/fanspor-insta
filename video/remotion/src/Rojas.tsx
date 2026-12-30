// Rojas 1989: kendini kesen kaleci. "Neon Gece" tasarım dili, gerçek maç görüntüsü + maçın fotoğrafları
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./rojas_kelimeler.json";
import OLCU from "./rojas_olcu.json";
import HARF from "./ornek_harf.json";

const EXT = "U+0100-02BA", LAT = "U+0000-00FF,U+2000-206F,U+20AC";
for (const [f, n] of [["Dar", "dar"], ["Genis", "genis"]]) { loadFont({ family: f, url: staticFile(`rojas/${n}-latin.ttf`), unicodeRange: LAT }); loadFont({ family: f, url: staticFile(`rojas/${n}-latin-ext.ttf`), unicodeRange: EXT }); }

const FPS = 60, SURE = 73.4, W = 1080, H = 1920;
const LIME = "#C8FF00", ZEMIN = "#040906";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const s = (p: string) => staticFile(`rojas/${p}`);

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
const Sahne: React.FC<{ a: number; bg?: 1 | 2; logo?: boolean; ad?: string; lx?: number; ly?: number; isik?: number; children?: React.ReactNode }> = ({ a, bg = 1, logo = true, ad = "sao-paulo", lx = 800, ly = 560, isik = 1, children }) => {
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

/* ---------- maç görüntüsü ve fotoğraf paneli (üst 1240 px, altı zemine erir) ---------- */
const ERI = "linear-gradient(180deg, #000 74%, transparent 99%)";
const ADET = { yuz: 86, duman: 142, itiraf: 126, gol: 58, sevinc: 63, oyun: 54, arkadas: 66, grup: 66, bekle: 78, mesale: 84, foto: 60, yara: 102, hakem: 132, sira: 99, sili: 99, stad: 66 };
const Klip: React.FC<{ ad: keyof typeof ADET; a: number; b?: number; hiz?: number; k?: number; org?: string; f?: string; st?: React.CSSProperties }> = ({ ad, a, b, hiz = 1, k = 1, org = "50% 50%", f, st }) => {
  const t = useT(), n = ADET[ad], i = Math.max(0, Math.min(n - 1, Math.floor((t - a) * 30 * (b ? n / 30 / (b - a) : hiz) + 1e-4)));
  return <div style={{ position: "absolute", left: 0, top: 0, width: W, height: 1240, overflow: "hidden", WebkitMaskImage: ERI, ...st }}><Img src={s(`${ad}/${String(i).padStart(3, "0")}.jpg`)} style={{ width: W, height: 1240, transform: `scale(${k})`, transformOrigin: org, filter: f }} /></div>;
};
// fotoğraf: (ax, ay) noktası panelde (x, y)'ye oturur
const FB = { f1: [1760, 1144], f2: [1760, 1172], f3: [1760, 1260] };
const Pan: React.FC<{ ad: keyof typeof FB; ax: number; ay: number; x: number; y: number; k: number; f?: string; mask?: boolean; children?: React.ReactNode }> = ({ ad, ax, ay, x, y, k, f, mask = true, children }) => (
  <div style={{ position: "absolute", left: 0, top: 0, width: W, height: 1240, overflow: "hidden", WebkitMaskImage: mask ? ERI : undefined }}><div style={{ position: "absolute", left: 0, top: 0, width: FB[ad][0], height: FB[ad][1], transformOrigin: `${ax}px ${ay}px`, transform: `translate(${x - ax}px, ${y - ay}px) scale(${k})` }}><Img src={s(`${ad}.jpg`)} style={{ position: "absolute", width: FB[ad][0], height: FB[ad][1], maxWidth: "none", filter: f }} />{children}</div></div>);
const Bayrak: React.FC<{ u: "br" | "cl"; x: number; y: number; w: number; r?: number }> = ({ u, x, y, w, r = 0 }) => <svg viewBox="0 0 150 100" width={w} height={(w * 2) / 3} style={{ position: "absolute", left: x - w / 2, top: y - w / 3, transform: `rotate(${r}deg)`, borderRadius: w * 0.06, filter: "drop-shadow(0 16px 30px rgba(0,0,0,.6))" }}>
  {u === "br" ? <><rect width={150} height={100} fill="#009739" /><path d="M75 10L138 50L75 90L12 50Z" fill="#FEDD00" /><circle cx={75} cy={50} r={22} fill="#012169" /><path d="M54 45Q76 40 95 58" stroke="white" strokeWidth={4} fill="none" /></> : <><rect width={150} height={50} fill="white" /><rect y={50} width={150} height={50} fill="#D52B1E" /><rect width={50} height={50} fill="#0039A6" /><path d="M25 10L28.800 21H40.500L31 28L34.500 39L25 32.300L15.500 39L19 28L9.500 21H21.200Z" fill="white" /></>}</svg>;
const Ust: React.FC = () => <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,9,6,.62) 0%, rgba(4,9,6,0) 14%, rgba(4,9,6,0) 44%, rgba(4,9,6,.55) 56%, rgba(4,9,6,.88) 66%, #040906 86%)" }} />;
const Jilet: React.FC<{ x: number; y: number; w: number; r?: number; o?: number }> = ({ x, y, w, r = 0, o = 1 }) => <svg viewBox="0 0 220 112" width={w} style={{ position: "absolute", left: x - w / 2, top: y - w * 0.255, transform: `rotate(${r}deg)`, opacity: o, filter: "drop-shadow(0 0 26px rgba(200,255,0,.75)) drop-shadow(0 14px 22px rgba(0,0,0,.6))" }}>
  <defs><linearGradient id="cel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#F7FAF8" /><stop offset=".45" stopColor="#9AA6A1" /><stop offset=".6" stopColor="#EEF4F0" /><stop offset="1" stopColor="#7C8984" /></linearGradient></defs>
  <path fillRule="evenodd" d="M14 4H206V20H216V92H206V108H14V92H4V20H14Z M40 50V62H62C66 74 84 74 88 62H98C102 76 118 76 122 62H132C136 74 154 74 158 62H180V50H158C154 38 136 38 132 50H122C118 36 102 36 98 50H88C84 38 66 38 62 50Z" fill="url(#cel)" stroke={LIME} strokeWidth={2.5} /><path d="M14 12H206M14 100H206" stroke="white" strokeWidth={2} opacity={0.8} /></svg>;

/* 1. kanca: jilet ekranı keser, iki yarı açılır */
const Kanca: React.FC = () => {
  const t = useT(), c = ip(t, 3.1, 3.3, 0, 1, E.lin), ac = ip(t, 3.3, 3.55, 0, 1) * 26, son = ip(t, 4.05, 4.5, 0, 1, E.io), d = ac + son * 1300;
  const A = [-40, 760], B = [1120, 330], yuz = <Klip ad="yuz" a={0} b={4.6} k={1.1 + t * 0.03 + 0.06 * Math.exp(-Math.abs(t - 3.2) * 9)} org="50% 35%" />;
  return <Sahne a={0} logo={false}>
    {t > 4 && <Klip ad="stad" a={4} b={7.2} k={1.25 - 0.05 * ip(t, 4, 7, 0, 1, E.lin)} f="brightness(1.25)" />}
    {son < 1 && <><div style={{ position: "absolute", inset: 0, clipPath: `polygon(-200px -200px, 1300px -200px, 1300px 263px, -200px 819px)`, transform: `translate(${-d * 0.35}px, ${-d}px)` }}>{yuz}</div>
      <div style={{ position: "absolute", inset: 0, clipPath: `polygon(-200px 819px, 1300px 263px, 1300px 2100px, -200px 2100px)`, transform: `translate(${d * 0.35}px, ${d}px)` }}>{yuz}</div></>}
    {t > 3.08 && t < 4.3 && <svg width={W} height={H} style={{ position: "absolute", opacity: 1 - ip(t, 3.75, 4.2, 0, 1, E.lin), filter: `drop-shadow(0 0 24px ${LIME})` }}><line x1={A[0]} y1={A[1]} x2={A[0] + (B[0] - A[0]) * c} y2={A[1] + (B[1] - A[1]) * c} stroke={LIME} strokeWidth={10} /></svg>}
    {t > 3.05 && t < 3.42 && <Jilet x={A[0] + (B[0] - A[0]) * c} y={A[1] + (B[1] - A[1]) * c} w={300} r={-20} o={1 - ip(t, 3.32, 3.42, 0, 1, E.lin)} />}
    <Ust />
    <Et a={-1} c={2.25} y={1045}>ŞİLİ'NİN KALECİSİ ROJAS</Et><Satir a={-1} c={2.25} y={1295} m={196}>140 BİN KİŞİNİN</Satir><Satir a={-1} c={2.25} y={1510} m={190} renk={LIME}>ÖNÜNDE</Satir>
    <Et a={2.4} c={4.3} y={1045}>BU KALECİ</Et><Satir a={2.4} c={4.3} y={1295} m={196}>KENDİ YÜZÜNÜ</Satir><Satir a={3.12} c={4.3} y={1510} m={190} renk={LIME}>JİLETLE KESTİ</Satir>
    <Et a={4.55} y={1045}>SEBEBİ</Et><Satir a={4.7} y={1295} m={196}>DÜNYA KUPASINA</Satir><Satir a={5.76} y={1510} m={190} renk={LIME}>GİDEBİLMEK</Satir>
  </Sahne>;
};
/* 2. yer ve zaman */
const Yer: React.FC = () => { const t = useT(); return <Sahne a={6.7} logo={false}><Klip ad="sira" a={6.7} b={10.4} k={1.08} /><Ust /><Et a={7.0} y={1045}>3 EYLÜL · BREZİLYA - ŞİLİ</Et><Satir a={7.24} y={1295} m={196}>1989</Satir><Satir a={8.72} y={1510} m={190} renk={LIME}>MARACANÃ STADI</Satir></Sahne>; };
/* 3. şart */
const Sart: React.FC = () => { const t = useT(), g = yay(t, 10.05, 14, 0.7), g2 = yay(t, 10.45, 14, 0.7); return <Sahne a={9.8} logo={false}><Klip ad="sili" a={9.8} b={13.5} k={1.05} /><Ust />
  <div style={{ transform: `scale(${Math.min(1.1, g)})`, transformOrigin: "175px 890px", position: "absolute", inset: 0 }}><Bayrak u="cl" x={175} y={890} w={210} /></div>{g2 > 0 && <><div style={{ transform: `scale(${g2})`, transformOrigin: "475px 890px", position: "absolute", inset: 0 }}><Bayrak u="br" x={475} y={890} w={210} /></div><Orta x={325} y={892} b={70} o={Math.min(1, g2)}>-</Orta></>}
  <Et a={10.05} c={11.75} y={1045}>ELEMELERİN SON MAÇI</Et><Et a={11.9} y={1045}>BAŞKA YOLU YOK</Et><Satir a={10.1} c={11.75} y={1295} m={196}>ŞİLİ'NİN YENMESİ</Satir><Satir a={11.3} c={11.75} y={1510} m={190} renk={LIME}>LAZIM</Satir><Satir a={11.88} y={1295} m={196}>YOKSA</Satir><Satir a={12.28} y={1510} m={190} renk={LIME}>ELENİYORLAR</Satir></Sahne>; };
/* 4. gol ve skor */
const Skor: React.FC<{ a: number; g?: number }> = ({ a, g = 0 }) => { const t = useT(), p = ip(t, a, a + 0.45, 0, 1), v = yay(t, g, 16, 0.55), say = t >= g ? 1 : 0; return p <= 0 ? null : <div style={{ position: "absolute", left: 210, top: 190 - (1 - p) * 120, width: 660, height: 150, opacity: p, borderRadius: 30, background: "rgba(5,14,8,.86)", border: `2px solid rgba(200,255,0,.55)`, boxShadow: "0 30px 70px rgba(0,0,0,.55)" }}><Bayrak u="br" x={105} y={73} w={130} /><Bayrak u="cl" x={552} y={73} w={130} /><Orta x={328} y={76} b={126}><span style={{ display: "inline-block", color: say ? LIME : "white", transform: `scale(${say ? 1.7 - 0.7 * v : 1})` }}>{say}</span><span style={{ margin: "0 22px" }}>-</span>0</Orta></div>; };
const Gol: React.FC = () => { const t = useT(), v = t > 15.0 ? Math.exp(-(t - 15.0) * 5) : 0; return <Sahne a={12.95} logo={false}>{t < 15.3 ? <Klip ad="gol" a={13.1} b={15.3} k={1.06 + v * 0.04} /> : <Klip ad="sevinc" a={15.3} b={17.9} k={1.12 - 0.04 * ip(t, 15.3, 17.6, 0, 1)} />}<Ust /><Skor a={13.4} g={15.05} />
  <Et a={13.3} y={1045}>İKİNCİ YARININ BAŞI</Et><Satir a={14.4} c={15.5} y={1295} m={196}>CARECA</Satir><Satir a={14.84} c={15.5} y={1510} m={190} renk={LIME}>GOLÜ ATIYOR</Satir><Satir a={15.64} y={1295} m={196}>BREZİLYA</Satir><Satir a={16.16} y={1510} m={190} renk={LIME}>1-0 ÖNDE</Satir></Sahne>; };
/* 5. meşale: kamera dumanın izini takip ederek iner */
const Mesale: React.FC = () => {
  const t = useT(), p = ip(t, 19.25, 20.55, 0, 1, Easing.bezier(0.55, 0, 0.6, 1)), q = ip(t, 20.35, 21.1, 0, 1, E.io), ax = 240 + 312 * Math.pow(p, 0.8) + q * 150, ay = 262 + 658 * p - q * 120, k = 2.3 - 1.0 * q, sar = t > 20.8 ? Math.exp(-(t - 20.8) * 6) * Math.sin(t * 70) * 14 : 0;
  return <Sahne a={17.38} logo={false}>{t < 19.22 ? <Klip ad="oyun" a={17.4} b={19.25} k={1.05} /> : <div style={{ transform: `translateY(${sar}px)` }}><Pan ad="f1" ax={ax} ay={ay} x={540} y={560 + q * 130} k={k} /></div>}<Ust />
    {t < 19.22 && <Orta x={540} y={330} b={330} renk={LIME} o={ip(t, 18.05, 18.2, 0, 1, E.lin)} k={1.5 - 0.5 * yay(t, 18.08, 18, 0.65)} style={{ textShadow: "0 14px 60px rgba(0,0,0,.85)" }}>67'</Orta>}
    <Et a={17.6} c={19.1} y={1045}>SKOR 1-0</Et><Satir a={17.6} c={19.1} y={1295} m={196}>DERKEN</Satir><Satir a={18.4} c={19.1} y={1510} m={190} renk={LIME}>67. DAKİKADA</Satir><Et a={19.3} y={1045}>TRİBÜNDEN SAHAYA</Et><Satir a={20.3} y={1295} m={196}>BİR MEŞALE</Satir><Satir a={20.8} y={1510} m={190} renk={LIME}>DÜŞÜYOR</Satir></Sahne>;
};
/* 6. duman dağılır */
const Duman2: React.FC = () => { const t = useT(), g = ip(t, 21.46, 21.95, 1, 0, E.lin); return <Sahne a={21.46} logo={false}><Klip ad="duman" a={21.5} b={26.5} k={1.32 - 0.24 * ip(t, 21.5, 22.6, 0, 1) + (t - 22.6) * 0.012} org="45% 62%" />
  <Duman y={-100} o={0.95 * g} renk="#E9F2FF" hiz={260} k={2} /><Duman y={300} o={0.9 * g} renk="#E9F2FF" hiz={-200} k={2} /><Ust /><Et a={21.7} c={24.95} y={1045}>DUMAN DAĞILIYOR</Et><Satir a={23.68} c={24.95} y={1295} m={196}>KALECİ ROJAS</Satir><Satir a={24.4} c={24.95} y={1510} m={190} renk={LIME}>YERDE</Satir><Et a={25.05} y={1045}>ROJAS</Et><Satir a={25.08} y={1295} m={196}>YÜZÜ KAN</Satir><Satir a={25.5} y={1510} m={190} renk={LIME}>İÇİNDE</Satir></Sahne>; };
/* 7. çıkış */
const Cikis: React.FC = () => { const t = useT(); return <Sahne a={26.05} logo={false}>{t < 28.05 ? <Klip ad="arkadas" a={26.1} b={28.1} k={1.05} /> : <Klip ad="grup" a={28.05} b={30.6} k={1.14 - 0.05 * ip(t, 28.05, 30.5, 0, 1)} />}<Ust /><Et a={26.3} c={28.0} y={1045}>TAKIM ARKADAŞLARI</Et><Satir a={27.04} c={28.0} y={1295} m={196}>TAŞIYIP</Satir><Satir a={27.36} c={28.0} y={1510} m={190} renk={LIME}>ÇIKARIYOR</Satir><Et a={28.15} y={1045}>MAÇ YARIDA KALIYOR</Et><Satir a={28.32} y={1295} m={196}>ŞİLİ BİR DAHA</Satir><Satir a={29.12} y={1510} m={190} renk={LIME}>SAHAYA DÖNMÜYOR</Satir></Sahne>; };
/* 8. Brezilya'nın kâbusu */
const Kabus: React.FC = () => { const t = useT(); return <Sahne a={30.05} logo={false}>{t < 34.36 ? <Klip ad="bekle" a={30.1} b={34.4} k={1.05 + (t - 30) * 0.02} f="saturate(.75) brightness(.95)" /> : <Klip ad="mesale" a={34.36} b={37.2} k={1.12 + (t - 34.3) * 0.03} org="60% 60%" />}<Ust />
  <Et a={30.5} c={32.1} y={1045}>DÜŞÜNSENİZE</Et><Satir a={31.2} c={32.1} y={1295} m={196}>BREZİLYA</Satir><Satir a={31.64} c={32.1} y={1510} m={190} renk={LIME}>TARİHİNDE</Satir><Et a={32.2} c={34.3} y={1045}>TARİHİNDE İLK KEZ</Et><Satir a={32.76} c={34.3} y={1295} m={196}>DÜNYA KUPASINI</Satir><Satir a={33.5} c={34.3} y={1510} m={190} renk={LIME}>KAÇIRABİLİR</Satir>
  <Et a={34.45} y={1045}>BİR TARAFTARIN ATTIĞI</Et><Satir a={35.5} y={1295} m={196}>MEŞALE</Satir><Satir a={36.2} y={1510} m={190} renk={LIME}>YÜZÜNDEN</Satir></Sahne>; };
/* 9. fotoğrafçı: vizör */
const Fotografci: React.FC = () => { const t = useT(), g = ip(t, 38.9, 39.75, 0, 1, E.io), n = 60 - g * 20; return <Sahne a={36.72} logo={false}>{t < 38.95 ? <Klip ad="foto" a={36.75} b={39.1} k={1.12} /> : <Pan ad="f1" ax={700} ay={760} x={540} y={720} k={1.75 - 0.4 * g} f={`blur(${(1 - g) * 9}px)`} />}<Ust />
  <svg width={W} height={1240} style={{ position: "absolute" }}>{[[1, 1, 0, 0], [-1, 1, 1, 0], [1, -1, 0, 1], [-1, -1, 1, 1]].map(([a, b, c, d], i) => { const x = c ? 940 + n - 60 : 140 - n + 60, y = d ? 960 : 210; return <path key={i} d={`M${x} ${y + b * 90}V${y}H${x + a * 90}`} fill="none" stroke="white" strokeWidth={8} opacity={0.95} />; })}<g transform="translate(540 585)" stroke={LIME} strokeWidth={6} fill="none"><path d={`M${-70 + g * 14} -50H${-90 + g * 14}V50H${-70 + g * 14}M${70 - g * 14} -50H${90 - g * 14}V50H${70 - g * 14}`} /></g>{Math.floor(t * 2) % 2 === 0 && <circle cx={885} cy={265} r={14} fill="#FF3B30" />}</svg>
  <Et a={36.9} c={38.85} y={1045}>AMA SAHA KENARINDA</Et><Satir a={37.84} c={38.85} y={1295} m={196}>BİR FOTOĞRAFÇI</Satir><Satir a={38.5} c={38.85} y={1510} m={190} renk={LIME}>VAR</Satir><Et a={38.95} y={1045}>RICARDO ALFIERI</Et><Satir a={39.3} y={1295} m={196}>TAM O ANI</Satir><Satir a={40.0} y={1510} m={190} renk={LIME}>ÇEKMİŞ</Satir></Sahne>; };
/* 10. kanıt: baskılar masaya düşer, sonra mesafe ölçülür */
const Kanit: React.FC = () => {
  const t = useT(), v = ip(t, 40.08, 40.5, 0, 1), o = ip(t, 42.05, 42.5, 0, 1, E.io), m = ip(t, 44.05, 44.6, 0, 1, E.io), zz = 1.3 + (t - 42) * 0.02 + 0.22 * ip(t, 43.9, 44.6, 0, 1, E.io);
  const Bas = (ad: keyof typeof FB, a: number, x: number, y: number, r: number, w = 820) => { const p = ip(t, a, a + 0.38, 0, 1), h = (w * FB[ad][1]) / FB[ad][0]; return p <= 0 ? null : <div style={{ position: "absolute", left: x - w / 2 - 20, top: y - h / 2 - 20, padding: 20, paddingBottom: 26, background: "#F4F4EE", boxShadow: `0 ${30 + 60 * (1 - p)}px ${60 + 60 * (1 - p)}px rgba(0,0,0,.65)`, transform: `translateY(${(1 - p) * -260}px) rotate(${r + (1 - p) * 9}deg) scale(${1 + (1 - p) * 0.55})`, opacity: Math.min(1, p * 4) }}><Img src={s(`${ad}.jpg`)} style={{ width: w, height: h, display: "block" }} /></div>; };
  return <Sahne a={40.08} bg={2} logo={false}>
    <div style={{ position: "absolute", inset: 0, transform: `scale(${1 + (t - 40) * 0.012 + o * 0.5})`, opacity: 1 - o }}>{Bas("f1", 39.9, 520, 400, -5)}{Bas("f2", 40.8, 590, 640, 4)}{Bas("f3", 41.44, 500, 860, -3, 780)}</div>
    {o > 0 && <div style={{ opacity: o }}><Pan ad="f1" ax={700} ay={800} x={540} y={760} k={zz}>
      {m > 0 && <svg width={1760} height={1144} style={{ position: "absolute", filter: `drop-shadow(0 0 12px ${LIME})` }}><path d={`M560 860V910M${560 + 262 * m} 860V910M560 885H${560 + 262 * m}`} stroke={LIME} strokeWidth={9} fill="none" strokeLinecap="round" /></svg>}</Pan>
</div>}
    <Ust />{m > 0 && <Orta x={535} y={760 + 85 * zz - 66} b={84} renk={LIME} o={m} style={{ textShadow: "0 4px 24px #000, 0 0 8px #000" }}>1 METRE</Orta>}
    <Et a={40.5} c={42.05} y={1125}>GERÇEK FOTOĞRAFLAR</Et><Satir a={40.8} c={42.05} y={1330}>FOTOĞRAFLARA</Satir><Satir a={41.44} c={42.05} y={1510} m={190} renk={LIME}>BAKIYORLAR</Satir><Et a={42.35} y={1045}>MEŞALE ROJAS'A</Et><Satir a={42.68} y={1295} m={196}>DEĞMEMİŞ</Satir><Satir a={43.6} y={1510} m={190} renk={LIME}>BİLE</Satir>
    <AbsoluteFill style={{ background: "#000", opacity: ip(t, 40.08, 40.2, 0.9, 0, E.lin) }} />
  </Sahne>;
};
/* 11. yara */
const Yara: React.FC = () => { const t = useT(), Sat = (a: number, y: number, ok: boolean, x: string) => { const p = ip(t, a, a + 0.4, 0, 1), c = ip(t, a + 0.15, a + 0.45, 0, 1); return p <= 0 ? null : <div style={{ position: "absolute", left: 60 - (1 - p) * 120, top: y, height: 130, padding: "0 46px 0 26px", opacity: p, display: "flex", alignItems: "center", gap: 30, borderRadius: 26, background: "rgba(5,14,8,.88)", border: `2px solid ${ok ? LIME : "rgba(255,255,255,.35)"}` }}><svg width={78} height={78} viewBox="0 0 40 40"><path d={ok ? "M7 21L16 30L33 10" : "M9 9L31 31M31 9L9 31"} stroke={ok ? LIME : "#FF4A4A"} strokeWidth={6} fill="none" strokeLinecap="round" strokeDasharray={70} strokeDashoffset={70 * (1 - c)} /></svg><span style={{ fontFamily: "Dar", fontSize: 92, color: "white", whiteSpace: "nowrap" }}>{x}</span></div>; };
  return <Sahne a={45.45} logo={false}><Pan ad="f2" ax={1075} ay={840} x={600} y={560} k={1.95 + (t - 45.4) * 0.05} f="brightness(.92)" /><Ust />{Sat(47.0, 640, false, "YANIK İZİ")}{Sat(48.0, 800, true, "KESİK")}<Et a={45.7} y={1045}>YARAYI İNCELİYORLAR</Et><Satir a={46.88} c={47.75} y={1295} m={196}>YANIK İZİ</Satir><Satir a={47.32} c={47.75} y={1510} m={190} renk={LIME}>YOK</Satir><Satir a={47.84} y={1295} m={196}>BİLDİĞİN</Satir><Satir a={48.24} y={1510} m={190} renk={LIME}>KESİK</Satir></Sahne>; };
/* 12. itiraf: kamera eldivene iner, jilet görünür */
const Itiraf: React.FC = () => { const t = useT(), z = ip(t, 50.75, 51.55, 0, 1, E.io), j = yay(t, 51.6, 12, 0.6), c = ip(t, 53.45, 53.8, 0, 1, E.lin); return <Sahne a={48.7} logo={false}>
  {t < 52.36 ? <Klip ad="itiraf" a={48.75} b={51.7} k={1.04 + 0.75 * z} org="58% 88%" f={`brightness(${1 - 0.25 * z})`} /> : <Pan ad="f3" ax={1030} ay={940} x={540} y={690} k={1.12 + (t - 52.3) * 0.09} />}<Ust />
  {j > 0 && t < 52.36 && <Jilet x={560} y={600 + Math.sin(t * 3) * 6} w={470 * j} r={-14 + (1 - j) * 60} />}
  {c > 0 && <svg width={W} height={H} style={{ position: "absolute", opacity: 1 - ip(t, 54.0, 54.4, 0, 1, E.lin), filter: `drop-shadow(0 0 20px ${LIME})` }}><line x1={430} y1={850} x2={430 + 360 * c} y2={850 - 150 * c} stroke={LIME} strokeWidth={9} strokeLinecap="round" /></svg>}
  <Et a={48.9} c={50.65} y={1045}>VE SONUNDA</Et><Satir a={49.28} c={50.65} y={1295} m={196}>ROJAS</Satir><Satir a={49.68} c={50.65} y={1510} m={190} renk={LIME}>İTİRAF EDİYOR</Satir><Et a={50.75} c={52.3} y={1045}>JİLETİ</Et><Satir a={51.12} c={52.3} y={1295} m={196}>ELDİVENİNE</Satir><Satir a={51.6} c={52.3} y={1510} m={190} renk={LIME}>SAKLAMIŞ</Satir><Et a={52.45} y={1045}>DUMANIN İÇİNDE</Et><Satir a={53.12} y={1295} m={196}>KENDİ KAŞINI</Satir><Satir a={53.8} y={1510} m={190} renk={LIME}>KENDİSİ KESMİŞ</Satir></Sahne>; };
/* 13. cezalar */
const Ceza: React.FC = () => { const t = useT(), K = (a: number, y: number, v: boolean, ik: React.ReactNode, u: string, b: string) => <Cam x={60} y={y} w={960} h={270} p={ip(t, a, a + 0.5, 0, 1)} vurgu={v}>{ik}<div style={{ position: "absolute", left: 290, top: 40, fontFamily: "Genis", fontSize: 36, letterSpacing: ".04em", color: "white" }}>{u}</div><div style={{ position: "absolute", left: 287, top: 100, fontFamily: "Dar", fontSize: Math.min(128, 640 / en(b)), lineHeight: 1, color: v ? LIME : "white", whiteSpace: "nowrap" }}>{b}</div></Cam>;
  return <Sahne a={54.75} logo={false}><Klip ad="hakem" a={54.8} b={63.4} k={1.04} f="brightness(.5) saturate(.7) blur(2px)" /><Ust />
    {K(55.3, 215, false, <Bayrak u="br" x={155} y={133} w={190} />, "BREZİLYA", "2-0 HÜKMEN GALİP")}{K(57.0, 510, false, <Bayrak u="cl" x={155} y={133} w={190} />, "ŞİLİ", "1994'TEN DE MEN")}
    {K(60.2, 805, true, <div style={{ position: "absolute", left: 50, top: 28, width: 210, height: 210, borderRadius: 24, overflow: "hidden", border: `3px solid ${LIME}` }}><Img src={s("yuz/050.jpg")} style={{ position: "absolute", width: 540, left: -165, top: -52, maxWidth: "none" }} /></div>, "ROJAS", "ÖMÜR BOYU MEN")}
    <Et a={55.0} y={1130}>FIFA KARAR VERİYOR</Et><Satir a={55.4} c={60.1} y={1340} m={190}>CEZALAR</Satir><Satir a={56.0} c={60.1} y={1510} m={190} renk={LIME}>AĞIR</Satir><Satir a={60.6} y={1340} m={190}>FUTBOLDAN</Satir><Satir a={61.68} y={1510} m={190} renk={LIME}>ÖMÜR BOYU MEN</Satir></Sahne>; };
/* 14. yıllar sonra */
const Yillar: React.FC = () => { const t = useT(), g = yay(t, 68.4, 12, 0.62), k = ip(t, 68.2, 68.7, 0, 1, E.io); return <Sahne a={62.95} bg={2} logo={t > 68}><div style={{ opacity: 1 - k }}><Klip ad="yuz" a={63.0} b={68.7} k={1.5 - 0.35 * ip(t, 63, 68.5, 0, 1, E.lin)} org="50% 30%" /></div>
  {g > 0 && <Logo ad="sao-paulo" x={540} y={560} h={560 * g} f="drop-shadow(0 30px 60px rgba(0,0,0,.7)) drop-shadow(0 0 40px rgba(200,255,0,.25))" />}<Ust />
  <Et a={63.15} c={64.9} y={1045}>HİKÂYENİN SONU</Et><Satir a={63.3} c={64.9} y={1295} m={196}>İŞİN EN GARİP</Satir><Satir a={63.9} c={64.9} y={1510} m={190} renk={LIME}>YANI NE?</Satir><Et a={65.04} c={68.15} y={1045}>YILLAR SONRA</Et><Satir a={66.2} c={68.15} y={1295} m={196}>ONA İŞ VEREN</Satir><Satir a={67.3} c={68.15} y={1510} m={190} renk={LIME}>KİM?</Satir><Et a={68.3} y={1045}>SÃO PAULO · KALECİ ANTRENÖRÜ</Et><Satir a={68.35} y={1295} m={196}>BİR BREZİLYA</Satir><Satir a={68.85} y={1510} m={190} renk={LIME}>TAKIMI</Satir></Sahne>; };
/* 15. soru */
const Final: React.FC = () => {
  const t = useT(), son = ip(t, 71.35, 71.7, 0, 1, E.io), metin = "Bence ", tus = Math.floor(Math.max(0, (t - 71.85) / 0.08)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><Sahne a={69.6}><Pan ad="f3" ax={1000} ay={760} x={540} y={600} k={1.16 + (t - 69.6) * 0.02} /><Ust /><Et a={69.8} y={925}>SENCE ROJAS</Et><Satir a={70.1} y={1175} m={225}>AFFEDİLMEYİ</Satir><Satir a={70.69} y={1375} renk={LIME} m={215}>HAK ETTİ Mİ?</Satir></Sahne>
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
const SON_YAZI = 71.35;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < Math.min((SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04, p[p.length - 1].e + 0.45));
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.12, 0, 1), h = p.map((k) => k.w).join(" ").length;
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1588, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Dar", fontSize: h > 24 ? 62 : 72, lineHeight: 1.3, color: t >= k.s - 0.03 && t < k.e + 0.1 ? LIME : "white", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95), 0 0 6px rgba(0,0,0,.9)" }}>{k.w.replace(/[.,?!:]$/g, k.w === "67." ? "." : "").toLocaleUpperCase("tr")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
export const Rojas: React.FC<{ ses?: boolean }> = ({ ses = true }) => {
  const f = useCurrentFrame(), t = f / FPS;
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Gec a={0} b={7.2}><Kanca /></Gec><Gec a={6.7} b={10.3}><Yer /></Gec><Gec a={9.8} b={13.5} yon={-1}><Sart /></Gec><Gec a={12.95} b={17.9}><Gol /></Gec>
    <Gec a={17.38} b={21.6} yon={-1}><Mesale /></Gec><Cevir a={21.46} b={26.6}><Duman2 /></Cevir><Gec a={26.05} b={30.6}><Cikis /></Gec><Gec a={30.05} b={37.2} yon={-1}><Kabus /></Gec>
    <Gec a={36.72} b={40.72}><Fotografci /></Gec><Cevir a={40.08} b={46}><Kanit /></Cevir><Gec a={45.45} b={49.2} yon={-1}><Yara /></Gec><Gec a={48.7} b={55.3}><Itiraf /></Gec>
    <Gec a={54.75} b={63.4} yon={-1}><Ceza /></Gec><Gec a={62.95} b={70.1}><Yillar /></Gec><Gec a={69.6} b={99} yon={-1}><Final /></Gec>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 90% 72% at 50% 46%, transparent 58%, rgba(0,0,0,.4) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${s("gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.13 }} />
    <Altyazi />
    <div style={{ position: "absolute", left: 0, bottom: 0, height: 8, width: `${(t / SURE) * 100}%`, background: LIME, boxShadow: "0 0 18px rgba(200,255,0,.7)" }} />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 70, left: 60, width: 100 }} />
    {ses && <Audio src={s("miks.wav")} />}
  </AbsoluteFill>);
};
export const RojasComposition = () => <Composition id="Rojas" component={Rojas} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
