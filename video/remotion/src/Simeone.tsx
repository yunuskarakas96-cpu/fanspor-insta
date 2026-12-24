// Simeone 15 yıldır aynı kulübede: 825 maç, 8 kupa. Shorts standardı (Ucl.tsx yöntemi): her geçiş görüntüdeki bir nesneyle, rakamlar nesneyle.
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./simeone_kelimeler.json";
import OLCU from "./simeone_olcu.json";

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Barlow", url: staticFile("BarlowCondensed-ExtraBoldItalic.ttf") });

const FPS = 60, SURE = 28.2, W = 1080, H = 1920;
const ALTIN = "#FFC23A", KIRMIZI = "#FF3B4E", BUZ = "#7FD8FF", ZEMIN = "#05070D", KREM = "#F6F0E2";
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
type Ad = "kenar" | "profil" | "facepalm" | "uzgun" | "havada";
const Kat: React.FC<{ s: Ad; ax: number; ay: number; x: number; y: number; k: number; r?: number; f?: string; o?: number }> = ({ s, ax, ay, x, y, k, r = 0, f, o = 1 }) => {
  const [, , w, h] = OLCU[s] as number[];
  return <Img src={staticFile(`sim/${s}.png`)} style={{ position: "absolute", left: 0, top: 0, width: w, height: h, maxWidth: "none", transformOrigin: `${ax}px ${ay}px`,
    transform: `translate(${x - ax}px, ${y - ay}px) rotate(${r}deg) scale(${k})`, filter: f, opacity: o }} />;
};
const Fon: React.FC<{ s: string; k?: number; x?: number; y?: number; o?: number; f?: string }> = ({ s, k = 1.06, x = 0, y = 0, o = 1, f }) => (
  <Img src={staticFile(`sim/${s}.jpg`)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transform: `translate(${x}px, ${y}px) scale(${k})`, opacity: o, filter: f }} />);
const Duman: React.FC<{ y: number; hiz?: number; o?: number; renk?: string; k?: number }> = ({ y, hiz = 40, o = 0.3, renk = "white", k = 1.4 }) => {
  const t = useT();
  return <div style={{ position: "absolute", left: -300, top: y, width: 1700, height: 1200, backgroundColor: renk, opacity: o, transform: `scale(${k})`, WebkitMaskPosition: `${-t * hiz}px 0px`,
    WebkitMaskImage: `url(${staticFile("sim/duman.png")})`, WebkitMaskSize: "3200px 1200px", WebkitMaskRepeat: "repeat-x" }} />;
};
const Toz: React.FC<{ n?: number; renk?: string; seed?: number; hiz?: number }> = ({ n = 26, renk = "white", seed = 0, hiz = 1 }) => {
  const t = useT();
  return <>{Array.from({ length: n }, (_, i) => { const a = rnd(i + seed), b = rnd(i * 3 + seed + 9), z = 0.4 + rnd(i * 7 + seed) * 1.6;
    const y = ((b * 2100 - t * 70 * z * hiz) % 2100 + 2100) % 2100 - 90;
    return <div key={i} style={{ position: "absolute", left: a * W + Math.sin(t * 0.8 + i) * 24 * z, top: y, width: 5 * z, height: 5 * z, borderRadius: 9, background: renk, opacity: 0.15 + 0.4 * rnd(i * 11 + seed), filter: z > 1.5 ? "blur(3px)" : undefined }} />; })}</>;
};
const Golge: React.FC<{ g?: string }> = ({ g }) => <AbsoluteFill style={{ background: g ?? "linear-gradient(180deg, rgba(5,7,13,.6) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,0) 58%, rgba(5,7,13,.9) 100%)" }} />;
const Yaz: React.FC<{ x: number; y: number; b: number; renk?: string; aile?: string; style?: React.CSSProperties; children: React.ReactNode }> = ({ x, y, b, renk = "white", aile = "Anton", style, children }) => (
  <div style={{ position: "absolute", left: x, top: y, fontFamily: aile, fontSize: b, lineHeight: 1, color: renk, whiteSpace: "nowrap", transform: "translate(-50%,-50%)", letterSpacing: aile === "Anton" ? -b * 0.012 : 1, ...style }}>{children}</div>);
