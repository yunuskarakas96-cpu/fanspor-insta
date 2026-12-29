// Arda Güler Maradona Ödülü. Tek nesne bütün açılışı taşır: altın heykel ekranda sabit kalır, elindeki kişi değişir.
// Gol sahnesi gerçek ölçülü 3B sahada (68,6 m) çekilir (araclar/arda_3b), sonra golün gerçek fotoğrafına bağlanır.
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./arda_kelimeler.json";
import OLCU from "./arda_olcu.json";

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Barlow", url: staticFile("BarlowCondensed-ExtraBoldItalic.ttf") });

const FPS = 60, SURE = 31.9, W = 1080, H = 1920;
const ALTIN = "#FFC93C", TURUNCU = "#FF541E", ZEMIN = "#05070D", KIRMIZI = "#E30A17";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const s = (p: string) => staticFile(`arda/${p}`);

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
const Toz: React.FC<{ n?: number; renk?: string; seed?: number; hiz?: number }> = ({ n = 26, renk = "white", seed = 0, hiz = 1 }) => {
  const t = useT();
  return <>{Array.from({ length: n }, (_, i) => { const a = rnd(i + seed), b = rnd(i * 3 + seed + 9), z = 0.4 + rnd(i * 7 + seed) * 1.6, y = ((b * 2100 - t * 70 * z * hiz) % 2100 + 2100) % 2100 - 90;
    return <div key={i} style={{ position: "absolute", left: a * W + Math.sin(t * 0.8 + i) * 24 * z, top: y, width: 5 * z, height: 5 * z, borderRadius: 9, background: renk, opacity: 0.15 + 0.4 * rnd(i * 11 + seed), filter: z > 1.5 ? "blur(3px)" : undefined }} />; })}</>;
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

/* ---------- 1. ödül elden ele (0 - 8.75): heykel ekranda sabit, sahibi değişir ---------- */
const K1 = 1.62, K2 = 2.7, K3 = 3.8, ISIK = 5.62;
const heykelX = (t: number) => t < K1 ? ip(t, 0, K1, 655, 610, E.lin) : t < K2 ? ip(t, K1 - 0.02, K1 + 0.36, 610, 300, E.io) - (t - K1) * 14 : ip(t, K2, K2 + 0.34, 285, 1235, E.io) + (t - K2) * 16;
const Eller: React.FC = () => {
  const t = useT(), x = heykelX(t), y = 1330, z = 1 + ((t < K1 ? t : t < K2 ? t - K1 : t - K2)) * 0.022, son = ip(t, K3 - 0.14, K3, 0, 1, E.lin);
  const ad = (yaz: string, a: number, c: number, yil: string) => <><Yuksel t={t} a={a} c={c} x={540} y={1075} b={yaz.length > 8 ? 188 : 226}>{yaz}</Yuksel><Yuksel t={t} a={a + 0.1} c={c} x={540} y={925} b={92} aile="Barlow" renk={ALTIN}>{yil}</Yuksel></>;
  return (<AbsoluteFill style={{ background: ZEMIN }}>
    {t < K1 && <Foto ad="ron" w={3000} ax={1220} ay={1400} x={x} y={y} k={z} />}
    {t >= K1 && t < K2 && <Foto ad="bel" w={3000} ax={1500} ay={1408} x={x} y={y} k={0.985 * z} />}
    {t >= K2 && <Foto ad="yam" w={3000} ax={2020} ay={1212} x={x} y={y} k={1.15 * z} />}
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.25) 0%, rgba(5,7,13,0) 20%, rgba(5,7,13,.05) 40%, rgba(5,7,13,.35) 62%, rgba(5,7,13,.88) 92%)" />
    {ad("RONALDO", -0.5, 1.42, "2023")}{ad("BELLINGHAM", K1, 2.5, "2024")}{ad("YAMAL", K2, 3.6, "2025")}
    <AbsoluteFill style={{ background: "#020308", opacity: son }} />
  </AbsoluteFill>);
};
const Turk: React.FC = () => {
  const t = useT(), u = t - K3, i = ip(t, ISIK, ISIK + 0.09, 0, 1, E.lin) * (t > ISIK + 0.13 && t < ISIK + 0.19 ? 0.35 : 1), p = ip(t, ISIK, 8.8, 0, 1, E.lin), g = ip(t, 7.62, 7.95, 0, 1, E.io);
  const cik = ip(t, 8.5, 8.78, 0, 1, E.in);
  return (<AbsoluteFill style={{ background: "#020308" }}><div style={{ position: "absolute", inset: 0, transform: `scale(${1 + cik * 1.6})`, transformOrigin: "50% 66%" }}>
    <Fon s="bg_mavi" k={1.12 + u * 0.012} o={0.1 + 0.9 * i} f={`brightness(${0.5 + i * 0.35})`} />
    <AbsoluteFill style={{ opacity: 1 - i, background: `radial-gradient(ellipse 60% 42% at 52% 40%, rgba(227,10,23,${ip(t, 4.4, 4.9, 0.12, 0.85)}), rgba(90,0,8,.25) 60%, transparent 80%)` }} />
    <Duman y={300} o={0.22} renk={i > 0.5 ? "#9FC0FF" : "#FF5560"} hiz={70} />
    <Kat s="smokin" ax={700} ay={0} x={585 - g * 14} y={-6} k={0.8 + p * 0.035} f={`brightness(${0.0 + 1.04 * i}) ${i < 0.5 ? "drop-shadow(0 0 3px rgba(255,90,100,.95)) drop-shadow(0 0 26px rgba(255,40,55,.75))" : "drop-shadow(0 20px 60px rgba(0,0,0,.55))"}`} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.35) 0%, rgba(5,7,13,0) 22%, rgba(5,7,13,.05) 42%, rgba(4,6,11,.7) 66%, rgba(4,6,11,1) 78%, rgba(4,6,11,1) 100%)" />
    <div style={{ position: "absolute", left: 40, top: 900, width: 1000, height: 800, background: "radial-gradient(ellipse at 50% 50%, rgba(255,190,70,.42), transparent 65%)", opacity: 0.6 + 0.2 * Math.sin(t * 3) }} />
    <Kat s="heykel" ax={309} ay={204} x={540} y={1352 - Math.sin(t * 1.6) * 6} k={1.02 + u * 0.012} f="drop-shadow(0 18px 40px rgba(0,0,0,.8)) drop-shadow(0 0 28px rgba(255,190,70,.35))" />
    <Toz n={22} renk="#FFDFA0" />
    <Yuksel t={t} a={3.86} c={5.5} x={540} y={250} b={120} aile="Barlow">ŞİMDİ İSE</Yuksel>
    {t < ISIK + 0.02 && <Cak t={t} a={4.52} x={540} y={1000} b={264} golge="0 0 70px rgba(227,10,23,.95), 0 14px 40px rgba(0,0,0,.8)">BİR TÜRK</Cak>}
    <Yuksel t={t} a={5.72} c={7.55} x={540} y={1000} b={132} renk={ALTIN}>MARADONA ÖDÜLÜ</Yuksel>
    {t > 7.62 && <Cak t={t} a={7.64} x={540} y={1000} b={206}>ARDA GÜLER</Cak>}
    <Yuksel t={t} a={7.8} x={540} y={836} b={92} aile="Barlow" renk={ALTIN}>2026</Yuksel>
  </div></AbsoluteFill>);
};

