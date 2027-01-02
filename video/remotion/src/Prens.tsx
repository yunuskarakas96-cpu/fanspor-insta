// Fransa-Kuveyt 1982: golü iptal ettiren prens. "Neon Gece" tasarım dili, gerçek maç görüntüsü + maçın fotoğrafları
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./prens_kelimeler.json";
import OLCU from "./prens_olcu.json";
import HARF from "./ornek_harf.json";

const EXT = "U+0100-02BA", LAT = "U+0000-00FF,U+2000-206F,U+20AC";
for (const [f, n] of [["Dar", "dar"], ["Genis", "genis"]]) { loadFont({ family: f, url: staticFile(`prens/${n}-latin.ttf`), unicodeRange: LAT }); loadFont({ family: f, url: staticFile(`prens/${n}-latin-ext.ttf`), unicodeRange: EXT }); }

const FPS = 60, SURE = 76, W = 1080, H = 1920;
const LIME = "#C8FF00", ZEMIN = "#040906";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const s = (p: string) => staticFile(`prens/${p}`);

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
const Sahne: React.FC<{ a: number; bg?: 1 | 2; logo?: boolean; ad?: string; lx?: number; ly?: number; isik?: number; children?: React.ReactNode }> = ({ a, bg = 1, logo = true, ad = "psg", lx = 800, ly = 560, isik = 1, children }) => {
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
const ADET = { vip: 42, tabela: 24, destek: 44, beyaz: 65, gol: 77, sevinc: 42, itiraz: 50, dur: 74, cevir: 95, seyh1: 66, seyh2: 90, inis: 130, yuz: 26, kalab: 41, hakem: 101, isaret: 17, fransiz: 70, itis: 84, donus: 85, yan: 50 };
const Klip: React.FC<{ ad: keyof typeof ADET; a: number; b?: number; hiz?: number; k?: number; org?: string; f?: string; st?: React.CSSProperties }> = ({ ad, a, b, hiz = 1, k = 1, org = "50% 50%", f, st }) => {
  const t = useT(), n = ADET[ad], i = Math.max(0, Math.min(n - 1, Math.floor((t - a) * 25 * (b ? n / 25 / (b - a) : hiz) + 1e-4)));
  return <div style={{ position: "absolute", left: 0, top: 0, width: W, height: 1240, overflow: "hidden", WebkitMaskImage: ERI, ...st }}><Img src={s(`${ad}/${String(i).padStart(3, "0")}.jpg`)} style={{ width: W, height: 1240, transform: `scale(${k})`, transformOrigin: org, filter: f }} /></div>;
};
// fotoğraf: (ax, ay) noktası panelde (x, y)'ye oturur
const FB = { fa: [3016, 1516], fb2: [2360, 1572] };
const Pan: React.FC<{ ad: keyof typeof FB; ax: number; ay: number; x: number; y: number; k: number; f?: string; mask?: boolean; children?: React.ReactNode }> = ({ ad, ax, ay, x, y, k, f, mask = true, children }) => (
  <div style={{ position: "absolute", left: 0, top: 0, width: W, height: 1240, overflow: "hidden", WebkitMaskImage: mask ? ERI : undefined }}><div style={{ position: "absolute", left: 0, top: 0, width: FB[ad][0], height: FB[ad][1], transformOrigin: `${ax}px ${ay}px`, transform: `translate(${x - ax}px, ${y - ay}px) scale(${k})` }}><Img src={s(`${ad}.jpg`)} style={{ position: "absolute", width: FB[ad][0], height: FB[ad][1], maxWidth: "none", filter: f }} />{children}</div></div>);
const Bayrak: React.FC<{ u: "fr" | "kw"; x: number; y: number; w: number; r?: number }> = ({ u, x, y, w, r = 0 }) => <svg viewBox="0 0 150 100" width={w} height={(w * 2) / 3} style={{ position: "absolute", left: x - w / 2, top: y - w / 3, transform: `rotate(${r}deg)`, borderRadius: w * 0.06, filter: "drop-shadow(0 16px 30px rgba(0,0,0,.6))" }}>
  {u === "fr" ? <><rect width={150} height={100} fill="white" /><rect width={50} height={100} fill="#0A2A8C" /><rect x={100} width={50} height={100} fill="#E1202F" /></> : <><rect width={150} height={100} fill="white" /><rect width={150} height={33.400} fill="#007A3D" /><rect y={66.600} width={150} height={33.400} fill="#CE1126" /><path d="M0 0L38 33.400V66.600L0 100Z" fill="#0A0A0A" /></>}</svg>;
const Ust: React.FC = () => <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,9,6,.62) 0%, rgba(4,9,6,0) 14%, rgba(4,9,6,0) 44%, rgba(4,9,6,.55) 56%, rgba(4,9,6,.88) 66%, #040906 86%)" }} />;