const Yuksel: React.FC<{ t: number; a: number; x: number; y: number; b: number; renk?: string; aile?: string; c?: number; golge?: string; children: React.ReactNode }> = ({ t, a, x, y, b, renk, aile, c, golge = "0 10px 40px rgba(0,0,0,.75)", children }) => {
  const p = ip(t, a, a + 0.42, 0, 1), q = c ? ip(t, c, c + 0.22, 0, 1, E.in) : 0;
  return <Yaz x={x} y={y} b={b} renk={renk} aile={aile} style={{ overflow: "hidden", padding: `${b * 0.16}px ${b * 0.1}px`, opacity: t < a || q >= 1 ? 0 : 1 }}>
    <span style={{ display: "inline-block", transform: `translateY(${(1 - p) * 125 - q * 125}%) rotate(${(1 - p) * 5}deg)`, transformOrigin: "0 100%", textShadow: golge }}>{children}</span></Yaz>;
};

const Cevir: React.FC<{ a: number; b: number; children: React.ReactNode }> = ({ a, b, children }) => { const t = useT(); return t >= a - 1e-6 && t < b ? <AbsoluteFill>{children}</AbsoluteFill> : null; };
const Kupa: React.FC<{ x: number; y: number; h: number; ton?: "altin" | "gumus"; bos?: boolean; o?: number; r?: number; g?: number; id: string }> = ({ x, y, h, ton = "altin", bos, o = 1, r = 0, g = 0, id }) => {
  const c = ton === "altin" ? ["#FFF3C4", "#FFC23A", "#9A5B08"] : ["#FFFFFF", "#B9C6D8", "#4E5B70"];
  const d = bos ? { fill: "rgba(255,255,255,.03)", stroke: "rgba(200,225,255,.75)", strokeWidth: 2.2, strokeDasharray: "6 5" } : { fill: `url(#k${id})` };
  return <svg width={h * 0.8} height={h} viewBox="0 0 80 100" style={{ position: "absolute", left: x - h * 0.4, top: y - h, opacity: o, transform: `rotate(${r}deg)`, transformOrigin: "50% 100%", overflow: "visible", filter: bos ? undefined : `drop-shadow(0 ${h * 0.05}px ${h * 0.07}px rgba(0,0,0,.6))${g ? ` drop-shadow(0 0 ${g}px ${c[1]})` : ""}` }}>
    <defs><linearGradient id={`k${id}`} x1="0" x2="1"><stop offset="0" stopColor={c[2]} /><stop offset=".28" stopColor={c[0]} /><stop offset=".55" stopColor={c[1]} /><stop offset="1" stopColor={c[2]} /></linearGradient></defs>
    <path d="M20 14C2 12 4 40 27 46M60 14C78 12 76 40 53 46" fill="none" stroke={bos ? "rgba(200,225,255,.75)" : c[1]} strokeWidth={bos ? 2.2 : 5} strokeDasharray={bos ? "6 5" : undefined} />
    <path d="M18 5H62C62 36 56 54 44 59L45 76H35L36 59C24 54 18 36 18 5Z" {...d} /><path d="M27 76H53L57 87H23Z" {...d} /><path d="M18 87H62V98H18Z" {...d} />
    {!bos && <path d="M25 9C26 32 30 44 36 50" stroke="rgba(255,255,255,.75)" strokeWidth={3} fill="none" strokeLinecap="round" />}
  </svg>;
};

/* ---------- 1. açılış: takvim yaprakları 2011-2026 uçar, 825 top dolar (0 - 3.6) ---------- */
const KOL = 25, SAT = 33, HUC = 40; // 25 x 33 = 825 top
const Top825: React.FC<{ n: number }> = ({ n }) => {
  const tam = Math.floor(n / KOL), art = n % KOL, bg = { backgroundImage: "radial-gradient(circle at 38% 34%, #fff 0 9%, #FF6B78 22%, #D3122B 36%, rgba(80,0,10,.9) 41%, transparent 43%)", backgroundSize: `${HUC}px ${HUC}px` };
  return <div style={{ position: "absolute", left: 40, top: 300, width: KOL * HUC, height: SAT * HUC }}>
    <div style={{ position: "absolute", left: 0, bottom: 0, width: KOL * HUC, height: tam * HUC, ...bg }} />
    {art > 0 && <div style={{ position: "absolute", left: 0, bottom: tam * HUC, width: art * HUC, height: HUC, ...bg }} />}
  </div>;
};
const Yaprak: React.FC<{ yil: number; x: number; y: number; r?: number; ry?: number; o?: number; k?: number }> = ({ yil, x, y, r = 0, ry = 0, o = 1, k = 1 }) => (
  <div style={{ position: "absolute", left: x - 330, top: y - 200, width: 660, height: 400, opacity: o, transform: `perspective(1600px) rotate(${r}deg) rotateX(${ry}deg) scale(${k})`, transformOrigin: "50% 0%", background: KREM, borderRadius: 20, overflow: "hidden", boxShadow: "0 30px 70px rgba(0,0,0,.55)" }}>
    <div style={{ height: 74, background: "#C8102E", display: "flex", alignItems: "center", justifyContent: "space-around", padding: "0 90px" }}>{[0, 1, 2, 3].map((i) => <div key={i} style={{ width: 26, height: 26, borderRadius: 99, background: "rgba(0,0,0,.45)" }} />)}</div>
    <div style={{ textAlign: "center", fontFamily: "Anton", fontSize: 262, lineHeight: "318px", color: "#14161D" }}>{yil}</div></div>);