/* ---------- 2. aynı gece ikinci ödül (8.75 - 13.1) ---------- */
const Iki: React.FC = () => {
  const t = useT(), u = t - 8.75, gir = ip(t, 8.72, 9.05, 1.5, 1), yak = ip(t, 9.42, 10.0, 0, 1, E.io), k = (0.72 + yak * 0.5 + u * 0.012) * gir, ax = 1180 + (900 - 1180) * yak, ay = 1300 + (1230 - 1300) * yak;
  const cik = ip(t, 10.62, 10.95, 0, 1, E.io), n = yay(t, 9.5, 18, 0.55);
  return (<div style={{ position: "absolute", inset: 0, transform: `translateX(${-cik * 1080}px)` }}><AbsoluteFill style={{ overflow: "hidden", background: ZEMIN }}>
    <Foto ad="iki" w={2048} ax={ax} ay={ay} x={540} y={960} k={k} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.6) 0%, rgba(5,7,13,0) 26%, rgba(5,7,13,0) 60%, rgba(5,7,13,.92) 96%)" />
    <Yuksel t={t} a={8.82} c={9.45} x={540} y={250} b={150}>AYNI GECE</Yuksel>
    {t > 9.5 && <div style={{ transform: `translateY(${(1 - Math.min(1, n)) * 40}px)` }}><Cak t={t} a={9.5} x={300} y={1370} b={360} renk={ALTIN}>2.</Cak><Yuksel t={t} a={9.62} x={680} y={1400} b={230}>ÖDÜL</Yuksel></div>}
  </AbsoluteFill></div>);
};
const Sezon: React.FC = () => {
  const t = useT(), u = t - 10.62, g = ip(t, 10.62, 10.95, 0, 1, E.io), pan = ip(t, 10.8, 11.75, 0, 1, E.yum), c = ip(t, 12.86, 13.12, 0, 1, E.in);
  // önce golü yiyen kaleci, sonra kamera sevinen Arda'ya kayar
  return (<div style={{ position: "absolute", inset: 0, transform: `translateX(${(1 - g) * 1080}px)` }}><AbsoluteFill style={{ overflow: "hidden", background: ZEMIN }}>
    <Foto ad="elche" w={3030} ax={1080} ay={1000} x={560 - (1 - pan) * 1210} y={985} k={1.0 + u * 0.022 + c * 1.4} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.72) 0%, rgba(5,7,13,.0) 24%, rgba(5,7,13,.1) 46%, rgba(5,7,13,.92) 86%)" />
    <Yuksel t={t} a={11.3} x={540} y={1060} b={124}>SEZONUN</Yuksel>
    <Yuksel t={t} a={11.84} x={540} y={1225} b={196} renk={ALTIN}>EN GÜZEL</Yuksel>
    <Yuksel t={t} a={12.26} x={540} y={1420} b={176}>GOLÜ</Yuksel>
    <AbsoluteFill style={{ background: "#03060c", opacity: ip(t, 12.98, 13.12, 0, 1, E.lin) }} />
  </AbsoluteFill></div>);
};

