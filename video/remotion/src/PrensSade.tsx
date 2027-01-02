// Fransa-Kuveyt 1982: golü iptal ettiren prens. "Neon Gece" SADE tasarım (KURALLAR.md, 2 Ocak 2027), gerçek maç görüntüsü + maçın fotoğrafları
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./prens_kelimeler.json";
import OLCU from "./prens_olcu.json";

const EXT = "U+0100-0130,U+0132-02BA", LAT = "U+0000-00FF,U+0131,U+2000-206F,U+20AC";
for (const [f, n] of [["Dar", "dar"], ["Genis", "genis"]]) { loadFont({ family: f, url: staticFile(`prens/${n}-latin.ttf`), unicodeRange: LAT }); loadFont({ family: f, url: staticFile(`prens/${n}-latin-ext.ttf`), unicodeRange: EXT }); }

const FPS = 60, SURE = 75, W = 1080, H = 1920;
const LIME = "#C8FF00", ZEMIN = "#040906";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const s = (p: string) => staticFile(`prens/${p}`);

/* ---------- temel ---------- */
// fotoğraftaki (ax, ay) noktasını ekranda (x, y)'ye oturtur
const Fon: React.FC<{ s: string; k?: number; x?: number; y?: number; o?: number; f?: string }> = ({ s: ad, k = 1.06, x = 0, y = 0, o = 1, f }) => (
  <Img src={s(`${ad}.jpg`)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: `translate(${x}px, ${y}px) scale(${k})`, opacity: o, filter: f }} />);
const Duman: React.FC<{ y: number; hiz?: number; o?: number; renk?: string; k?: number }> = ({ y, hiz = 40, o = 0.3, renk = "white", k = 1.4 }) => {
  const t = useT();
  return <div style={{ position: "absolute", left: -300, top: y, width: 1700, height: 1200, backgroundColor: renk, opacity: o, transform: `scale(${k})`, WebkitMaskPosition: `${-t * hiz}px 0px`, WebkitMaskImage: `url(${s("duman.png")})`, WebkitMaskSize: "3200px 1200px", WebkitMaskRepeat: "repeat-x" }} />;
};
const Cevir: React.FC<{ a: number; b: number; children: React.ReactNode }> = ({ a, b, children }) => { const t = useT(); return t >= a - 1e-6 && t < b ? <AbsoluteFill style={{ overflow: "hidden" }}>{children}</AbsoluteFill> : null; };


const Logo: React.FC<{ ad: string; x: number; y: number; h: number; r?: number; o?: number; f?: string }> = ({ ad, x, y, h, r = 0, o = 1, f }) => { const [w, H0] = OLCU[("l_" + ad) as keyof typeof OLCU], b = (h * w) / H0;
  return <Img src={s(`l_${ad}.png`)} style={{ position: "absolute", left: x - b / 2, top: y - h / 2, width: b, height: h, transform: `rotate(${r}deg)`, opacity: o, filter: f ?? "drop-shadow(0 24px 40px rgba(0,0,0,.7))" }} />; };

// çim yeşili gece stadı + bulanık dev kulüp logosu
const Sahne: React.FC<{ a: number; bg?: 1 | 2; logo?: boolean; ad?: string; lx?: number; ly?: number; isik?: number; children?: React.ReactNode }> = ({ a, bg = 1, logo = true, ad = "psg", lx = 800, ly = 560, isik = 1, children }) => {
  const t = useT(), u = t - a;
  return <AbsoluteFill style={{ background: ZEMIN }}><Fon s={`bg${bg}`} k={1.12 + u * 0.012} f={`brightness(${1.75 * isik})`} x={-u * 5} /><AbsoluteFill style={{ background: `radial-gradient(60% 34% at 50% 32%, rgba(120,255,120,${0.2 * isik}), transparent)` }} />
    {logo && <Logo ad={ad} x={lx + u * 6} y={ly - u * 4} h={860} r={-7 + u * 0.4} o={0.6 * isik} f="blur(8px)" />}<Duman y={500} o={0.13 * isik} renk="#8CFFA0" hiz={60} />{children}</AbsoluteFill>;
};
// geçiş: çapraz silme + ucunda ince neon ışık
const EGIM = 26;
const Gec: React.FC<{ a: number; b: number; yon?: 1 | -1; d?: number; children: React.ReactNode }> = ({ a, b, yon = 1, d = 0.5, children }) => {
  const t = useT(); if (t < a || t >= b) return null; const p = a <= 0 ? 1 : ip(t, a, a + d, 0, 1, E.io), s0 = p * (100 + EGIM), X = (v: number) => (yon > 0 ? v : 100 - v);
  return <><AbsoluteFill style={{ overflow: "hidden", clipPath: p < 1 ? `polygon(${X(0)}% 0, ${X(s0)}% 0, ${X(s0 - EGIM)}% 100%, ${X(0)}% 100%)` : undefined }}><AbsoluteFill style={{ transform: p < 1 ? `scale(${1.09 - 0.09 * p})` : undefined }}>{children}</AbsoluteFill></AbsoluteFill>
    {p > 0 && p < 1 && <svg width={W} height={H} style={{ position: "absolute", filter: `drop-shadow(0 0 22px ${LIME})` }}><line x1={(X(s0) * W) / 100} y1={0} x2={(X(s0 - EGIM) * W) / 100} y2={H} stroke={LIME} strokeWidth={9} /></svg>}</>;
};