const Acilis: React.FC = () => {
  const t = useT(), adim = 0.066, i0 = Math.min(15, Math.max(0, Math.floor(t / adim))), n = Math.round(825 * ip(t, 1.1, 2.1, 0, 1, Easing.bezier(0.3, 0, 0.4, 1)));
  const cik = ip(t, 1.02, 1.3, 0, 1, E.in), tek = yay(t, 2.62, 17, 0.6), dal = ip(t, 3.2, 3.6, 0, 1, Easing.bezier(0.7, 0, 0.9, 0.6));
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Fon s="metro2" k={1.1 + t * 0.02} f="brightness(.5) saturate(1.1)" /><Duman y={500} o={0.2} renk="#FF9AA5" />
    {n > 0 && <div style={{ opacity: 1 - 0.75 * ip(t, 2.5, 2.75, 0, 1) }}><Top825 n={n} /></div>}
    <div style={{ transform: `translateY(${-cik * 900}px)` }}><Yaprak yil={2011 + i0} x={540} y={400} />
      {Array.from({ length: 15 }, (_, i) => { const d = t - (i + 1) * adim; if (d < 0 || d > 0.6) return null; const s = i % 2 ? 1 : -1;
        return <Yaprak key={i} yil={2011 + i} x={540 + s * d * (900 + 500 * rnd(i))} y={400 - d * 500 + d * d * 2600} r={s * d * 130} ry={d * 120} o={1 - Math.max(0, (d - 0.4) * 5)} />; })}</div>
    <Kat s="kenar" ax={380} ay={0} x={560 - dal * 60} y={560 - t * 14 - dal * 1500} k={(0.8 + t * 0.02) * Math.pow(9, dal)} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.35) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,0) 62%, rgba(5,7,13,.92) 100%)" />
    {t < 1.1 && <Yuksel t={t} a={0.46} x={540} y={1380} b={230} renk={ALTIN}>15 YIL</Yuksel>}
    {t >= 1.1 && t < 2.62 && <><Yaz x={540} y={330} b={330} renk="white" style={{ textShadow: "0 0 70px rgba(255,40,60,.9), 0 12px 40px rgba(0,0,0,.8)", transform: `translate(-50%,-50%) scale(${1 + 0.1 * Math.exp(-Math.max(0, t - 2.1) * 9) * (t > 2.1 ? 1 : 0)})` }}>{n}</Yaz>
      <Yuksel t={t} a={2.06} x={540} y={1400} b={200} renk={ALTIN}>MAÇ</Yuksel></>}
    {t >= 2.62 && <Yaz x={540} y={330} b={250} renk={ALTIN} style={{ opacity: 1 - dal, transform: `translate(-50%,-50%) scale(${1.7 - 0.7 * tek})`, textShadow: "0 12px 50px rgba(0,0,0,.9)" }}>TEK KULÜP</Yaz>}
    <AbsoluteFill style={{ background: "#07080C", opacity: ip(t, 3.45, 3.58, 0, 1, E.lin) }} />
  </AbsoluteFill>);
};

/* ---------- 2. Türkiye'de asla: çapraz ikiye bölünerek açılır (3.55 - 6.2) ---------- */
const TrIc: React.FC = () => {
  const t = useT(), u = t - 3.55, s = yay(t, 4.42, 19, 0.6);
  return (<AbsoluteFill style={{ background: "#07080C", overflow: "hidden" }}>
    <div style={{ opacity: ip(t, 3.55, 3.85, 0, 1) }}><Fon s="bg_kirmizi" k={1.3 - u * 0.03} /><Duman y={600} o={0.3} renk="#FF6B6B" hiz={110} /></div>
    <Kat s="facepalm" ax={400} ay={0} x={560 - u * 16} y={640} k={0.8 + u * 0.02} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.7) 0%, rgba(5,7,13,.05) 45%, rgba(5,7,13,0) 60%, rgba(5,7,13,.92) 100%)" />
    <Yuksel t={t} a={3.8} x={540} y={285} b={165}>TÜRKİYE'DE</Yuksel>
    <Yaz x={540} y={510} b={320} renk={ALTIN} style={{ opacity: t < 4.42 ? 0 : 1, transform: `translate(-50%,-50%) rotate(-3deg) scale(${1.9 - 0.9 * s})`, textShadow: "0 0 80px rgba(255,170,40,.5), 0 14px 40px rgba(0,0,0,.8)" }}>ASLA</Yaz>
  </AbsoluteFill>);
};
const Turkiye: React.FC = () => {
  const t = useT(), ac = ip(t, 5.7, 6.2, 0, 1, E.io); if (ac <= 0) return <TrIc />;
  return <>{["polygon(0 0,100% 0,100% 38%,0 62%)", "polygon(0 62%,100% 38%,100% 100%,0 100%)"].map((c, i) => <div key={i} style={{ position: "absolute", inset: 0, clipPath: c, transform: `translate(${(i ? -1 : 1) * ac * 260}px, ${(i ? 1 : -1) * ac * 1300}px)` }}><TrIc /></div>)}</>;
};