/* ---------- 3. gol: 3B saha, gerçek ölçü (13.1 - 21.98) ---------- */
const VUR = 20.3, VAR = 21.98;
const Saha: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS, kare = Math.min(1319, Math.max(787, f)), u = Math.min(1, Math.max(0, (t - VUR) / (VAR - VUR)));
  const m0 = Math.min(1, u / 0.93), metre = Math.round(68 * (m0 + 0.1 * Math.sin(Math.PI * m0) * (1 - m0))), hud = ip(t, 17.12, 17.4, 0, 1), hc = ip(t, 18.5, 18.72, 0, 1, E.in), kal = ip(t, 19.02, 19.3, 0, 1);
  return (<AbsoluteFill style={{ background: "#03060c" }}>
    <Img src={s(`u3d/${String(kare).padStart(5, "0")}.jpg`)} style={{ position: "absolute", width: 1080, height: 1920, filter: "contrast(1.12) saturate(.86) brightness(1.02)" }} />
    <AbsoluteFill style={{ background: "#03060c", opacity: ip(t, 13.1, 13.3, 1, 0, E.lin) }} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.66) 0%, rgba(5,7,13,.12) 30%, rgba(5,7,13,0) 62%, rgba(5,7,13,.8) 98%)" />
    {/* maç künyesi */}
    <Yuksel t={t} a={13.3} c={14.2} x={540} y={250} b={108}>REAL MADRID - ELCHE</Yuksel><Yuksel t={t} a={13.5} c={14.2} x={540} y={385} b={78} aile="Barlow" renk={ALTIN}>14 MART 2026</Yuksel>
    <Yuksel t={t} a={14.34} c={16.7} x={540} y={250} b={175} renk={TURUNCU}>KENDİ</Yuksel><Yuksel t={t} a={14.64} c={16.7} x={540} y={440} b={175}>YARI SAHASI</Yuksel>
    {/* skor tabelası */}
    {t > 17.1 && hc < 1 && <div style={{ position: "absolute", left: 90, top: 300, width: 900, transform: `translateY(${(1 - hud) * -500 - hc * 700}px)` }}>
      <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", background: "rgba(8,11,20,.92)", border: "3px solid rgba(255,255,255,.16)", borderRadius: 30, padding: "18px 44px", height: 190, boxSizing: "border-box", boxShadow: "0 30px 80px rgba(0,0,0,.6)" }}>
        <Img src={s("real.png")} style={{ height: 146 }} /><span style={{ fontFamily: "Anton", fontSize: 150, lineHeight: 1, color: "white" }}>3 - 1</span><Img src={s("elche.png")} style={{ height: 146 }} /></div>
      <div style={{ margin: "18px auto 0", width: 330, background: TURUNCU, borderRadius: 24, textAlign: "center", fontFamily: "Anton", fontSize: 170, lineHeight: "210px", color: "white", transform: `scale(${1.4 - 0.4 * yay(t, 17.66, 18, 0.55)})`, opacity: t > 17.66 ? 1 : 0, boxShadow: "0 20px 60px rgba(255,84,30,.45)" }}>89'</div></div>}
    {/* kaleci önde */}
    {t > 19.0 && t < 20.12 && <div style={{ opacity: ip(t, 19.95, 20.12, 1, 0, E.lin) }}><Yaz x={540} y={330} b={235} style={{ transform: `translate(-50%,-50%) scale(${1.4 - 0.4 * kal})`, opacity: kal, textShadow: "0 12px 50px #000" }}>KALECİ</Yaz><Yuksel t={t} a={19.2} x={540} y={560} b={235} renk={KIRMIZI} golge="0 0 60px rgba(0,0,0,.9)">ÖNDE</Yuksel></div>}
    {/* metre sayacı */}
    {t > VUR && <><Yaz x={540} y={330} b={430} renk="white" style={{ fontVariantNumeric: "tabular-nums", textShadow: "0 0 60px rgba(255,84,30,.7), 0 14px 50px #000", transform: `translate(-50%,-50%) scale(${0.7 + 0.3 * ip(t, VUR, VUR + 0.25, 0, 1) + 0.12 * u})` }}>{metre}</Yaz><Yuksel t={t} a={VUR + 0.05} x={540} y={620} b={110} aile="Barlow" renk={ALTIN}>METRE</Yuksel></>}
  </AbsoluteFill>);
};