const Sira: React.FC<{ a: number; c?: number; et?: string; u?: string; v?: string; ua?: number; va?: number }> = ({ a, c, et, u, v, ua, va }) => <>{et && <Et a={a} c={c} y={1045}>{et}</Et>}{u && <Satir a={ua ?? a + 0.1} c={c} y={1295} m={196}>{u}</Satir>}{v && <Satir a={va ?? a + 0.35} c={c} y={1510} m={190} renk={LIME}>{v}</Satir>}</>;
// canlı skor: h = [zaman, Fransa golü]
const Skor: React.FC<{ a: number; h: [number, number][]; iptal?: number }> = ({ a, h, iptal }) => { const t = useT(), p = ip(t, a, a + 0.45, 0, 1); let n = h[0][1], z = -9; h.forEach(([x, g]) => { if (t >= x) { n = g; z = x; } }); const v = z > h[0][0] ? yay(t, z, 16, 0.55) : 1, ip2 = iptal !== undefined && t >= iptal, c = ip2 ? "#FF4A4A" : z > h[0][0] ? LIME : "white";
  return p <= 0 ? null : <div style={{ position: "absolute", left: 210, top: 190 - (1 - p) * 120, width: 660, height: 150, opacity: p, borderRadius: 30, background: "rgba(5,14,8,.88)", border: `2px solid ${ip2 ? "#FF4A4A" : "rgba(200,255,0,.55)"}`, boxShadow: "0 30px 70px rgba(0,0,0,.55)" }}><Bayrak u="fr" x={105} y={73} w={130} /><Bayrak u="kw" x={552} y={73} w={130} /><Orta x={328} y={76} b={126}><span style={{ display: "inline-block", color: c, transform: `scale(${1.7 - 0.7 * v})` }}>{n}</span><span style={{ margin: "0 22px" }}>-</span>1</Orta></div>; };