/* ---------- 3. 2011'den beri aynı kulübe: gün sayacı ve koltuk (5.7 - 11.75) ---------- */
const Koltuk: React.FC<{ x: number; y: number; k?: number; renk?: string }> = ({ x, y, k = 1, renk = "#C8102E" }) => (
  <svg width={460 * k} height={520 * k} viewBox="0 0 460 520" style={{ position: "absolute", left: x - 230 * k, top: y - 520 * k, overflow: "visible", filter: "drop-shadow(0 30px 30px rgba(0,0,0,.6))" }}>
    <defs><linearGradient id="ko" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={renk} /><stop offset="1" stopColor="#4B0612" /></linearGradient></defs>
    <rect x={70} y={0} width={320} height={330} rx={50} fill="url(#ko)" /><rect x={105} y={34} width={250} height={240} rx={30} fill="rgba(255,255,255,.08)" />
    <rect x={30} y={300} width={400} height={96} rx={40} fill={renk} /><rect x={30} y={300} width={400} height={30} rx={15} fill="rgba(255,255,255,.18)" /><path d="M90 396V510M370 396V510" stroke="#2A2F3B" strokeWidth={26} /></svg>);
const Kulube: React.FC = () => {
  const t = useT(), u = t - 5.7, gun = Math.round(5479 * ip(t, 9.15, 10.6, 0, 1, Easing.bezier(0.4, 0, 0.3, 1)));
  const gir = ip(t, 5.75, 6.5, 0, 1), kart = yay(t, 6.5, 15, 0.7), kc = ip(t, 8.95, 9.25, 0, 1, E.in), kn = yay(t, 10.24, 15, 0.7);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Fon s="metro" k={1.25 - u * 0.02} y={-60} f="brightness(.62)" /><Duman y={700} o={0.22} hiz={70} />
    <Toz renk="#FFD9DD" n={20} />
    <Kat s="profil" ax={450} ay={0} x={300 - (1 - gir) * 900 + u * 9} y={620} k={0.86 + u * 0.008} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.82) 0%, rgba(5,7,13,.25) 34%, rgba(5,7,13,0) 60%, rgba(5,7,13,.94) 100%)" />
    {t < 9.0 && <Yuksel t={t} a={5.86} c={8.95} x={560} y={270} b={210}>SIMEONE</Yuksel>}
    {t > 6.5 && kc < 1 && <div style={{ transform: `translate(${(1 - kart) * 700}px, ${-kc * 1200}px)` }}>
      <div style={{ position: "absolute", left: 580, top: 1010, width: 420, height: 470, background: KREM, borderRadius: 24, overflow: "hidden", transform: "rotate(4deg)", boxShadow: "0 40px 90px rgba(0,0,0,.6)", textAlign: "center" }}>
        <div style={{ background: "#C8102E", height: 100, fontFamily: "Barlow", fontSize: 70, lineHeight: "100px", color: "white", letterSpacing: 4 }}>ARALIK</div>
        <div style={{ fontFamily: "Anton", fontSize: 220, lineHeight: "240px", color: "#14161D" }}>23</div><div style={{ fontFamily: "Anton", fontSize: 92, lineHeight: "100px", color: "#C8102E" }}>2011</div></div></div>}
    {t > 9.1 && <><Yaz x={540} y={300} b={300} renk={ALTIN} style={{ textShadow: "0 0 80px rgba(255,170,40,.55), 0 12px 40px rgba(0,0,0,.8)" }}>{gun.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".")}</Yaz>
      <Yuksel t={t} a={9.3} x={540} y={510} b={110} aile="Barlow">GÜNDÜR</Yuksel></>}
    {t > 10.24 && <div style={{ transform: `translateX(${(1 - kn) * 700}px)` }}><Koltuk x={790} y={1420} k={0.92} />
      <Yaz x={790} y={830} b={70} aile="Barlow" style={{ textShadow: "0 6px 24px #000" }}>AYNI KULÜBE</Yaz></div>}
  </AbsoluteFill>);
};