/* ---------- 4. golün gerçek fotoğrafı (21.98 - 23.1): ağdaki toptan çaresiz kaleciye ---------- */
const Gol: React.FC = () => {
  const t = useT(), u = t - VAR, a = ip(t, VAR, VAR + 0.75, 0, 1, Easing.bezier(0.5, 0, 0.1, 1)), k = 3.1 + (0.92 - 3.1) * a + u * 0.02;
  const top = [913, 503], kal = [1985, 1330], m = ip(t, VAR + 0.1, VAR + 0.8, 0, 1, E.io), cx = top[0] + (kal[0] - top[0]) * m, cy = top[1] + (kal[1] - top[1]) * m;
  return (<AbsoluteFill style={{ background: ZEMIN }}><Foto ad="gol" w={3441} ax={cx} ay={cy} x={540} y={760 + 330 * m} k={k} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.45) 0%, rgba(5,7,13,0) 34%, rgba(5,7,13,0) 60%, rgba(5,7,13,.9) 96%)" />
    <Cak t={t} a={22.0} x={540} y={330} b={350} renk={ALTIN} r={-3} golge="0 0 90px rgba(255,170,40,.6), 0 16px 50px rgba(0,0,0,.9)">GOOOL</Cak>
  </AbsoluteFill>);
};

