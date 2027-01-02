// Futbolcuyu Tahmin Et 1 (Gece Stadı). Dış ses yok: her hareketin efekti araclar/tahmin_ses.py içinde aynı zaman dosyasından üretilir.
import React from "react";
import { AbsoluteFill, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import Z from "./tahmin_zaman.json";
import O from "./tahmin_olcu.json";

loadFont({ family: "Anton", url: staticFile("tahmin/Anton-Regular.ttf") });
loadFont({ family: "Barlow", url: staticFile("tahmin/BarlowCondensed-ExtraBoldItalic.ttf") });
const SN = Z.sayim, FPS = 60, W = 1080, H = 1920, BUZ = "#5CD6FF", ATES = "#FF541E";
const S = (n: string) => staticFile(`tahmin/${n}`);
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 18, z = 0.55) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const dar = (t: number, a: number, k = 9) => (t < a ? 0 : Math.exp(-(t - a) * k));
type P2 = [number, number];
type Tur = (typeof Z.turlar)[number];
const MX = 540, MY = 940;
const yer = (n: number): P2[] => Array.from({ length: n }, (_, i) => [i % 2 ? 850 : 230, n === 3 ? 560 + i * 330 : (n > 8 ? 450 : 480) + (i * (n > 8 ? 960 : 880)) / (n - 1)] as P2);
const bez = (a: P2, b: P2): [P2, P2, P2, P2] => { const g = b[0] > a[0] ? 1 : -1; return [[a[0] + g * 116, a[1] + 8], [a[0] + g * 300, a[1] + 10], [b[0] - g * 300, b[1] - 10], [b[0] - g * 128, b[1] - 6]]; };
const bn = (q: P2[], u: number): P2 => { const v = 1 - u; return [0, 1].map((k) => v * v * v * q[0][k] + 3 * v * v * u * q[1][k] + 3 * v * u * u * q[2][k] + u * u * u * q[3][k]) as P2; };
const topYol = (P: P2[], s: number): P2 => { const n = P.length - 1, x = Math.max(0, Math.min(n - 1e-6, s * n)), i = Math.floor(x), u = x - i, a = P[i], b = P[i + 1], g = b[0] > a[0] ? 1 : -1; return bn([a, [a[0] + g * 330, a[1]], [b[0] - g * 330, b[1]], b], u); };

const Duman: React.FC<{ t: number; y: number; hiz: number; o: number }> = ({ t, y, hiz, o }) => {
  const x = (((t * hiz) % 1600) + 1600) % 1600;
  return <div style={{ position: "absolute", left: -x - 200, top: y, width: 3400, height: 1200, backgroundImage: `url(${S("duman.png")})`, backgroundSize: "1600px 1200px", opacity: o }} />;
};
const Toz: React.FC<{ t: number }> = ({ t }) => <>{Array.from({ length: 34 }, (_, i) => { const z = 0.4 + rnd(i * 7) * 1.5, y = (((rnd(i * 3 + 9) * 2100 - t * 80 * z) % 2100) + 2100) % 2100 - 90;
  return <div key={i} style={{ position: "absolute", left: rnd(i) * W + Math.sin(t * 0.8 + i) * 26 * z, top: y, width: 6 * z, height: 6 * z, borderRadius: 9, background: "#bfeeff", opacity: 0.15 + 0.4 * rnd(i * 11) }} />; })}</>;
const Yuvar: React.FC<{ t: number; x: number; y: number; d: number; o?: number; hiz?: number }> = ({ t, x, y, d, o = 1, hiz = 1 }) => (
  <Img src={S(`top_${String((((Math.floor(t * 26 * hiz) % 24) + 24) % 24)).padStart(2, "0")}.png`)} style={{ position: "absolute", left: x - d / 2, top: y - d / 2, width: d, height: d, opacity: o }} />);
const Kat: React.FC<{ s: string; k: number; x?: number; y?: number; clip?: string; o?: number }> = ({ s, k, x = 0, y = 0, clip, o = 1 }) => (
  <Img src={S(s)} style={{ position: "absolute", left: MX - 750, top: MY - 770, width: 1500, height: 1950, maxWidth: "none", transformOrigin: "750px 770px", transform: `translate(${x}px,${y}px) scale(${k})`, clipPath: clip, opacity: o }} />);