/* ---------- 4. iki lig, iki Avrupa Ligi (11.45 - 13.95): düşen kupa ekranı kaplar ---------- */
const Lig: React.FC = () => {
  const t = useT(), a = ip(t, 11.45, 11.85, 0, 1), b = ip(t, 11.6, 12.0, 0, 1), l = ip(t, 12.36, 12.8, 0, 1, E.io), u = t - 11.45, k1 = yay(t, 11.84, 17, 0.55), k2 = yay(t, 11.98, 17, 0.55);
  const pano = (s: string, i: number, p: number, yil: string, k: number) => (
    <div style={{ position: "absolute", left: 0, top: i * 963, width: 1080, height: 957, overflow: "hidden", transform: `translateX(${(i ? 1 : -1) * (1 - p) * 1080}px)` }}>
      <Fon s={s} k={1.03 + u * 0.03} /><Golge g="linear-gradient(180deg, rgba(5,7,13,.1) 40%, rgba(5,7,13,.8) 100%)" />
      <Yaz x={i ? 810 : 280} y={i ? 300 : 800} b={210} style={{ textShadow: "0 10px 40px #000" }}>{yil}</Yaz>
      {k > 0 && <Kupa id={"l" + i} x={i ? 890 : 860} y={i ? 760 : 900} h={(i ? 280 : 300) * k} g={30} />}</div>);
  return (<><AbsoluteFill style={{ transform: `translateX(${-l * 1080}px)` }}>{pano("p14", 0, a, "2014", k1)}{pano("p21", 1, b, "2021", k2)}
      <Yuksel t={t} a={11.8} x={540} y={960} b={110} aile="Barlow" renk={ALTIN}>LALIGA ŞAMPİYONU</Yuksel></AbsoluteFill>
    {l > 0 && <AbsoluteFill style={{ transform: `translateX(${(1 - l) * 1080}px)`, overflow: "hidden", background: ZEMIN }}>
      <Fon s="lyon" k={1.05 + (t - 12.36) * 0.05} /><Golge g="linear-gradient(180deg, rgba(5,7,13,.75) 0%, rgba(5,7,13,.1) 36%, rgba(5,7,13,0) 60%, rgba(5,7,13,.92) 100%)" />
      <Yuksel t={t} a={12.6} x={540} y={250} b={170}>AVRUPA LİGİ</Yuksel><Yuksel t={t} a={12.9} x={540} y={440} b={130} renk={ALTIN}>2012 · 2018</Yuksel></AbsoluteFill>}</>);
};

/* ---------- 5. raf: gerçekten 8 kupa (13.6 - 15.95) ---------- */
const KUPALAR: [string, "altin" | "gumus"][] = [["LİG", "gumus"], ["LİG", "gumus"], ["AVRUPA LİGİ", "gumus"], ["AVRUPA LİGİ", "gumus"], ["SÜPER KUPA", "altin"], ["SÜPER KUPA", "altin"], ["KRAL KUPASI", "altin"], ["İSP. SÜPER K.", "altin"]];
const Raf: React.FC = () => {
  const t = useT(), u = t - 13.55, inis = ip(t, 13.45, 13.8, 0, 1, E.io), s = yay(t, 14.16, 17, 0.55), hop = Math.abs(Math.sin((t - 14.16) * 3.6)) * 70 * (t > 14.16 ? 1 : 0), son = ip(t, 15.55, 15.9, 0, 1, E.lin);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", transform: `translateY(${(1 - inis) * -1920}px)` }}>
    <Fon s="bg_altin" k={1.25 + u * 0.03} o={0.8} /><Duman y={300} o={0.25} renk={ALTIN} hiz={80} />
    <Kat s="havada" ax={440} ay={450} x={540} y={720 - hop} k={0.98} r={Math.sin(t * 3) * 2} />
    <Duman y={650} o={0.55} renk="#FFB45A" hiz={150} k={1.1} />
    <Yaz x={540} y={270} b={420} renk={ALTIN} style={{ opacity: t < 14.16 ? 0 : 1, transform: `translate(-50%,-50%) scale(${1.8 - 0.8 * s})`, textShadow: "0 0 110px rgba(255,170,40,.8), 0 14px 40px rgba(0,0,0,.6)" }}>8</Yaz>
    <Yuksel t={t} a={14.46} x={820} y={330} b={120}>KUPA</Yuksel>
    {[0, 1].map((r) => <div key={r} style={{ position: "absolute", left: 90, width: 900, top: 1265 + r * 285, height: 16, borderRadius: 8, background: "linear-gradient(180deg,#FFE3A0,#8A5A14)", boxShadow: "0 16px 30px rgba(0,0,0,.6)" }} />)}
    {KUPALAR.map(([ad, ton], i) => { const x = 200 + (i % 4) * 227, y = dus(t, 13.62 + i * 0.065, 1265 + Math.floor(i / 4) * 285, 1300); return y === null ? null : <React.Fragment key={i}><Kupa id={"r" + i} x={x} y={y} h={205} ton={ton} g={14} />
      <Yaz x={x} y={1301 + Math.floor(i / 4) * 285} b={33} aile="Barlow" style={{ opacity: ip(t, 14.2, 14.35, 0, 1, E.lin), textShadow: "0 2px 8px #000" }}>{ad}</Yaz></React.Fragment>; })}
    <AbsoluteFill style={{ background: "#04060B", opacity: son }} />
  </AbsoluteFill>);
};