/* ---------- büyük panel: 1080x1760, özne (fx: 0..1) ortada tutulur, alt kenar zemine erir ---------- */
const PH = 1760, ERI = "linear-gradient(180deg, #000 78%, transparent 99%)", Z = PH / 1240;
const ADET = { vip: 42, tabela: 24, destek: 44, beyaz: 65, gol: 77, sevinc: 42, itiraz: 50, dur: 74, cevir: 95, seyh1: 66, seyh2: 90, inis: 130, yuz: 26, kalab: 41, hakem: 101, isaret: 17, fransiz: 70, itis: 84, donus: 85, yan: 50 };
type N = number | [number[], number[]];
const Klip: React.FC<{ ad: keyof typeof ADET; a: number; b?: number; hiz?: number; fx?: N; k?: number; oy?: string; f?: string; bas?: number; son?: number; harman?: boolean; children?: (q: number) => React.ReactNode }> = ({ ad, a, b, hiz = 1, fx = 0.5, k = 1, oy = "30%", f, bas = 0, son, harman, children }) => {
  const t = useT(), m = (son ?? ADET[ad]) - bas, r = Math.max(0, Math.min(m - 1, b ? ((t - a) / (b - a)) * (m - 1) : (t - a) * 25 * hiz)), i = Math.floor(r + 1e-4), q = (bas + r) / (ADET[ad] - 1);
  const x = typeof fx === "number" ? fx : interpolate(q, fx[0], fx[1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }), w = W * Z * k, l = Math.max(W - w, Math.min(0, W / 2 - x * w)), src = (n: number) => s(`${ad}/${String(bas + n).padStart(3, "0")}.jpg`);
  const im: React.CSSProperties = { position: "absolute", left: 0, top: 0, width: W, height: 1240, filter: f };
  return <div style={{ position: "absolute", left: 0, top: 0, width: W, height: PH, overflow: "hidden", WebkitMaskImage: ERI }}><div style={{ position: "absolute", left: l, top: -(k - 1) * PH * (parseFloat(oy) / 100), width: W, height: 1240, transformOrigin: "0 0", transform: `scale(${Z * k})` }}><Img src={src(i)} style={im} />{harman && i + 1 < m && <Img src={src(i + 1)} style={{ ...im, opacity: r - i }} />}{children?.(q)}</div></div>;
};
const FB = { fa: [3016, 1516], fb2: [2360, 1572] };
const Pan: React.FC<{ ad: keyof typeof FB; ax: number; ay: number; x: number; y: number; k: number }> = ({ ad, ax, ay, x, y, k }) => (
  <div style={{ position: "absolute", left: 0, top: 0, width: W, height: PH, overflow: "hidden", WebkitMaskImage: ERI }}><Img src={s(`${ad}.jpg`)} style={{ position: "absolute", left: 0, top: 0, width: FB[ad][0], height: FB[ad][1], maxWidth: "none", transformOrigin: `${ax}px ${ay}px`, transform: `translate(${x - ax}px, ${y - ay}px) scale(${k})` }} /></div>);
const Ust: React.FC = () => <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,9,6,.42) 0%, rgba(4,9,6,0) 13%, rgba(4,9,6,0) 54%, rgba(4,9,6,.6) 72%, rgba(4,9,6,.94) 86%, #040906 93%)" }} />;
const Yer_: React.FC<{ a: number; children: React.ReactNode }> = ({ a, children }) => <Sahne a={a} logo={false}>{children}<Ust /></Sahne>;
const SEYH2: N = [[0, 0.22, 0.42, 0.8, 1], [0.7, 0.68, 0.36, 0.48, 0.46]], INIS: N = [[0, 0.19, 0.31, 0.47, 0.76, 1], [0.7, 0.7, 0.66, 0.68, 0.78, 0.79]];