/* ---------- 5. son 15 sezon: her top bir sezon, sonuncusu altın (23.1 - 26.3) ---------- */
const Rekor: React.FC = () => {
  const t = useT(), u = t - 23.06, g = ip(t, 23.04, 23.4, 0, 1), k = yay(t, 24.96, 17, 0.55), son = ip(t, 26.0, 26.32, 0, 1, Easing.bezier(0.6, 0, 0.9, 0.5));
  return (<AbsoluteFill style={{ background: ZEMIN }}>
    <Fon s="bg_altin" k={1.2 + u * 0.03} /><Duman y={300} o={0.28} renk={ALTIN} hiz={90} />
    <Kat s="bakis" ax={690} ay={0} x={560 + (1 - g) * 820} y={600 - u * 9} k={0.9 + u * 0.012} />
    <Duman y={900} o={0.4} renk="#FFB45A" hiz={150} k={1.1} /><Toz n={24} renk="#FFE3A0" />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.72) 0%, rgba(5,7,13,.12) 36%, rgba(5,7,13,0) 58%, rgba(5,7,13,.94) 92%)" />
    <Yuksel t={t} a={23.2} x={540} y={235} b={84} aile="Barlow">LALIGA'DA SON 15 SEZONUN</Yuksel>
    <Cak t={t} a={24.92} x={540} y={400} b={188} renk={ALTIN} golge="0 0 90px rgba(255,170,40,.6), 0 14px 40px rgba(0,0,0,.8)">EN UZAK GOLÜ</Cak>
    {Array.from({ length: 15 }, (_, i) => { const a = 23.72 + i * 0.055, d = t - a; if (d < 0) return null; const x = 106 + i * 62, y0 = 1420, T = 0.26, y = d < T ? y0 - 900 + 900 * (d / T) ** 2 : y0 - Math.abs(Math.sin(Math.min(1, (d - T) / 0.22) * Math.PI)) * 34, l = i === 14, b = l ? 62 + 150 * k : 62;
      if (l && son > 0) return null; return <Img key={i} src={s(l && k > 0.02 ? "altin.png" : "top.png")} style={{ position: "absolute", left: x - b / 2 - (l ? 40 * k : 0), top: y - b / 2 - (l ? 40 * k : 0), width: b, height: b, transform: `rotate(${i * 40 + (l ? k * 200 : d * 90)}deg)`, filter: l && k > 0.02 ? "drop-shadow(0 0 40px rgba(255,190,60,.9))" : "drop-shadow(0 10px 14px rgba(0,0,0,.7)) brightness(.8)" }} />; })}
    {son > 0 && <Img src={s("altin.png")} style={{ position: "absolute", left: 894 - 106 + (540 - 894) * son, top: 1380 - 106 + (960 - 1380) * son, width: 212, height: 212, transform: `scale(${Math.pow(14, son)}) rotate(${son * 160}deg)` }} />}
  </AbsoluteFill>);
};

/* ---------- 6. 21 yaşında: altın topun içinden çıkılır (26.32 - 28.2) ---------- */
const Yas: React.FC = () => {
  const t = useT(), u = t - 26.32, ac = ip(t, 26.32, 26.72, 0, 1, E.out), n = Math.round(ip(t, 26.6, 27.12, 0, 21, E.yum)), c = ip(t, 27.95, 28.25, 0, 1, E.io);
  return (<AbsoluteFill style={{ background: "#C98518" }}><div style={{ position: "absolute", inset: 0, clipPath: `circle(${ac * 1250}px at 540px 960px)`, transform: `translateY(${-c * 1920}px)` }}><AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Fon s="bg_gece" k={1.25 - u * 0.03} /><Duman y={500} o={0.24} renk="#8FB6FF" hiz={90} />
    <Yaz x={540} y={560} b={980} renk={ALTIN} style={{ opacity: ip(t, 26.6, 26.7, 0, 1, E.lin), textShadow: "0 0 120px rgba(255,170,40,.5)", transform: `translate(-50%,-50%) scale(${0.96 + u * 0.03})` }}>{n}</Yaz>
    <Kat s="portre" ax={590} ay={0} x={540} y={690 - u * 12} k={0.9 + u * 0.02} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.2) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,0) 58%, rgba(5,7,13,.95) 92%)" />
    <Yuksel t={t} a={27.2} x={540} y={1400} b={215}>YAŞINDA</Yuksel>
  </AbsoluteFill></div></AbsoluteFill>);
};