/* ---------- 6. iki final kaybı, sonra ışıklar yanar: kulüp arkasında (15.85 - 21.1) ---------- */
const Finaller: React.FC = () => {
  const t = useT(), u = t - 15.85, isik = [18.96, 19.24, 19.6].reduce((a, x) => a + ip(t, x, x + 0.1, 0, 0.34, E.lin), 0), i2 = Math.min(1, isik), giris = ip(t, 15.85, 16.15, 0, 1, E.lin);
  return (<AbsoluteFill style={{ background: "#04060B", overflow: "hidden" }}><div style={{ position: "absolute", inset: 0, opacity: giris }}>
    <Fon s="bg_gri" k={1.2 + u * 0.02} o={1 - i2} /><Fon s="metro2" k={1.22 - u * 0.02} o={i2} f={`brightness(${0.4 + 0.55 * i2})`} />
    <Duman y={800} o={0.2} renk="#BFD6FF" hiz={50} /><Toz n={22} renk="#CFE2FF" />
    <Kat s="uzgun" ax={480} ay={0} x={540} y={690 - u * 8} k={0.78 + u * 0.01} f={`grayscale(${1 - i2}) brightness(${0.62 + 0.42 * i2})`} />
    <Golge g="linear-gradient(180deg, rgba(4,6,11,.75) 0%, rgba(4,6,11,.1) 42%, rgba(4,6,11,0) 60%, rgba(4,6,11,.95) 100%)" />
    <div style={{ opacity: 1 - ip(t, 18.85, 19.05, 0, 1, E.lin) }}>
      {[0, 1].map((i) => { const p = ip(t, 15.95 + i * 0.25, 16.4 + i * 0.25, 0, 1), dl = ip(t, 18.0 + i * 0.12, 18.3 + i * 0.12, 0, 1); return <div key={i} style={{ opacity: p }}><Kupa id={"b" + i} x={250 + i * 580} y={610 - (1 - p) * 60} h={330} bos />
        <Yaz x={250 + i * 580} y={690} b={100} renk={BUZ} style={{ textShadow: "0 6px 24px #000" }}>{i ? "2016" : "2014"}</Yaz>
        <svg width={260} height={260} viewBox="0 0 100 100" style={{ position: "absolute", left: 120 + i * 580, top: 320, opacity: dl > 0 ? 1 : 0 }}><path d="M15 15L85 85M85 15L15 85" stroke={KIRMIZI} strokeWidth={11} strokeLinecap="round" strokeDasharray={210} strokeDashoffset={210 * (1 - dl)} /></svg></div>; })}
      <Yuksel t={t} a={16.16} x={590} y={190} b={80} aile="Barlow">ŞAMPİYONLAR LİGİ FİNALİ</Yuksel>
      <Yuksel t={t} a={17.36} x={540} y={1330} b={130}>REAL MADRID</Yuksel></div>
    <Yuksel t={t} a={19.0} x={540} y={240} b={190}>KULÜP</Yuksel><Yuksel t={t} a={19.6} x={540} y={450} b={190} renk={ALTIN}>ARKASINDA</Yuksel>
  </div></AbsoluteFill>);
};