/* 1. kanca: para her şeyi değiştirdi... */
const Kanca: React.FC = () => <Sahne a={0} logo={false}><Klip ad="vip" a={0} b={1.75} k={1.1} /><Ust /><Et a={-1} y={1045}>ÇOK DUYDUK</Et><Satir a={-1} y={1295} m={196}>ARAPLARIN PARASI</Satir><Satir a={-1} y={1510} m={190} renk={LIME}>FUTBOLU DEĞİŞTİRDİ</Satir></Sahne>;
const Para: React.FC = () => {
  const t = useT(), l1 = yay(t, 1.62, 15, 0.6), l2 = yay(t, 1.9, 15, 0.6), n = ip(t, 2.2, 2.7, 0, 1, E.io), say = Math.round(222 * ip(t, 2.3, 3.0, 0, 1, E.yum));
  return <Sahne a={1.5} bg={2} logo={false} isik={1.15}>
    {l1 > 0 && <Logo ad="psg" x={300} y={360} h={380 * l1} r={-6 + (1 - l1) * 40} />}{l2 > 0 && <Logo ad="manchester-city" x={780} y={360} h={380 * l2} r={6 - (1 - l2) * 40} />}
    <Cam x={60} y={610} w={960} h={330} p={n} vurgu><div style={{ position: "absolute", left: 24, top: 22, width: 270, height: 286, borderRadius: 24, overflow: "hidden", background: "linear-gradient(180deg,#1b5b2c,#08140c)" }}><Img src={s("neymar.png")} style={{ position: "absolute", width: 300, left: -15, top: 6, maxWidth: "none" }} /></div><div style={{ position: "absolute", left: 330, top: 48, fontFamily: "Genis", fontSize: 38, letterSpacing: ".04em", color: "white" }}>NEYMAR · PSG</div><div style={{ position: "absolute", left: 327, top: 122, fontFamily: "Dar", fontSize: 124, lineHeight: 1, color: LIME, whiteSpace: "nowrap", fontVariantNumeric: "tabular-nums" }}>{say} MİLYON €</div></Cam>
    <AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 50%, rgba(4,9,6,.8) 68%, #040906 88%)" }} /><Satir a={1.9} y={1295} m={196}>KULÜP ALDI</Satir><Satir a={2.4} y={1510} m={190} renk={LIME}>YILDIZ ALDI</Satir></Sahne>;
};
/* 2. ...ama bu? */
const Ama: React.FC = () => { const t = useT(); return <Sahne a={3.4} logo={false}>{t < 4.68 ? <Klip ad="seyh2" a={3.45} hiz={0.9} k={1 + (t - 3.4) * 0.03} org="50% 0%" /> : <Klip ad="inis" a={4.68} b={7.9} k={1.12} org="75% 55%" />}<Ust /><Sira a={3.66} c={4.6} et="AMA" u="BİR PRENSİN" ua={4.0} /><Sira a={4.72} c={6.35} et="SAHAYA İNİP" u="GOL İPTAL" v="ETTİRDİĞİNİ" ua={5.36} va={5.92} /><Sira a={6.42} et="İŞTE BUNU" u="HİÇ" v="DUYMAMIŞTIK" va={6.62} /></Sahne>; };
const Olmus: React.FC = () => { const t = useT(), v = Math.exp(-Math.max(0, t - 7.62) * 5); return <Sahne a={7.58} logo={false}><Pan ad="fb2" ax={1330} ay={800} x={540} y={560} k={1.06 + 0.16 * v + (t - 7.6) * 0.03} /><Ust /><Sira a={7.62} et="KUVEYT · 1982" u="MEĞER" v="O DA OLMUŞ" va={7.96} /></Sahne>; };
/* 3. 1982 */
const Yer: React.FC = () => { const t = useT(); return <Sahne a={8.95} logo={false}>{t < 11.4 ? <Klip ad="destek" a={9.0} b={11.4} k={1.06} /> : t < 12.5 ? <Klip ad="beyaz" a={11.4} hiz={0.8} k={1.08} /> : <Klip ad="tabela" a={12.5} b={15.4} k={1.12 + (t - 12.5) * 0.07} org="52% 42%" />}<Ust /><Sira a={9.1} c={12.45} et="İSPANYA · DÜNYA KUPASI" u="1982" ua={9.4} /><Satir a={10.84} c={12.45} y={1510} m={190} renk={LIME}>VALLADOLID</Satir><Sira a={12.56} et="MAÇIN TABELASI" u="FRANSA" v="3-1 ÖNDE" va={13.92} /></Sahne>; };
/* 4. düdük */
const Duduk: React.FC = () => { const t = useT(), d = t >= 20.95, g = ip(t, 20.95, 21.2, 0, 1); return <Sahne a={14.85} logo={false}>{t < 16.72 ? <Klip ad="yan" a={14.9} b={17} k={1.1} /> : t < 18.6 ? <Klip ad="beyaz" a={16.7} k={1.12} hiz={1.1} /> : <Klip ad="dur" a={18.6} b={20.95} k={1.1 + 0.07 * g} org="75% 30%" f={d ? `grayscale(${0.75 * g}) brightness(${1 + 0.5 * Math.exp(-(t - 20.95) * 8)})` : undefined} />}<Ust />
  {t > 17.3 && t < 18.6 && <svg width={W} height={1240} style={{ position: "absolute", filter: `drop-shadow(0 0 16px ${LIME})` }}>{[0, 1, 2, 3].map((i) => { const q = ((t - 17.34) * 1.5 - i * 0.25); return q > 0 && q < 1 ? <circle key={i} cx={690} cy={470} r={40 + q * 520} fill="none" stroke={LIME} strokeWidth={12 * (1 - q)} opacity={1 - q} /> : null; })}</svg>}
  {g > 0 && <div style={{ position: "absolute", left: 540 - 75, top: 480, width: 150, height: 170, display: "flex", justifyContent: "space-between", opacity: g * 0.95, transform: `scale(${1.5 - 0.5 * g})`, filter: "drop-shadow(0 10px 30px rgba(0,0,0,.6))" }}><div style={{ width: 54, background: "white", borderRadius: 10 }} /><div style={{ width: 54, background: "white", borderRadius: 10 }} /></div>}
  {t < 16.72 && <Skor a={15.1} h={[[0, 3]]} />}<Sira a={15.0} c={16.65} et="MAÇIN BİTMESİNE" u="10 DAKİKA" v="VAR" ua={15.72} va={16.2} /><Sira a={16.76} c={18.5} et="TRİBÜNDEN" u="BİR DÜDÜK" v="SESİ GELİYOR" ua={17.2} va={17.6} /><Sira a={18.7} c={20.55} et="BİZİM KUVEYTLİLER" u="HAKEM ÇALDI" v="SANIYOR" ua={19.68} va={20.3} /><Sira a={20.6} et="VE OYUNCULAR" u="OLDUĞU YERDE" v="KALIYOR" ua={20.64} va={21.2} /></Sahne>; };