const Kanca: React.FC = () => <Yer_ a={0}><Klip ad="vip" a={0} b={1.95} fx={0.66} k={1.02} /></Yer_>;
const Para: React.FC = () => { const t = useT(), l1 = yay(t, 1.62, 15, 0.6), l2 = yay(t, 1.9, 15, 0.6), n = ip(t, 2.1, 2.7, 0, 1); return <Sahne a={1.5} bg={2} logo={false} isik={1.15}>
  {n > 0 && <div style={{ position: "absolute", left: 185, top: 650 + (1 - n) * 160, width: 710, height: 785, opacity: n, WebkitMaskImage: "linear-gradient(180deg, #000 80%, transparent 99%)" }}><Img src={s("neymar.png")} style={{ width: 710, filter: "drop-shadow(0 0 50px rgba(0,0,0,.6))" }} /></div>}
  {l1 > 0 && <Logo ad="psg" x={300} y={470} h={360 * l1} r={-6 + (1 - l1) * 40} />}{l2 > 0 && <Logo ad="manchester-city" x={780} y={470} h={360 * l2} r={6 - (1 - l2) * 40} />}<Ust /></Sahne>; };
const Ama: React.FC = () => { const t = useT(); return <Yer_ a={3.4}>{t < 4.68 ? <Klip ad="seyh2" a={3.45} hiz={0.9} fx={SEYH2} oy="0%" k={1 + (t - 3.4) * 0.02} /> : <Klip ad="inis" a={4.68} b={7.9} fx={INIS} />}</Yer_>; };
const Olmus: React.FC = () => { const t = useT(); return <Yer_ a={7.58}><Pan ad="fb2" ax={1330} ay={800} x={540} y={840} k={1.16 + 0.12 * Math.exp(-Math.max(0, t - 7.62) * 5) + (t - 7.6) * 0.025} /></Yer_>; };
const Yer: React.FC = () => { const t = useT(); return <Yer_ a={8.95}>{t < 11.4 ? <Klip ad="destek" a={9.0} b={11.5} fx={0.42} /> : t < 12.5 ? <Klip ad="beyaz" a={11.4} hiz={0.8} fx={0.5} /> : <div style={{ position: "absolute", left: 0, top: 180, width: W, height: 1240, overflow: "hidden", WebkitMaskImage: "linear-gradient(180deg, transparent 0%, #000 14%, #000 76%, transparent 100%)" }}><Img src={s(`tabela/${String(Math.min(23, Math.floor((t - 12.5) * 8.6))).padStart(3, "0")}.jpg`)} style={{ width: W, height: 1240, transform: `scale(${1.02 + (t - 12.5) * 0.045})`, transformOrigin: "56% 42%" }} /></div>}</Yer_>; };
const Duduk: React.FC = () => { const t = useT(), d = t >= 20.95, g = ip(t, 20.95, 21.2, 0, 1); return <Yer_ a={14.85}>{t < 16.72 ? <Klip ad="yan" a={14.9} b={17} fx={0.85} /> : t < 18.6 ? <Klip ad="beyaz" a={16.7} hiz={1.1} fx={0.52} /> : <Klip ad="dur" a={18.6} b={20.95} fx={0.62} k={1 + 0.05 * g} f={d ? `grayscale(${0.8 * g}) brightness(${1 + 0.5 * Math.exp(-(t - 20.95) * 8)})` : undefined} />}
  {t > 17.3 && t < 18.6 && <svg width={W} height={H} style={{ position: "absolute" }}>{[0, 1, 2].map((i) => { const q = (t - 17.34) * 1.3 - i * 0.28; return q > 0 && q < 1 ? <circle key={i} cx={540} cy={640} r={40 + q * 420} fill="none" stroke={LIME} strokeWidth={7 * (1 - q)} opacity={0.8 * (1 - q)} /> : null; })}</svg>}
  {g > 0 && <div style={{ position: "absolute", left: 505, top: 840, width: 70, height: 82, display: "flex", justifyContent: "space-between", opacity: g * 0.9, filter: "drop-shadow(0 6px 18px rgba(0,0,0,.6))" }}><div style={{ width: 24, background: "white", borderRadius: 5 }} /><div style={{ width: 24, background: "white", borderRadius: 5 }} /></div>}</Yer_>; };