/* ---------- 7. bizde: kulübe koltuğunda hocalar değişir (20.8 - 23.75) ---------- */
const Hoca: React.FC<{ x: number; y: number; ton: string; id: number }> = ({ x, y, ton, id }) => (
  <svg width={420} height={620} viewBox="0 0 420 620" style={{ position: "absolute", left: x - 210, top: y - 620, overflow: "visible", filter: "drop-shadow(0 20px 26px rgba(0,0,0,.6))" }}>
    <defs><linearGradient id={`h${id}`} x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={ton} /><stop offset="1" stopColor="#0B0E16" /></linearGradient></defs>
    <circle cx={210} cy={100} r={74} fill={`url(#h${id})`} /><path d="M184 160H236V210H184Z" fill={ton} /><path d="M70 420C62 260 110 200 210 200C310 200 358 260 350 420Z" fill={`url(#h${id})`} /><path d="M176 202L210 268L244 202Z" fill="rgba(255,255,255,.85)" /><path d="M202 226H218L226 330L210 352L194 330Z" fill="#C8102E" />
    <path d="M90 400H330L356 470H306L300 610H236L226 480H194L184 610H120L114 470H64Z" fill={`url(#h${id})`} /></svg>);
const Bizde: React.FC = () => {
  const t = useT(), iris = ip(t, 20.75, 21.15, 0, 1), GEC = [21.55, 22.05, 22.5]; // her geçişte yeni hoca
  const kay = GEC.reduce((a, g) => a + ip(t, g, g + 0.26, 0, 1, E.io), 0) + ip(t, 23.35, 23.75, 0, 1, E.io), dm = yay(t, 22.72, 20, 0.6), tn = ["#5B6B8C", "#7A6A58", "#4F7A6B", "#6E5A80"];
  return (<AbsoluteFill style={{ background: "#0A0D15", overflow: "hidden", clipPath: iris < 1 ? `inset(${(1 - iris) * 100}% 0 0 0)` : undefined }}>
    <Fon s="bg_kirmizi" k={1.4} o={0.55} f="saturate(.7)" /><Duman y={500} o={0.2} renk="#FF8A8A" hiz={120} />
    <div style={{ position: "absolute", left: 0, right: 0, top: 1452, height: 470, background: "linear-gradient(180deg,#1C2230,#07090F)" }} />
    {[0, 1, 2, 3].map((i) => { const x = 540 + (i - kay) * 1000; return x > -500 && x < 1600 && <React.Fragment key={i}><Koltuk x={x} y={1480} k={1.05} renk="#8E1023" /><Hoca x={x} y={1478} ton={tn[i]} id={i} /></React.Fragment>; })}
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.8) 0%, rgba(5,7,13,.1) 45%, rgba(5,7,13,0) 60%, rgba(5,7,13,.9) 100%)" />
    <Yuksel t={t} a={20.92} x={540} y={230} b={210}>BİZDE İSE</Yuksel>
    {[0, 1].map((i) => { const p = yay(t, 21.68 + i * 0.24, 18, 0.55); return p > 0 && <div key={i} style={{ position: "absolute", left: 540 + (i ? 20 : -220), top: 400, width: 200, height: 200, borderRadius: 99, background: "radial-gradient(circle at 35% 30%,#FF8A94,#C8102E 60%,#5A0411)", transform: `scale(${p})`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 16px 40px rgba(0,0,0,.6)" }}><svg width={110} height={110} viewBox="0 0 100 100"><path d="M15 15L85 85M85 15L15 85" stroke="white" strokeWidth={16} strokeLinecap="round" /></svg></div>; })}
    <Yuksel t={t} a={21.95} x={540} y={680} b={90} aile="Barlow">2 KÖTÜ MAÇ</Yuksel>
    {t > 22.72 && <div style={{ position: "absolute", left: 540, top: 1130, transform: `translate(-50%,-50%) translateX(${-ip(t, 23.35, 23.75, 0, 1000, E.io)}px) rotate(-9deg) scale(${2.4 - 1.4 * dm})`, opacity: Math.min(1, dm * 3), border: `14px solid ${KIRMIZI}`, borderRadius: 24, padding: "4px 34px", background: "rgba(8,9,14,.82)", fontFamily: "Anton", fontSize: 168, lineHeight: 1.25, color: KIRMIZI, whiteSpace: "nowrap" }}>GÖNDERİLDİ</div>}
  </AbsoluteFill>);
};

/* ---------- 8. final: Simeone gelir ve kalır, soru + yorum kutusu (23.35 - son) ---------- */
const Final: React.FC = () => {
  const t = useT(), u = t - 23.35, g = ip(t, 23.35, 23.75, 0, 1, E.io), son = ip(t, 26.2, 26.55, 0, 1, E.io);
  const metin = "Bence ", tus = Math.floor(Math.max(0, (t - 26.65) / 0.075)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", transform: `translateX(${(1 - g) * 1080}px)` }}>
    <Fon s="metro2" k={1.12 + u * 0.012} f="brightness(.7)" /><Duman y={600} o={0.25} renk="#FF9AA5" hiz={60} /><Toz n={24} renk="#FFD9DD" />
    <Kat s="kenar" ax={380} ay={0} x={590 - u * 5} y={690 - u * 6} k={0.92 + u * 0.014} />
    <Duman y={1150} o={0.35} renk="#FF8A95" hiz={170} k={1.3} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.85) 0%, rgba(5,7,13,.3) 32%, rgba(5,7,13,0) 48%, rgba(5,7,13,0) 62%, rgba(5,7,13,.92) 92%)" />
    <Yuksel t={t} a={23.8} x={540} y={215} b={150}>SÜPER LİG'DE</Yuksel>
    <Yuksel t={t} a={24.8} x={540} y={410} b={230} renk={ALTIN}>15 YIL</Yuksel>
    <Yuksel t={t} a={25.36} x={540} y={610} b={150}>KALABİLİR Mİ?</Yuksel>
  </AbsoluteFill>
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
const SON_YAZI = 26.2;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < (SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04);
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.14, 0, 1);
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1600, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Anton", fontSize: 70, lineHeight: 1.3, color: t >= k.s - 0.03 ? (t < k.e + 0.1 ? ALTIN : "white") : "rgba(255,255,255,.7)", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95)" }}>{k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
const VURUS: [number, number][] = [[2.1, 12], [14.16, 18], [22.72, 18]]; // tüm videoda yalnız 3 kamera vuruşu
export const Simeone: React.FC<{ ses?: boolean; kapak?: boolean }> = ({ ses = true, kapak = false }) => {
  const f = useCurrentFrame(), t = f / FPS;
  let x = 0, y = 0, z = 1; for (const [v, g] of VURUS) if (t >= v) { const d = t - v; const e = Math.exp(-d * 11); x += Math.sin(d * 95) * g * e * 0.6; y += Math.cos(d * 80) * g * e; z += (g / 900) * e; }
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <AbsoluteFill style={{ transform: `translate(${x}px,${y}px) scale(${z + 0.004})` }}>
      <Cevir a={0} b={3.58}><Acilis /></Cevir>
      <Cevir a={5.7} b={11.86}><Kulube /></Cevir>
      <Cevir a={3.58} b={6.2}><Turkiye /></Cevir>
      <Cevir a={11.45} b={13.8}><Lig /></Cevir>
      <Cevir a={13.45} b={15.92}><Raf /></Cevir>
      <Cevir a={15.92} b={21.15}><Finaller /></Cevir>
      <Cevir a={20.75} b={23.75}><Bizde /></Cevir>
      <Cevir a={23.35} b={99}><Final /></Cevir>
    </AbsoluteFill>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 70% at 50% 46%, transparent 55%, rgba(0,0,0,.5) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${staticFile("sim/gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.2 }} />
    {!kapak && <Altyazi />}
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 60, width: 110, opacity: 0.95 }} />
    {ses && <Audio src={staticFile("sim/miks.wav")} />}
  </AbsoluteFill>);
};