/* 5. gol */
const Gol: React.FC = () => { const t = useT(), v = t > 25.3 ? Math.exp(-(t - 25.3) * 5) : 0; return <Sahne a={21.85} logo={false}>{t < 25.62 ? <Klip ad="gol" a={22.3} b={26.4} k={1.06 + v * 0.05} org="50% 45%" /> : <Klip ad="sevinc" a={25.62} b={27.6} k={1.08} />}<Ust /><Skor a={22.2} h={[[0, 3], [25.3, 4]]} /><Sira a={21.95} c={23.2} et="AMA" u="FRANSIZLAR" v="DURUR MU?" va={22.48} /><Sira a={23.32} c={25.55} et="GIRESSE BOMBOŞ" u="GOLÜ" v="ATIYOR" ua={24.8} va={25.04} /><Sira a={25.64} et="HAKEM DE" u="GOLÜ" v="VERİYOR" ua={26.08} va={26.32} /></Sahne>; };
/* 6. empati */
const Empati: React.FC = () => { const t = useT(); return <Sahne a={27.05} logo={false}><Klip ad="itiraz" a={27.1} b={32.1} k={1.06 + (t - 27) * 0.012} /><Ust /><Sira a={27.3} c={28.95} et="ŞİMDİ KENDİNİZİ" u="ONLARIN" v="YERİNE KOYUN" ua={27.84} va={28.16} /><Sira a={29.04} c={30.6} et="SİZ" u="OYUN DURDU" v="SANMIŞSINIZ" ua={29.36} va={29.84} /><Sira a={30.68} et="ADAM GELİP" u="GOLÜ" v="ATMIŞ" ua={31.12} va={31.36} /></Sahne>; };
/* 7. hakemin etrafı */
const Cevre: React.FC = () => { const t = useT(); return <Sahne a={31.95} logo={false}><Klip ad="cevir" a={32.0} b={35.2} k={1.06} /><Ust /><Sira a={32.05} c={33.05} et="KUVEYTLİLER" u="ÇILDIRIYOR" /><Sira a={33.12} et="HAKEMİN" u="ETRAFINI" v="SARIYORLAR" ua={33.5} va={33.97} /></Sahne>; };
/* 8. şeyh ayağa kalkar */
const Seyh: React.FC = () => { const t = useT(), K = (a: number, y: number, v: boolean, b: string) => { const p = ip(t, a, a + 0.45, 0, 1); return p <= 0 ? null : <div style={{ position: "absolute", left: 60 - (1 - p) * 160, top: y, height: 112, padding: "0 40px", opacity: p, display: "flex", alignItems: "center", borderRadius: 24, background: v ? LIME : "rgba(5,14,8,.88)", border: `2px solid ${LIME}`, fontFamily: "Dar", fontSize: 76, color: v ? "#0A120C" : "white", whiteSpace: "nowrap" }}>{b}</div>; };
  return <Sahne a={34.65} logo={false}>{t < 37.4 ? <Klip ad="seyh1" a={34.7} b={37.4} k={1.08 + (t - 34.7) * 0.02} org="50% 20%" /> : t < 42.2 ? <Klip ad="seyh2" a={37.4} b={42.2} k={1 + (t - 37.4) * 0.015} org="50% 0%" /> : <Pan ad="fb2" ax={1330} ay={800} x={540} y={560} k={1.06 + 0.12 * Math.exp(-(t - 42.2) * 6) + (t - 42.2) * 0.03} />}<Ust />
    {t < 42.2 && <>{K(38.9, 650, false, "KUVEYT EMİRİNİN KARDEŞİ")}{K(40.8, 785, true, "FEDERASYON BAŞKANI")}</>}
    <Sira a={34.9} c={37.35} et="TAM O SIRADA TRİBÜNDE" u="BİRİ AYAĞA" v="KALKIYOR" ua={35.76} va={36.6} /><Sira a={37.44} c={42.15} et="SIRADAN BİRİ DE" u="DEĞİL HA" ua={37.96} /><Sira a={42.22} et="İŞTE KARŞINIZDA" u="ŞEYH" v="FAHAD" ua={42.28} va={42.56} /></Sahne>; };