const Gol: React.FC = () => { const t = useT(); return <Yer_ a={21.85}>{t < 25.62 ? <Klip ad="gol" a={22.3} b={25.8} fx={[[0, 0.75, 0.9], [0.72, 0.72, 0.5]]} /> : <Klip ad="sevinc" a={25.62} b={27.6} fx={0.5} />}</Yer_>; };
const Empati: React.FC = () => <Yer_ a={27.05}><Klip ad="itiraz" a={27.1} b={32.4} fx={0.55} harman /></Yer_>;
const Cevre: React.FC = () => <Yer_ a={31.95}><Klip ad="cevir" a={32.0} b={35.2} fx={[[0, 1], [0.66, 0.5]]} /></Yer_>;
const Seyh: React.FC = () => { const t = useT(); return <Yer_ a={34.65}>{t < 37.4 ? <Klip ad="seyh1" a={34.7} b={37.4} fx={0.5} oy="0%" k={1 + (t - 34.7) * 0.012} /> : t < 42.2 ? <Klip ad="seyh2" a={37.4} b={42.2} fx={SEYH2} oy="0%" k={1 + (t - 37.4) * 0.01} /> : <Pan ad="fb2" ax={1330} ay={800} x={540} y={840} k={1.18 + 0.1 * Math.exp(-(t - 42.2) * 6) + (t - 42.2) * 0.03} />}</Yer_>; };
const Inis: React.FC = () => { const t = useT(), h = ip(t, 43.6, 44, 0, 1) * (1 - ip(t, 46.1, 46.4, 0, 1, E.lin)), Q = [0, 0.19, 0.31, 0.47, 0.76, 1]; return <Yer_ a={43.3}>{t < 46.5 ? <Klip ad="inis" a={43.35} b={47.1} fx={INIS}>{(q) => <svg width={W} height={1240} style={{ position: "absolute", left: 0, top: 0, opacity: h }}><path transform={`translate(${interpolate(q, Q, [770, 756, 714, 730, 846, 850])} ${interpolate(q, Q, [305, 295, 228, 236, 300, 325]) + Math.sin(t * 6) * 5})`} d="M-18 -30H18L0 0Z" fill={LIME} /></svg>}</Klip> : t < 48.05 ? <Klip ad="yuz" a={46.5} b={48.1} fx={0.36} harman /> : <Klip ad="kalab" a={48.05} b={50.8} fx={0.74} harman />}</Yer_>; };
const Karar: React.FC = () => { const t = useT(), b = ip(t, 53.34, 53.52, 0, 1, E.in), v = t > 53.5 ? Math.exp(-(t - 53.5) * 8) * Math.sin(t * 80) * 8 : 0; return <Yer_ a={50.3}><div style={{ position: "absolute", inset: 0, transform: `translate(${v}px, ${v * 0.6}px)` }}>{t < 52.1 ? <Klip ad="hakem" a={50.35} hiz={0.8} son={46} fx={0.6} /> : <Klip ad="isaret" a={52.1} b={54.7} fx={0.4} harman />}</div>
  {b > 0 && <div style={{ position: "absolute", left: 540, top: 1010, transform: `translate(-50%,-50%) rotate(-7deg) scale(${1.9 - 0.9 * b})`, opacity: b, fontFamily: "Dar", fontSize: 112, lineHeight: 1, color: "#FF4A4A", border: "7px solid #FF4A4A", borderRadius: 16, padding: "6px 26px 12px", background: "rgba(10,2,2,.5)", whiteSpace: "nowrap" }}>İPTAL</div>}</Yer_>; };
const Fransiz: React.FC = () => <Yer_ a={54.2}><Klip ad="fransiz" a={54.25} b={56.7} fx={0.42} /></Yer_>;
const Yine: React.FC = () => { const t = useT(); return <Yer_ a={56.2}>{t < 61.05 ? <Pan ad="fa" ax={1560} ay={600} x={540} y={730} k={1.2 + (t - 56.2) * 0.015} /> : <Klip ad="donus" a={61.05} b={64.0} fx={0.55} />}</Yer_>; };
const Fatura: React.FC = () => { const t = useT(); return <Yer_ a={62.75}>{t < 64.4 ? <Klip ad="itis" a={62.8} hiz={0.9} fx={0.55} /> : t < 68.35 ? <Pan ad="fb2" ax={1250} ay={800} x={540} y={830} k={1.3 - (t - 64.4) * 0.03} /> : <Klip ad="hakem" a={68.35} b={72} bas={46} fx={0.55} harman />}</Yer_>; };
const Final: React.FC = () => { const t = useT(); return <Yer_ a={71.6}><Pan ad="fb2" ax={1330} ay={800} x={540} y={840} k={1.16 + (t - 71.6) * 0.03} /></Yer_>; };