// çarpışma: halka + kıvılcım
const Patlama: React.FC<{ t: number; a: number; x: number; y: number; r?: number; n?: number; renk?: string }> = ({ t, a, x, y, r = 700, n = 46, renk = BUZ }) => {
  const d = t - a; if (d < 0 || d > 1.1) return null; const p = ip(d, 0, 0.7, 0, 1);
  return (<svg width={W} height={H} style={{ position: "absolute", left: 0, top: 0 }}>
    <circle cx={x} cy={y} r={p * r} fill="none" stroke={renk} strokeWidth={26 * (1 - p) + 1} opacity={1 - p} />
    <circle cx={x} cy={y} r={p * r * 0.68} fill="none" stroke="white" strokeWidth={10 * (1 - p)} opacity={(1 - p) * 0.8} />
    {Array.from({ length: n }, (_, i) => { const an = rnd(i + a * 10) * 6.283, v = r * (0.5 + rnd(i * 3 + a)), q = ip(d, 0, 0.9, 0, 1), L = 70 * (1 - q) * (0.4 + rnd(i * 5)); const cx = x + Math.cos(an) * v * q, cy = y + Math.sin(an) * v * q + 260 * d * d;
      return <line key={i} x1={cx} y1={cy} x2={cx - Math.cos(an) * L} y2={cy - Math.sin(an) * L} stroke={i % 3 ? renk : "white"} strokeWidth={2 + 5 * rnd(i * 9)} strokeLinecap="round" opacity={(1 - q) * 1.3} />; })}
  </svg>);
};
const Yaz: React.FC<{ x: number; y: number; b: number; renk?: string; aile?: string; st?: React.CSSProperties; children: React.ReactNode }> = ({ x, y, b, renk = "white", aile = "Anton", st, children }) => (
  <div style={{ position: "absolute", left: x, top: y, fontFamily: aile, fontSize: b, lineHeight: 1.3, color: renk, whiteSpace: "nowrap", transform: "translate(-50%,-50%)", textShadow: "0 8px 34px rgba(0,0,0,.85)", ...st }}>{children}</div>);
const Maske: React.FC<{ t: number; a: number; c?: number; x: number; y: number; b: number; renk?: string }> = ({ t, a, c = 999, x, y, b, renk, children }: any) => {
  const p = ip(t, a, a + 0.4, 0, 1), q = ip(t, c, c + 0.22, 0, 1, E.in); if (t < a || q >= 1) return null;
  return <Yaz x={x} y={y} b={b} renk={renk} st={{ overflow: "hidden", padding: "0 20px" }}><span style={{ display: "inline-block", transform: `translateY(${(1 - p) * 115 - q * 115}%)` }}>{children}</span></Yaz>;
};