/* kapak: tek yüz + az yazı */
export const SimeoneKapak: React.FC = () => (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
  <Fon s="metro2" k={1.15} f="brightness(.55)" /><AbsoluteFill style={{ background: "radial-gradient(ellipse 70% 45% at 50% 45%, rgba(200,16,46,.45), transparent)" }} />
  <Kat s="havada" ax={440} ay={0} x={540} y={420} k={1.18} />
  <Golge g="linear-gradient(180deg, rgba(5,7,13,.6) 0%, rgba(5,7,13,0) 25%, rgba(5,7,13,0) 50%, rgba(5,7,13,.95) 82%)" />
  <Yaz x={540} y={1270} b={250} style={{ textShadow: "0 14px 50px #000" }}>15 YIL</Yaz><Yaz x={540} y={1510} b={210} renk={ALTIN} style={{ textShadow: "0 14px 50px #000" }}>TEK KULÜP</Yaz>
  <div style={{ position: "absolute", left: 540, top: 330, transform: "translate(-50%,-50%) rotate(-4deg)", background: ALTIN, color: "#14161D", fontFamily: "Anton", fontSize: 92, padding: "6px 40px", borderRadius: 20, whiteSpace: "nowrap" }}>825 MAÇ, 8 KUPA</div>
  <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 60, width: 120 }} />
</AbsoluteFill>);
export const SimeoneComposition = () => <><Composition id="Simeone" component={Simeone} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false, kapak: false }} /><Composition id="SimeoneKapak" component={SimeoneKapak} durationInFrames={1} fps={FPS} width={W} height={H} /></>;