/* 9. sahaya iniş ve tehdit */
const Inis: React.FC = () => { const t = useT(), h = ip(t, 43.5, 44, 0, 1); return <Sahne a={43.3} logo={false}>{t < 46.5 ? <Klip ad="inis" a={43.35} b={47.1} k={1.1} org="75% 50%" /> : t < 48.05 ? <Klip ad="yuz" a={46.5} b={48.1} k={1.06 + (t - 46.5) * 0.03} /> : <Klip ad="kalab" a={48.05} b={50.5} k={1.14 - (t - 48) * 0.02} org="60% 60%" />}<Ust />
  {t < 46.45 && <svg width={W} height={1240} style={{ position: "absolute", opacity: h * (1 - ip(t, 46.1, 46.4, 0, 1, E.lin)), filter: `drop-shadow(0 0 14px ${LIME})` }}><g transform={`translate(${interpolate(t, [43.35, 44.1, 44.8, 45.6, 46.3], [790, 800, 790, 770, 760])} ${interpolate(t, [43.35, 44.1, 44.8, 45.6, 46.3], [330, 260, 240, 230, 240]) + Math.sin(t * 7) * 8})`}><path d="M-34 -62H34L0 0Z" fill={LIME} /></g></svg>}
  <Sira a={43.44} c={44.75} et="ADAM" u="TRİBÜNDEN" v="İNİYOR" ua={43.76} va={44.24} /><Sira a={44.8} c={46.5} et="EVİNİN BAHÇESİ GİBİ" u="SAHAYA" v="GİRİYOR" ua={45.72} va={46.05} /><Sira a={46.6} c={48.1} et="HAKEMİN" u="KARŞISINA" v="DİKİLİYOR" ua={47.0} va={47.48} /><Sira a={48.2} et="VE TEHDİT EDİYOR" u="TAKIMI" v="ÇEKERİM!" ua={48.32} va={48.72} /></Sahne>; };