/* ---- bir tur ---- */
const TurS: React.FC<{ t: number; T: Tur; no: number }> = ({ t, T, no }) => {
  const N = T.t.length, P = yer(N), z = T.say + SN, vur = z + 0.2, son = !T.g, ses = (i: number) => T.ilk + i * T.ara, son0 = T.ilk + (N - 1) * T.ara;
  const s = (t - T.say) / SN, sayim = t >= T.say && t < z;
  const nokta: P2 = [MX - 450 + O.soru.nokta[0] / 1.5, MY - 620 + O.soru.nokta[1] / 1.5];
  const hedef: P2 = son ? nokta : [MX, MY + 40];
  const acik = !son && t >= vur;
  // siluet / oyuncu
  const nefes = 1 + Math.sin(t * 2.1) * 0.006, kalp = sayim ? 0.018 * Math.exp(-(((t - T.say) % 0.5) * 9)) : 0;
  const gir = no === 0 ? 1 : ip(t, T.bas, T.bas + 0.7, 0, 1), ks = (0.84 + 0.02 * ip(t, T.bas, z, 0, 1, E.lin)) * nefes + kalp;
  const buyu = acik ? 0.86 + 0.14 * yay(t, vur, 14, 0.6) + (t - vur) * 0.012 : ks;
  const icer = no === 0 ? ip(t, T.son - 0.62, T.son - 0.1, 0, 1, E.in) : 0, kk = buyu * (1 + icer * 7), ky = icer * -1900;   // formanın içine giriş
  const cy = son ? 0 : (1 - gir) * 240;
  // top
  const dogus = ip(t, T.say - 0.42, T.say, 0, 1, E.io), r0 = 92; let bx = P[0][0], by = P[0][1], bd = r0, bo = 0;
  if (son) { if (t < T.say) { const q = dogus, e = Math.sin(q * Math.PI); bx = nokta[0] + (P[0][0] - nokta[0]) * q; by = nokta[1] + (P[0][1] - nokta[1]) * q - e * 90; bd = 170 + (r0 - 170) * q; bo = 1; } }
  else if (t >= T.say - 0.42) { bx = -80 + (P[0][0] + 80) * dogus; by = P[0][1] - 260 * (1 - dogus) ** 2; bo = 1; }
  if (t >= T.say) { [bx, by] = topYol(P, s); bo = 1; }
  if (t >= z) { const q = ip(t, z, vur, 0, 1, E.in); bx = P[N - 1][0] + (hedef[0] - P[N - 1][0]) * q; by = P[N - 1][1] + (hedef[1] - P[N - 1][1]) * q - Math.sin(q * Math.PI) * 60; bd = r0 + ((son ? 170 : 210) - r0) * q; bo = !son && t >= vur ? 0 : 1; }
  if (son && t >= vur) { by = nokta[1] - Math.abs(Math.sin((t - vur) * 9)) * 70 * Math.exp(-(t - vur) * 3.4); bx = nokta[0]; bd = 170; }
  const gizle = acik ? ip(t, vur, vur + 0.3, 0, 1) : 0;
  const geri = Math.ceil(z - t), sp = sayim ? (t - T.say) % 1 : 0;
  return (<AbsoluteFill>
    {/* oyuncu */}
    {T.g && <>
      {!acik || t < vur + 0.5 ? <Kat s={`${T.g}_sil.png`} k={kk} y={cy} o={(no === 0 ? 1 : gir)} /> : null}
      {acik && <Kat s={`${T.g}_renk.png`} k={kk} y={ky} clip={t < vur + 0.6 ? `circle(${ip(t, vur, vur + 0.55, 0, 1500)}px at 750px 810px)` : undefined} />}
    </>}
    {son && <div style={{ position: "absolute", left: MX - 450, top: MY - 620, width: 900, height: 1300, transformOrigin: "450px 700px", transform: `scale(${(0.6 + 0.4 * yay(t, T.bas + 0.12, 14, 0.6)) * nefes + kalp + 0.10 * dar(t, vur, 7) + (t > vur ? 0.02 * Math.exp(-(((t - vur) % 0.9) * 7)) : 0)})`, opacity: ip(t, T.bas + 0.05, T.bas + 0.25, 0, 1) }}>
      <Img src={S("soru.png")} style={{ position: "absolute", width: 900, height: 1300 }} />
      <Img src={S("soru_t.png")} style={{ position: "absolute", width: 900, height: 1300, opacity: t < vur ? 0 : [1, 0.15, 1, 0.3, 1][Math.min(4, Math.floor((t - vur) * 16))] }} /></div>}
    <Duman t={t} y={900} hiz={70} o={0.42 * (1 - icer)} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(5,7,13,.72) 0%, rgba(5,7,13,0) 24%, rgba(5,7,13,0) 55%, rgba(5,7,13,.93) 84%)", opacity: 1 - icer }} />
    {/* oklar */}
    <svg width={W} height={H} style={{ position: "absolute", left: 0, top: 0, opacity: 1 - gizle }}>
      {P.slice(1).map((b, i) => { const a = ses(i + 1) - 0.3, p = ip(t, a, a + 0.3, 0, 1, E.io); if (p <= 0) return null; const q = bez(P[i], b), n = 40, L = Array.from({ length: n + 1 }, (_, j) => bn(q, (j / n) * p)), uc = L[n], on = L[n - 1], an = (Math.atan2(uc[1] - on[1], uc[0] - on[0]) * 180) / Math.PI;
        const d = "M" + L.map((v) => v[0].toFixed(1) + " " + v[1].toFixed(1)).join("L"), gec = s * (N - 1) - i, yan = Math.max(0, Math.min(1, gec)), ak = ((t * 0.9 + i * 0.37) % 1) * p, ap = bn(q, ak);
        return <g key={i}><path d={d} stroke={BUZ} strokeWidth={26} opacity={0.16} fill="none" strokeLinecap="round" /><path d={d} stroke={BUZ} strokeWidth={15} opacity={0.3} fill="none" strokeLinecap="round" /><path d={d} stroke="#e9faff" strokeWidth={7} fill="none" strokeLinecap="round" />
          {yan > 0 && <><path d={d} pathLength={1} strokeDasharray={`${yan} 2`} stroke={ATES} strokeWidth={24} opacity={0.35} fill="none" /><path d={d} pathLength={1} strokeDasharray={`${yan} 2`} stroke="#FFB08A" strokeWidth={9} fill="none" /></>}
          {yan <= 0 && p >= 1 && <circle cx={ap[0]} cy={ap[1]} r={9} fill="white" opacity={0.95} />}
          <path d="M-20 -21L16 0L-20 21L-10 0Z" fill={yan >= 1 ? "#FFB08A" : "white"} transform={`translate(${uc[0]} ${uc[1]}) rotate(${an})`} /></g>; })}
    </svg>
    {/* armalar */}
    {T.t.map(([ad, yil], i) => { const a = ses(i); if (t < a - 0.16) return null; const in1 = ip(t, a - 0.16, a, 0, 1, E.in), otur = 0.16 * dar(t, a, 10) * Math.cos((t - a) * 34), gz = T.say + (SN * i) / (N - 1), gecti = t >= gz && t < 900, vr = 0.2 * dar(t, gz, 8) + 0.12 * dar(t, son0 + 0.3, 8);
      const q = acik ? ip(t, vur + 0.12 + i * 0.045, vur + 0.62 + i * 0.045, 0, 1, E.io) : 0, hx = MX + (i - (N - 1) / 2) * Math.min(138, 910 / (N - 1)), x = P[i][0] + (hx - P[i][0]) * q, y = P[i][1] + (1690 - P[i][1]) * q - Math.sin(q * Math.PI) * 60;
      const k = (3.2 - 2.2 * in1 - (t >= a ? otur : 0) + vr) * (N > 8 ? 0.8 : 1) * (1 - (N > 8 ? 0.42 : N > 7 ? 0.47 : 0.42) * q), sal = Math.sin(t * 1.7 + i * 1.3) * 5 * (1 - q), yl = yay(t, a + 0.1, 22, 0.55);
      return <div key={i} style={{ position: "absolute", left: x - 150, top: y - 150 + sal, width: 300, height: 300, transform: `scale(${k})`, opacity: in1 * (1 - (no === 0 ? ip(t, T.son - 0.62, T.son - 0.4, 0, 1) : 0)) }}>
        <Img src={S(`${ad}${gecti && !acik ? "_t" : ""}.png`)} style={{ position: "absolute", width: 300, height: 300 }} />
        <div style={{ position: "absolute", left: 150, top: 250, transform: `translate(-50%,-50%) scale(${yl * (1 - q)})`, fontFamily: "Barlow", fontSize: 48, lineHeight: 1, color: "white", background: "#05070D", border: `3px solid ${gecti ? ATES : BUZ}`, borderRadius: 10, padding: "5px 17px 8px" }}>{yil}</div></div>; })}
    {T.t.map((_, i) => <Patlama key={i} t={t} a={ses(i)} x={P[i][0]} y={P[i][1]} r={230} n={14} />)}
    {/* top izi + top */}
    {sayim && [5, 4, 3, 2, 1].map((j) => { const q = topYol(P, s - j * 0.008 * (4 / N)); return s - j * 0.008 > 0 ? <div key={j} style={{ position: "absolute", left: q[0] - 40, top: q[1] - 40, width: 80, height: 80, borderRadius: 80, background: ATES, opacity: 0.32 - j * 0.05 }} /> : null; })}
    {bo > 0 && <Yuvar t={t} x={bx} y={by} d={bd} o={son ? ip(t, T.bas, T.bas + 0.05, 0, 1) : 1} hiz={son && t > vur + 0.9 ? 0.25 : 1.1} />}
    {/* takımlar gelirken alt yazı */}
    {t > son0 + 0.3 && t < T.say && <Yaz x={MX} y={1620} b={150} st={{ transform: `translate(-50%,-50%) scale(${(2 - yay(t, son0 + 0.3, 20, 0.6)) * (1 - ip(t, T.say - 0.14, T.say, 0, 1, E.in))})`, opacity: ip(t, son0 + 0.3, son0 + 0.38, 0, 1) }}>KİM BU?</Yaz>}
    {t > T.ilk - 0.35 && t < son0 + 0.3 && <Yaz x={MX} y={1620} b={78} aile="Barlow" renk={BUZ} st={{ transform: `translate(-50%,-50%) translateX(${(1 - yay(t, T.ilk - 0.35, 16, 0.65)) * -900 + ip(t, son0 + 0.1, son0 + 0.3, 0, 1, E.in) * 1000}px)` }}>{no + 1}. FUTBOLCU {t >= T.ilk && <span style={{ color: "white" }}>· {Math.min(N, Math.floor((t - T.ilk) / T.ara) + 1)} TAKIM</span>}</Yaz>}
    {/* sayaç */}
    {sayim && <><Yaz x={MX} y={1545} b={54} aile="Barlow" renk="#bfeeff">SÜREN DOLUYOR</Yaz>
      <Yaz x={MX} y={1675} b={210} renk={geri <= 2 ? ATES : "white"} st={{ transform: `translate(-50%,-50%) scale(${1 + 0.75 * Math.exp(-sp * 13)}) rotate(${(geri % 2 ? 1 : -1) * 5 * Math.exp(-sp * 9)}deg)`, opacity: Math.min(1, sp * 14 + 0.2) }}>{geri}</Yaz></>}
    {/* cevap */}
    <Patlama t={t} a={vur} x={hedef[0]} y={hedef[1]} r={son ? 620 : 1050} n={son ? 40 : 80} renk={son ? ATES : BUZ} />
    {T.ad && acik && icer < 0.5 && <>
      <Maske t={t} a={vur + 0.22} c={no === 0 ? T.son - 0.7 : 99} x={MX} y={/[ÖÜİÄÁ]/.test(T.ad[1].replace(/İ/g, "")) ? 1318 : 1345} b={110} {...({ children: T.ad[0] } as any)} />
      <Yaz x={MX} y={1505} b={Math.min(212, 1650 / T.ad[1].length)} renk={BUZ} st={{ transform: `translate(-50%,-50%) scale(${2.4 - 1.4 * yay(t, vur + 0.36, 20, 0.65)})`, opacity: ip(t, vur + 0.36, vur + 0.44, 0, 1) * (1 - (no === 0 ? ip(t, T.son - 0.62, T.son - 0.45, 0, 1) : 0)) }}>{T.ad[1]}</Yaz></>}
    {/* başlık */}
    {no === 1 && <Maske t={t} a={T.bas + 0.3} c={vur} x={MX} y={302} b={96} {...({ children: "FUTBOLCUYU TAHMİN ET" } as any)} />}
    {son && <Maske t={t} a={T.bas + 0.3} x={MX} y={302} b={96} {...({ children: "SON FUTBOLCU: EN ZORU" } as any)} />}
    {son && t > vur + 0.55 && <Kutu t={t} a={vur + 0.55} />}
  </AbsoluteFill>);
};
const METIN = "Cevabı yoruma yaz";
const Kutu: React.FC<{ t: number; a: number }> = ({ t, a }) => { const p = yay(t, a, 15, 0.65), n = Math.max(0, Math.min(METIN.length, Math.floor((t - a - 0.45) / 0.055))), b = a + 0.45 + METIN.length * 0.055 + 0.15, vr = dar(t, b, 8) + dar(t, b + 0.9, 8);
  return <div style={{ position: "absolute", left: 120, top: 1560 + (1 - p) * 420, width: 840, height: 136, borderRadius: 70, background: "white", display: "flex", alignItems: "center", padding: "0 24px", gap: 22, boxShadow: "0 20px 60px rgba(0,0,0,.6)", transform: `scale(${1 + 0.05 * vr})` }}>
    <Img src={S("logo.png")} style={{ height: 96 }} /><span style={{ flex: 1, fontFamily: "Barlow", fontSize: 66, color: "#10131c", whiteSpace: "pre" }}>{METIN.slice(0, n)}<span style={{ color: "#1C8CFF", opacity: Math.floor(t * 4) % 2 }}>|</span></span>
    <div style={{ width: 96, height: 96, borderRadius: 99, background: "#1C8CFF", display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${1 + 0.25 * vr})` }}><svg width={48} height={48} viewBox="0 0 24 24"><path d="M12 20V5M5 11.5 12 4.5l7 7" stroke="white" strokeWidth={3.2} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg></div></div>; };

const Tahmin: React.FC = () => {
  const t = useCurrentFrame() / FPS, [A, B, C] = Z.turlar;
  // kamera: yalnız üç büyük anda sarsıntı
  const hits = [A.say + SN + 0.2, B.say + SN + 0.2, C.say + SN + 0.2], h = hits.reduce((s, a) => s + dar(t, a, 8), 0), sx = Math.sin(t * 95) * 11 * h, sy = Math.cos(t * 81) * 11 * h;
  // projektörler: 0.05 sol, 0.30 sağ; geri sayımda her saniye biraz kararır, vuruşta geri gelir
  const kr = Z.turlar.reduce((m, T) => { const z = T.say + SN + 0.2; return t >= T.say && t < z ? (0.52 * Math.min(SN, Math.floor(t - T.say) + 1)) / SN : m; }, 0);
  const yan = (a: number) => (t < a ? 0 : [1, 0.25, 1, 0.5, 1][Math.min(4, Math.floor((t - a) * 24))]), sol = yan(0.03), sag = yan(0.27);
  // açılış başlığı tek satıra iner
  const m = ip(t, 1.22, 1.66, 0, 1, E.io), zA = A.say + SN + 0.2;
  const sl = (a: number) => yay(t, a, 20, 0.62);
  // 1→2: forma ekranı kaplar, çapraz ikiye ayrılır
  const ayr = ip(t, A.son - 0.13, A.son + 0.3, 0, 1, E.io), ilkT = t < A.son + 0.31, tp = C.bas + 0.02, topG = ip(t, tp - 0.6, tp, 0, 1, (x) => x ** 1.5), topK = ip(t, tp, tp + 0.5, 0, 1);
  const nokta: P2 = [MX - 450 + O.soru.nokta[0] / 1.5, MY - 620 + O.soru.nokta[1] / 1.5];
  const zemin = (<><Img src={S("bg_kapali.jpg")} style={{ position: "absolute", left: -60, top: -90, width: 1200, height: 2120 }} />
    <Img src={S("bg.jpg")} style={{ position: "absolute", left: -60, top: -90, width: 1200, height: 2120, opacity: sol * (1 - kr), clipPath: "inset(0 50% 0 0)" }} />
    <Img src={S("bg.jpg")} style={{ position: "absolute", left: -60, top: -90, width: 1200, height: 2120, opacity: sag * (1 - kr), clipPath: "inset(0 0 0 50%)" }} />
    <AbsoluteFill style={{ background: "radial-gradient(closest-side at 50% 47%, rgba(92,214,255,.5), rgba(92,214,255,0))", opacity: (0.75 + 0.2 * Math.sin(t * 1.6)) * sag * (1 - kr) }} />
    {[-1, 1].map((g) => <div key={g} style={{ position: "absolute", left: g < 0 ? -40 : 1000, top: 610, width: 120, height: 1500, transformOrigin: "50% 0", transform: `rotate(${g * (-34 + 14 * Math.sin(t * 0.9 + g))}deg)`, background: "linear-gradient(180deg, rgba(190,238,255,.5), rgba(92,214,255,0) 75%)", clipPath: "polygon(38% 0, 62% 0, 100% 100%, 0 100%)", opacity: (g < 0 ? sol : sag) * 0.55 * (1 - kr) }} />)}
    <Duman t={t} y={330} hiz={-45} o={0.3} /></>);
  const birinci = (<AbsoluteFill><TurS t={t} T={A} no={0} /></AbsoluteFill>);
  return (<AbsoluteFill style={{ backgroundColor: "#05070D", overflow: "hidden" }}>
    <AbsoluteFill style={{ transform: `translate(${sx}px,${sy}px) scale(${1.012 + 0.022 * h})` }}>
      <AbsoluteFill style={{ transform: `scale(${1.02 + 0.02 * Math.sin(t * 0.35)})` }}>{zemin}</AbsoluteFill>
      {t >= B.bas && t < tp + 0.02 && <TurS t={t} T={B} no={1} />}
      {t >= C.bas && <TurS t={t} T={C} no={2} />}
      {/* açılışta yandaki gizli oyuncular */}
      {t < 2 && <><Kat s={Z.yanSil} k={0.5} x={-330 - m * 700 - (1 - ip(t, 0.05, 0.5, 0, 1)) * 200} y={-150} o={sol} />
        <Img src={S("soru.png")} style={{ position: "absolute", left: 640 + m * 700 + (1 - ip(t, 0.28, 0.7, 0, 1)) * 200, top: 320, width: 470, height: 679, opacity: sag }} />{t > 0.27 && <Yuvar t={t} x={640 + 470 * (O.soru.nokta[0] / 1350) + m * 700 + (1 - ip(t, 0.28, 0.7, 0, 1)) * 200} y={320 + 679 * (O.soru.nokta[1] / 1950)} d={90} />}</>}
      {ilkT && (t < A.son - 0.11 ? birinci : <>
        <AbsoluteFill style={{ clipPath: "polygon(0 0,1080px 0,1080px 800px,0 1120px)", transform: `translate(${ayr * 300}px,${-ayr * 1250}px)` }}>{birinci}</AbsoluteFill>
        <AbsoluteFill style={{ clipPath: "polygon(0 1120px,1080px 800px,1080px 1920px,0 1920px)", transform: `translate(${-ayr * 300}px,${ayr * 1250}px)` }}>{birinci}</AbsoluteFill></>)}
      {/* başlık: iki satırdan tek satıra */}
      {t < 1.8 && <>
        <Yaz x={MX} y={1050} b={92} aile="Barlow" renk="#dff6ff" st={{ transform: `translate(-50%,-50%) translateX(${(1 - ip(t, 0.05, 0.35, 0, 1)) * -900 + ip(t, 1.45, 1.7, 0, 1, E.in) * -1100}px)` }}>BU 3 FUTBOLCUDAN</Yaz>
        <Yaz x={MX} y={1222} b={(840 / O.t3) * 100 > 250 ? 250 : (840 / O.t3) * 100} st={{ transform: `translate(-50%,-50%) translateY(${ip(t, 1.45, 1.72, 0, 1, E.in) * 900}px) scale(${2.2 - 1.2 * sl(0.32)})`, opacity: ip(t, 0.32, 0.4, 0, 1) }}>KAÇINI</Yaz>
        <Yaz x={MX} y={1530} b={(840 / O.t4) * 100 > 230 ? 230 : (840 / O.t4) * 100} renk={BUZ} st={{ transform: `translate(-50%,-50%) translateY(${ip(t, 1.42, 1.69, 0, 1, E.in) * 900}px) scale(${2.2 - 1.2 * sl(0.62)})`, opacity: ip(t, 0.62, 0.7, 0, 1) }}>BİLİRSİN?</Yaz></>}
      <Maske t={t} a={1.62} c={zA} x={MX} y={302} b={96} {...({ children: "FUTBOLCUYU TAHMİN ET" } as any)} />
      <Patlama t={t} a={0.7} x={MX} y={1530} r={620} n={36} />
      {/* 2→3: top kameraya gelir, soru işaretinin noktası olur */}
      {t >= tp - 0.6 && t < tp + 0.5 && (t < tp ? <Yuvar t={t} x={1500 + (MX - 1500) * topG} y={300 + (MY - 300) * topG} d={60 + 2700 * topG ** 2.6} hiz={0.8} /> : <Yuvar t={t} x={MX + (nokta[0] - MX) * topK} y={MY + (nokta[1] - MY) * topK} d={2760 + (170 - 2760) * topK} hiz={0.8} />)}
      <Toz t={t} />
    </AbsoluteFill>
    {/* tur göstergesi */}
    {[0, 1, 2].map((i) => { const ak = t < A.son ? 0 : t < tp ? 1 : 2; return <div key={i} style={{ position: "absolute", left: MX - 135 + i * 96, top: 134, width: 78, height: 12, borderRadius: 6, background: i <= ak ? BUZ : "rgba(255,255,255,.25)", boxShadow: i === ak ? `0 0 24px ${BUZ}` : undefined, opacity: ip(t, 1.5, 1.8, 0, 1) }} />; })}
    <Img src={S("logo.png")} style={{ position: "absolute", left: 65, top: 84, width: 110 }} />
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%)" }} />
    <Img src={S("gren.png")} style={{ position: "absolute", left: -(rnd(Math.floor(t * 30)) * 200), top: -(rnd(Math.floor(t * 30) + 50) * 200), width: 1400, height: 2200, mixBlendMode: "overlay", opacity: 0.17 }} />
  </AbsoluteFill>);
};
export const TahminComposition: React.FC = () => <Composition id="Tahmin" component={Tahmin} width={W} height={H} fps={FPS} durationInFrames={Math.round(Z.sure * FPS)} />;