/* ---------- 7. soru + yorum kutusu (27.95 - son) ---------- */
const Final: React.FC = () => {
  const t = useT(), u = t - 27.95, g = ip(t, 27.95, 28.25, 0, 1, E.io), son = ip(t, 30.3, 30.62, 0, 1, E.io), tp = yay(t, 29.3, 13, 0.6), metin = "Bence ", tus = Math.floor(Math.max(0, (t - 30.7) / 0.07)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", transform: `translateY(${(1 - g) * 1920}px)` }}>
    <Fon s="bg_altin" k={1.2 + u * 0.015} f="brightness(.8)" /><Duman y={400} o={0.25} renk={ALTIN} hiz={60} />
    <Img src={s("altin.png")} style={{ position: "absolute", left: 540 - 430, top: 250, width: 860, height: 860, transform: `scale(${tp}) rotate(${u * 14}deg)`, filter: "drop-shadow(0 0 110px rgba(255,180,50,.6))" }} />
    <Kat s="isaret" ax={620} ay={0} x={560 - u * 5} y={610 - u * 8} k={0.98 + u * 0.016} f="drop-shadow(0 -10px 60px rgba(0,0,0,.55))" />
    <Toz n={26} renk="#FFE3A0" />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.78) 0%, rgba(5,7,13,.3) 26%, rgba(5,7,13,0) 44%, rgba(5,7,13,0) 62%, rgba(5,7,13,.94) 90%)" />
    <Yuksel t={t} a={28.5} x={540} y={200} b={118} aile="Barlow">ARDA BİR GÜN</Yuksel>
    <Yuksel t={t} a={29.32} x={540} y={365} b={186} renk={ALTIN}>BALLON D'OR</Yuksel>
    <Yuksel t={t} a={29.82} x={540} y={565} b={190}>ALIR MI?</Yuksel>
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
const SON_YAZI = 30.3;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < Math.min((SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04, p[p.length - 1].e + 0.45));
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.12, 0, 1), h = p.map((k) => k.w).join(" ").length;
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1592, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Anton", fontSize: h > 24 ? 62 : 72, lineHeight: 1.3, color: t >= k.s - 0.03 && t < k.e + 0.1 ? ALTIN : "white", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95), 0 0 6px rgba(0,0,0,.9)" }}>{k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr").replace("BELLİNGHAM", "BELLINGHAM").replace("LİGA", "LIGA")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
const VURUS: [number, number][] = [[4.52, 13], [VUR, 20], [22.0, 24]]; // tüm videoda yalnız 3 kamera vuruşu
export const Arda: React.FC<{ ses?: boolean }> = ({ ses = true }) => {
  const f = useCurrentFrame(), t = f / FPS; let x = 0, y = 0, z = 1;
  for (const [v, g] of VURUS) if (t >= v) { const d = t - v, e = Math.exp(-d * 11); x += Math.sin(d * 95) * g * e * 0.6; y += Math.cos(d * 80) * g * e; z += (g / 900) * e; }
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <AbsoluteFill style={{ transform: `translate(${x}px,${y}px) scale(${z + 0.004})` }}>
      <Cevir a={0} b={K3}><Eller /></Cevir><Cevir a={K3} b={8.78}><Turk /></Cevir>
      <Cevir a={8.72} b={10.96}><Iki /></Cevir><Cevir a={10.62} b={13.12}><Sezon /></Cevir>
      <Cevir a={13.12} b={VAR}><Saha /></Cevir><Cevir a={VAR} b={23.4}><Gol /></Cevir>
      {t >= 23.04 && t < 26.32 && <div style={{ position: "absolute", inset: 0, overflow: "hidden", clipPath: `polygon(${100 - ip(t, 23.04, 23.38, 0, 1, E.io) * 135}% 0, 100% 0, 100% 100%, ${135 - ip(t, 23.04, 23.38, 0, 1, E.io) * 135}% 100%)` }}><Rekor /></div>}
      <Cevir a={26.32} b={28.26}><Yas /></Cevir><Cevir a={27.95} b={99}><Final /></Cevir>
    </AbsoluteFill>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 70% at 50% 46%, transparent 55%, rgba(0,0,0,.45) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${s("gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.17 }} />
    <Altyazi />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 100, width: 110, opacity: 0.95 }} />
    {ses && <Audio src={s("miks.wav")} />}
  </AbsoluteFill>);
};
export const ArdaComposition = () => <Composition id="Arda" component={Arda} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