/* 10. karar */
const Karar: React.FC = () => { const t = useT(), b = ip(t, 53.32, 53.52, 0, 1, E.in), v = t > 53.5 ? Math.exp(-(t - 53.5) * 7) * Math.sin(t * 80) * 12 : 0; return <Sahne a={50.3} logo={false}><div style={{ position: "absolute", inset: 0, transform: `translate(${v}px, ${v * 0.6}px)` }}>{t < 52.1 ? <Klip ad="hakem" a={50.35} hiz={0.8} k={1.08 + (t - 50.3) * 0.03} /> : <Klip ad="isaret" a={52.1} b={54.5} k={1.12 + (t - 52.1) * 0.04} org="75% 30%" />}</div><Ust /><Skor a={51.9} h={[[0, 4], [53.5, 3]]} iptal={53.5} />
  {b > 0 && <div style={{ position: "absolute", left: 540, top: 690, transform: `translate(-50%,-50%) rotate(-9deg) scale(${2.4 - 1.4 * b})`, opacity: b, fontFamily: "Dar", fontSize: 230, lineHeight: 1, color: "#FF4A4A", border: "14px solid #FF4A4A", borderRadius: 26, padding: "10px 46px 18px", background: "rgba(10,2,2,.45)", whiteSpace: "nowrap" }}>İPTAL</div>}
  <Sira a={50.45} c={52.05} et="PEKİ" u="HAKEM" v="NE YAPIYOR?" ua={50.6} va={50.95} /><Sira a={52.2} et="AZ ÖNCE VERDİĞİ" u="GOLÜ İPTAL" v="EDİYOR" ua={53.0} va={53.68} /></Sahne>; };
/* 11. Fransızlar */
const Fransiz: React.FC = () => { const t = useT(); return <Sahne a={54.2} logo={false}><Klip ad="fransiz" a={54.25} b={56.7} k={1.08} /><Ust /><Sira a={54.35} et="BU SEFER DE" u="FRANSIZLAR" v="ÇILDIRIYOR" ua={54.85} va={55.4} /></Sahne>; };
/* 12. dördüncü gol yine */
const Yine: React.FC = () => { const t = useT(); return <Sahne a={56.2} logo={false}>{t < 61.05 ? <Pan ad="fa" ax={1560} ay={720} x={540} y={775} k={1.09 + (t - 56.2) * 0.015} /> : <Klip ad="donus" a={61.05} b={64.3} k={1.06} />}<Ust />{t < 61.05 && <Skor a={57.9} h={[[0, 3], [60.5, 4]]} />}<Sira a={56.35} c={58.1} et="İŞİN KOMİK TARAFI" u="NE BİLİYOR" v="MUSUNUZ?" ua={57.1} va={57.44} /><Sira a={58.2} c={61.0} et="MAÇIN SONUNDA FRANSA" u="O GOLÜ YİNE" v="ATIYOR" ua={59.4} va={60.45} /><Sira a={61.12} et="YANİ BİZİM PRENS" u="BOŞUNA" v="İNMİŞ" ua={61.88} va={62.2} /></Sahne>; };
/* 13. fatura */
const Fatura: React.FC = () => { const t = useT(), K = (a: number, y: number, v: boolean, ik: React.ReactNode, u: string, b: string) => <Cam x={60} y={y} w={960} h={300} p={ip(t, a, a + 0.5, 0, 1)} vurgu={v}><div style={{ position: "absolute", left: 28, top: 28, width: 244, height: 244, borderRadius: 26, overflow: "hidden", border: `3px solid ${v ? LIME : "rgba(255,255,255,.4)"}` }}>{ik}</div><div style={{ position: "absolute", left: 312, top: 48, fontFamily: "Genis", fontSize: 36, letterSpacing: ".04em", color: "white" }}>{u}</div><div style={{ position: "absolute", left: 309, top: 116, fontFamily: "Dar", fontSize: Math.min(140, 620 / en(b)), lineHeight: 1, color: v ? LIME : "white", whiteSpace: "nowrap" }}>{b}</div></Cam>, c = yay(t, 66.88, 14, 0.55);
  return <Sahne a={62.75} logo={false}><Klip ad="kalab" a={62.8} b={71.8} k={1.1} f="brightness(.42) saturate(.6) blur(3px)" /><Ust />
    {K(64.48, 250, false, <Img src={s("fb2.jpg")} style={{ position: "absolute", width: 1010, left: -470, top: -195, maxWidth: "none" }} />, "ŞEYH FAHAD", "PARA CEZASI")}
    {c > 0 && <div style={{ position: "absolute", left: 620, top: 520, transform: `rotate(-5deg) scale(${c})`, background: LIME, color: "#0A120C", fontFamily: "Dar", fontSize: 72, padding: "6px 30px 12px", borderRadius: 18, boxShadow: "0 18px 40px rgba(0,0,0,.6)" }}>ÇEREZ PARASI</div>}
    {K(68.4, 660, true, <Img src={s("isaret/008.jpg")} style={{ position: "absolute", width: 620, left: -96, top: -140, maxWidth: "none" }} />, "HAKEM STUPAR", "FIFA'DAN MEN")}
    <Sira a={62.88} c={68.3} et="AMA" u="FATURASI" v="AĞIR OLUYOR" ua={63.1} va={63.6} /><Sira a={68.5} et="ULUSLARARASI MAÇ" u="BİR DAHA" v="YÖNETEMİYOR" ua={69.5} va={70.8} /></Sahne>; };