/* ---------- bilgi satırı: yalnız yeni isim, skor ya da yıl ---------- */
const BILGI: [number, number, React.ReactNode][] = [[2.2, 3.35, "Neymar · 222 milyon €"], [9.45, 12.35, "21 Haziran 1982 · Valladolid"], [12.7, 14.75, "Fransa 3 - 1 Kuveyt"], [22.9, 24.7, "Alain Giresse"], [25.35, 27.0, <>Fransa <b>4</b> - 1 Kuveyt</>], [42.35, 45.0, "Şeyh Fahad · Federasyon başkanı"], [50.6, 53.3, "Hakem Miroslav Stupar"], [53.55, 56.0, <>Fransa <b>3</b> - 1 Kuveyt</>], [60.45, 62.6, <>Fransa <b>4</b> - 1 Kuveyt</>]];
const Bilgi: React.FC = () => { const t = useT(), b = BILGI.find(([x, y]) => t >= x && t < y); if (!b) return null; const p = ip(t, b[0], b[0] + 0.4, 0, 1), q = ip(t, b[1] - 0.2, b[1], 1, 0, E.lin);
  return <div className="bil" style={{ position: "absolute", left: 60, top: 1262, display: "flex", alignItems: "center", gap: 18, opacity: q }}><style>{`.bil b{color:${LIME};font-weight:inherit}`}</style><div style={{ width: 6, height: 52, borderRadius: 3, background: LIME, transform: `scaleY(${p})` }} /><div style={{ fontFamily: "Genis", fontSize: 34, lineHeight: 1.2, color: "white", whiteSpace: "nowrap", opacity: p, transform: `translateX(${(1 - p) * -16}px)`, textShadow: "0 2px 12px rgba(0,0,0,.95), 0 0 4px rgba(0,0,0,.6)" }}>{b[2]}</div></div>; };

/* ---------- altyazı: cümle düzeni, en çok iki satır ---------- */
type K = { w: string; s: number; e: number };
const uz = (p: K[]) => p.map((k) => k.w).join(" ").length;
const BOL = new Set(["futbolda", "inip", "sanıp", "edip", "dikiliyor", "ise"]); // anlam bozulmasın diye burada sayfa biter
const SAYFA: K[][] = (() => {
  const c: K[][] = [[]]; (KEL as K[]).forEach((k) => { c[c.length - 1].push(k); if (/[.,?!:]$/.test(k.w) || BOL.has(k.w)) c.push([]); });
  const o: K[][] = []; c.filter((p) => p.length).forEach((p) => {
    const q = o[o.length - 1]; if (q && /,$/.test(q[q.length - 1].w) && uz(q) + uz(p) < 34 && (uz(q) < 13 || uz(p) < 13)) { q.push(...p); return; }
    const n = Math.ceil(uz(p) / 40); if (n === 1) { o.push([...p]); return; }
    const h = uz(p) / n; let b: K[] = []; p.forEach((k, i) => { b.push(k); if (uz(b) >= h - 3 && uz(p.slice(i + 1)) > 8) { o.push(b); b = []; } }); if (b.length) o.push(b); });
  return o; })();
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.05 && t < Math.min((SAYFA[j + 1]?.[0].s ?? 99) - 0.05, j === SAYFA.length - 1 ? 99 : p[p.length - 1].e + 0.6)); if (i < 0) return null;
  const p = SAYFA[i], g = i ? ip(t, p[0].s - 0.05, p[0].s + 0.12, 0, 1) : 1;
  return <div style={{ position: "absolute", left: 90, right: 90, top: 1392, textAlign: "center", fontFamily: "Genis", fontSize: 58, lineHeight: 1.28, letterSpacing: "-.01em", opacity: g, textWrap: "balance" as never, textShadow: "0 2px 14px rgba(0,0,0,.85), 0 0 5px rgba(0,0,0,.5)" }}>
    {p.map((k, j) => <React.Fragment key={j}><span style={{ color: t >= k.s - 0.03 && t < (p[j + 1]?.s ?? k.e + 0.15) - 0.03 ? LIME : "white" }}>{j === p.length - 1 ? k.w.replace(/[.,:]$/, "") : k.w}</span>{j < p.length - 1 ? " " : ""}</React.Fragment>)}</div>;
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
    <Bilgi /><Altyazi />
    <div style={{ position: "absolute", left: 0, bottom: 0, height: 6, width: `${(t / SURE) * 100}%`, background: LIME, boxShadow: "0 0 18px rgba(200,255,0,.7)" }} />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 96, left: 56, height: 88 }} />
    {ses && <Audio src={s("miks.wav")} />}
  </AbsoluteFill>);
};
export const PrensComposition = () => <Composition id="Prens" component={Prens} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