/* 14. soru */
const Final: React.FC = () => {
  const t = useT(), son = ip(t, 73.85, 74.2, 0, 1, E.io), metin = "Bence ", tus = Math.floor(Math.max(0, (t - 74.35) / 0.08)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><Sahne a={71.6} logo={false}><Pan ad="fb2" ax={1330} ay={800} x={540} y={540} k={1.04 + (t - 71.6) * 0.025} /><Ust /><Et a={71.84} y={925}>SİZCE HAKEM</Et><Satir a={72.4} y={1175} m={225}>PRENSTEN</Satir><Satir a={73.08} y={1375} renk={LIME} m={215}>KORKTU MU?</Satir></Sahne>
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
const SON_YAZI = 73.95;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < Math.min((SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04, p[p.length - 1].e + 0.45));
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.12, 0, 1), h = p.map((k) => k.w).join(" ").length;
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1588, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Dar", fontSize: h > 24 ? 62 : 72, lineHeight: 1.3, color: t >= k.s - 0.03 && t < k.e + 0.1 ? LIME : "white", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95), 0 0 6px rgba(0,0,0,.9)" }}>{k.w.replace(/[.,?!:]$/g, "").toLocaleUpperCase("tr")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
export const Prens: React.FC<{ ses?: boolean }> = ({ ses = true }) => {
  const f = useCurrentFrame(), t = f / FPS;
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Gec a={0} b={2}><Kanca /></Gec><Gec a={1.45} b={3.9}><Para /></Gec><Gec a={3.38} b={7.62} yon={-1}><Ama /></Gec><Cevir a={7.58} b={9.45}><Olmus /></Cevir><Gec a={8.95} b={15.4}><Yer /></Gec>
    <Gec a={14.82} b={22.4} yon={-1}><Duduk /></Gec><Gec a={21.85} b={27.6}><Gol /></Gec><Gec a={27.02} b={32.5} yon={-1}><Empati /></Gec><Gec a={31.92} b={35.2}><Cevre /></Gec>
    <Gec a={34.6} b={43.8} yon={-1}><Seyh /></Gec><Gec a={43.28} b={50.8}><Inis /></Gec><Gec a={50.25} b={54.7} yon={-1}><Karar /></Gec><Gec a={54.18} b={56.7}><Fransiz /></Gec>
    <Gec a={56.18} b={63.3} yon={-1}><Yine /></Gec><Gec a={62.72} b={72.1}><Fatura /></Gec><Gec a={71.58} b={99} yon={-1}><Final /></Gec>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 90% 72% at 50% 46%, transparent 58%, rgba(0,0,0,.4) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${s("gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.13 }} />
    <Altyazi />
    <div style={{ position: "absolute", left: 0, bottom: 0, height: 8, width: `${(t / SURE) * 100}%`, background: LIME, boxShadow: "0 0 18px rgba(200,255,0,.7)" }} />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 70, left: 60, width: 100 }} />
    {ses && <Audio src={s("miks.wav")} />}
  </AbsoluteFill>);
};
export const PrensComposition = () => <Composition id="Prens" component={Prens} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
