// kislyak-galatasaray: @fanspor.tr Shorts
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./kislyak_kelimeler.json";
import OLCU from "./kislyak_olcu.json";

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Barlow", url: staticFile("BarlowCondensed-ExtraBoldItalic.ttf") });

const FPS = 60, SURE = 30.8, W = 1080, H = 1920;
const ALTIN = "#FFC93C", ZEMIN = "#05070D", KIRMIZI = "#E30A17";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const s = (p: string) => staticFile(`kislyak/${p}`);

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


const Logo: React.FC<{ ad: string; x: number; y: number; h: number; r?: number; o?: number; f?: string }> = ({ ad, x, y, h, r = 0, o = 1, f }) => { const [w, H0] = OLCU[("l_" + ad) as keyof typeof OLCU], b = (h * w) / H0;
  return <Img src={s(`l_${ad}.png`)} style={{ position: "absolute", left: x - b / 2, top: y - h / 2, width: b, height: h, transform: `rotate(${r}deg)`, opacity: o, filter: f ?? "drop-shadow(0 24px 40px rgba(0,0,0,.7))" }} />; };
const Damga: React.FC<{ t: number; a: number; x: number; y: number; b: number; r?: number; renk?: string; children: React.ReactNode }> = ({ t, a, x, y, b, r = -7, renk = KIRMIZI, children }) => { const p = yay(t, a, 20, 0.6); return t < a ? null :
  <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) rotate(${r}deg) scale(${2.2 - 1.2 * p})`, opacity: Math.min(1, p * 3), background: renk, borderRadius: b * 0.16, padding: `${b * 0.06}px ${b * 0.3}px`, fontFamily: "Anton", fontSize: b, lineHeight: 1.28, color: "white", whiteSpace: "nowrap", boxShadow: "0 24px 60px rgba(0,0,0,.6)" }}>{children}</div>; };
const Carpi: React.FC<{ x: number; y: number; b: number; p: number }> = ({ x, y, b, p }) => p <= 0 ? null : <svg width={b} height={b} viewBox="0 0 100 100" style={{ position: "absolute", left: x - b / 2, top: y - b / 2, filter: "drop-shadow(0 10px 20px rgba(0,0,0,.7))" }}><path d="M12 12L88 88M88 12L12 88" stroke={KIRMIZI} strokeWidth={13} strokeLinecap="round" strokeDasharray={216} strokeDashoffset={216 * (1 - p)} /></svg>;
const Kart: React.FC<{ x: number; y: number; k?: number; r?: number; o?: number; children: React.ReactNode }> = ({ x, y, k = 1, r = 0, o = 1, children }) => (
  <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) rotate(${r}deg) scale(${k})`, opacity: o, background: "#F7F3EA", borderRadius: 22, padding: "16px 26px 18px", boxShadow: "0 20px 50px rgba(0,0,0,.55)", whiteSpace: "nowrap" }}>
    <div style={{ width: 120, height: 12, background: KIRMIZI, borderRadius: 6, marginBottom: 10 }} /><div style={{ fontFamily: "Anton", fontSize: 54, lineHeight: 1.15, color: "#14161D" }}>{children}</div></div>);


// beş maçlık sayaç: bütün videonun nesnesi
const Lambalar: React.FC<{ n: number; y: number; b?: number; t: number; a: number }> = ({ n, y, b = 150, t }) => <>{Array.from({ length: 5 }, (_, i) => { const on = i < n, x = 540 + (i - 2) * (b * 1.17);
  return <div key={i} style={{ position: "absolute", left: x - b / 2, top: y - b / 2, width: b, height: b, borderRadius: "50%", boxSizing: "border-box", border: `${b * 0.05}px solid ${on ? ALTIN : "rgba(255,255,255,.35)"}`, background: on ? "rgba(255,201,60,.18)" : "rgba(5,7,13,.6)", boxShadow: on ? "0 0 50px rgba(255,190,60,.65)" : undefined, overflow: "hidden" }}>
    <Img src={s("top.png")} style={{ position: "absolute", left: "8%", top: "8%", width: "84%", height: "84%", opacity: on ? 1 : 0.12, transform: `rotate(${t * 40 + i * 50}deg)`, filter: on ? undefined : "grayscale(1)" }} /></div>; })}</>;
const Bes: React.FC = () => {
  const t = useT(), g = ip(t, 0, 3.5, 0, 1, E.lin), n = t < 2.0 ? 0 : Math.min(5, 1 + Math.floor((t - 2.0) / 0.13)), c = ip(t, 3.22, 3.5, 0, 1, E.in);
  return (<AbsoluteFill style={{ background: ZEMIN }}><div style={{ position: "absolute", inset: 0, transform: `scale(${1 + c * 1.8})`, transformOrigin: "50% 30%" }}>
    <Fon s="bg_gs" k={1.14 + g * 0.05} f="brightness(1.1)" /><Duman y={300} o={0.25} renk="#FFB45A" hiz={90} />
    <Kat s="yumruk" ax={800} ay={0} x={540} y={600 - g * 26} k={0.86 + g * 0.05} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.78) 0%, rgba(5,7,13,.25) 32%, rgba(5,7,13,0) 48%, rgba(5,7,13,.25) 64%, rgba(5,7,13,.97) 86%)" />
    <Yuksel t={t} a={-0.5} c={1.86} x={575} y={175} b={122}>GALATASARAY'IN</Yuksel><Yuksel t={t} a={-0.45} c={1.86} x={540} y={345} b={168} renk={ALTIN}>YENİ PLANI</Yuksel>
    {t > 1.95 && <><Cak t={t} a={1.98} x={575} y={175} b={128}>SADECE</Cak><Lambalar n={n} y={390} t={t} a={0} /></>}
    {t > 2.5 && <Cak t={t} a={2.56} x={540} y={1370} b={330} renk={ALTIN} golge="0 0 90px rgba(255,170,40,.6), 0 14px 50px rgba(0,0,0,.9)">5 MAÇ</Cak>}
  </div></AbsoluteFill>);
};
const Etiket: React.FC<{ t: number; a: number; x: number; y: number; children: React.ReactNode }> = ({ t, a, x, y, children }) => { const p = yay(t, a, 16, 0.65); return p <= 0 ? null : <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${p})`, background: "rgba(8,11,20,.9)", border: `4px solid ${ALTIN}`, borderRadius: 24, padding: "4px 34px 10px", fontFamily: "Anton", fontSize: 84, lineHeight: 1.3, color: "white", whiteSpace: "nowrap" }}>{children}</div>; };
const Kim: React.FC = () => {
  const t = useT(), u = t - 3.45, g = ip(t, 3.45, 3.85, 0, 1);
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_koyu" k={1.3 + u * 0.012} f="brightness(1.3)" /><Duman y={400} o={0.25} renk="#FF7A7A" hiz={80} />
    <Kat s="yakin" ax={700} ay={0} x={540} y={400 - u * 8 + (1 - g) * 500} k={0.98 + u * 0.016} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.5) 0%, rgba(5,7,13,0) 26%, rgba(5,7,13,0) 48%, rgba(5,7,13,.8) 72%, rgba(5,7,13,1) 86%)" />
    <Cak t={t} a={4.18} x={540} y={1180} b={270}>KISLYAK</Cak>
    <Etiket t={t} a={5.05} x={215} y={1420}>21 YAŞ</Etiket><Etiket t={t} a={5.96} x={492} y={1420}>RUS</Etiket><Etiket t={t} a={6.26} x={790} y={1420}>ORTA SAHA</Etiket>
  </AbsoluteFill>);
};
// Moskova istiyor, Galatasaray yüksek buluyor: iki taraf
const Fiyat: React.FC = () => {
  const t = useT(), u = t - 7.2, g = yay(t, 8.34, 12, 0.35), l1 = yay(t, 7.28, 15, 0.6), b = ip(t, 9.86, 10.24, 0, 1, E.io), l2 = yay(t, 10.1, 15, 0.6), y = ip(t, 11.3, 11.7, 0, 1);
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_koyu" k={1.25 + u * 0.012} f="brightness(.9)" />
    <div style={{ position: "absolute", inset: 0, clipPath: `polygon(0 ${100 - b * 45}%, 100% ${100 - b * 53}%, 100% 100%, 0 100%)` }}><Fon s="bg_gs" k={1.2 + u * 0.01} f="brightness(1.2)" /></div><Duman y={500} o={0.24} renk="#FF9A7A" hiz={90} />
    <div style={{ position: "absolute", inset: 0, transform: `translateX(${b * 1100}px)` }}><Kat s="yumruk" ax={800} ay={0} x={560} y={800 - u * 8} k={0.8 + u * 0.01} /></div>
    <Logo ad="cska-moskova" x={300 - (1 - Math.min(1, l1)) * 700} y={420} h={400} />
    {/* sallanan fiyat etiketi */}
    {t > 8.3 && <div style={{ position: "absolute", left: 480, top: 0, width: 540, height: 760, transformOrigin: "50% 0", transform: `translateY(${(1 - Math.min(1, g * 1.4)) * -760}px) rotate(${Math.sin((t - 8.3) * 4.4) * 9 * Math.exp(-(t - 8.3) * 0.7)}deg)` }}>
      <div style={{ position: "absolute", left: 266, top: 0, width: 8, height: 230, background: "#D9D2C0" }} /><div style={{ position: "absolute", left: 20, top: 220, width: 500, height: 400, background: "#F7F3EA", borderRadius: 40, boxShadow: "0 40px 90px rgba(0,0,0,.6)" }}><div style={{ position: "absolute", left: 228, top: 20, width: 44, height: 44, borderRadius: 99, background: "#2A2320" }} /><Yaz x={250} y={200} b={230} renk="#14161D">35</Yaz><Yaz x={250} y={340} b={74} renk={KIRMIZI}>MİLYON €</Yaz></div></div>}
    {l2 > 0 && <Logo ad="galatasaray" x={270 - (1 - Math.min(1, l2)) * 700} y={1290} h={430} />}
    {y > 0 && <><Yaz x={730} y={1270} b={190} style={{ opacity: y }}><span style={{ display: "inline-block", transform: `translateY(${(1 - y) * 40}px)` }}>YÜKSEK</span></Yaz></>}
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.45) 0%, rgba(5,7,13,0) 20%, rgba(5,7,13,0) 72%, rgba(5,7,13,.94) 90%)" />
    <Yuksel t={t} a={7.4} x={690} y={120} b={92} aile="Barlow">MOSKOVA İSTİYOR</Yuksel>
  </AbsoluteFill>);
};
// formül: üç satırlık sözleşme
const Formul: React.FC = () => {
  const t = useT(), u = t - 12.4, g = yay(t, 12.42, 13, 0.75), imza = ip(t, 16.75, 17.7, 0, 1, E.yum);
  const satir = (a: number, y: number, no: string, yz: string, renk = "#14161D") => { const p = ip(t, a, a + 0.35, 0, 1), k = ip(t, a + 0.28, a + 0.5, 0, 1); return <div style={{ position: "absolute", left: 60, top: y, width: 800, height: 170, opacity: p, transform: `translateX(${(1 - p) * 90}px)` }}><div style={{ position: "absolute", left: 0, top: 20, width: 118, height: 118, borderRadius: 26, background: "#E9E2D0" }}><svg width={118} height={118} viewBox="0 0 100 100"><path d="M22 52L43 72L80 28" fill="none" stroke="#1C9A4B" strokeWidth={14} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={90} strokeDashoffset={90 * (1 - k)} /></svg></div><div style={{ position: "absolute", left: 156, top: 0, fontFamily: "Anton", fontSize: 112, lineHeight: "160px", color: renk, whiteSpace: "nowrap" }}>{no}{yz}</div></div>; };
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_gs" k={1.25 + u * 0.01} f="brightness(.75)" /><Duman y={500} o={0.2} renk="#FFB45A" hiz={80} />
    <div style={{ position: "absolute", left: 90, top: 330, width: 900, height: 1130, background: "#F7F3EA", borderRadius: 30, boxShadow: "0 60px 130px rgba(0,0,0,.7)", transform: `translateY(${(1 - g) * 1600}px) rotate(${-2.2 + u * 0.25}deg) scale(${1 + u * 0.006})` }}>
      <div style={{ position: "absolute", left: 0, top: 0, width: 900, height: 150, background: "#C8102E", borderRadius: "30px 30px 0 0", fontFamily: "Anton", fontSize: 96, lineHeight: "146px", textAlign: "center", color: "white" }}>FORMÜL</div>
      <Logo ad="galatasaray" x={110} y={75} h={130} f="none" /><Logo ad="cska-moskova" x={795} y={75} h={122} f="none" />
      {satir(14.66, 210, "", "KİRALA")}{satir(15.76, 410, "", "5 MAÇ OYNA")}{satir(16.72, 610, "", "SATIN AL", "#C8102E")}
      <div style={{ position: "absolute", left: 480, top: 990, width: 340, height: 5, background: "#8A8577" }} /><Yaz x={650} y={930} b={84} renk="#C8102E" style={{ opacity: imza * (0.6 + 0.4 * Math.sin(t * 9)) }}>İMZA YOK</Yaz>
    </div>
    <Damga t={t} a={12.62} x={640} y={215} b={112} r={-5}>İDDİA</Damga>
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.35) 0%, rgba(5,7,13,0) 14%, rgba(5,7,13,0) 76%, rgba(5,7,13,.95) 90%)" />
  </AbsoluteFill>);
};
// beşinci maç: beşinci lamba yanınca kasa açılır
const PARA = Array.from({ length: 70 }, (_, i) => ({ x: rnd(i) * 1180 - 50, h: 900 + rnd(i * 3) * 900, g: rnd(i * 7) * 0.9, r: rnd(i * 5) * 360, z: 0.6 + rnd(i * 11) * 0.9 }));
const Kasa: React.FC = () => {
  const t = useT(), u = t - 18.2, n = Math.min(4, Math.max(0, Math.floor((t - 18.0) / 0.12))) + (t > 19.12 ? 1 : 0), p = ip(t, 19.9, 20.5, 0, 1, E.io), par = Math.max(0, t - 20.2);
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_gs" k={1.2 + u * 0.01} f="brightness(.6)" />
    <Lambalar n={n} y={340} t={t} a={0} b={158} /><Yuksel t={t} a={18.4} x={540} y={565} b={150}>5. MAÇ</Yuksel>
    {/* kasa */}
    <div style={{ position: "absolute", left: 190, top: 720, width: 700, height: 700, borderRadius: 60, background: "linear-gradient(145deg,#59606F,#2B303B)", boxShadow: "0 50px 120px rgba(0,0,0,.75), inset 0 0 0 14px #737B8C" }}>
      <div style={{ position: "absolute", inset: 60, borderRadius: 34, background: "radial-gradient(circle at 50% 60%, #FFD56A, #A86A08 60%, #3A2403)", boxShadow: "inset 0 0 80px rgba(0,0,0,.7)" }} />
      <div style={{ position: "absolute", inset: 0, perspective: 1600 }}><div style={{ position: "absolute", inset: 60, borderRadius: 34, background: "linear-gradient(145deg,#8A93A5,#454C5A)", boxShadow: "inset 0 0 0 8px #A4ADBF, 0 10px 40px rgba(0,0,0,.5)", transformOrigin: "0 50%", transform: `rotateY(${-p * 118}deg)`, backfaceVisibility: "visible" }}>
        <svg width={580} height={580} viewBox="0 0 100 100"><g transform={`rotate(${ip(t, 19.15, 19.95, 0, 300, E.io)} 50 50)`}><circle cx={50} cy={50} r={20} fill="none" stroke="#2B303B" strokeWidth={5} />{[0, 60, 120, 180, 240, 300].map((r) => <line key={r} x1={50} y1={50} x2={50} y2={22} stroke="#2B303B" strokeWidth={4.5} strokeLinecap="round" transform={`rotate(${r} 50 50)`} />)}<circle cx={50} cy={50} r={7} fill="#FFC93C" /></g></svg></div></div></div>
    {par > 0 && PARA.map((q, i) => { const d = par - q.g * 0.5; if (d < 0) return null; const x = 540 + (q.x - 540) * Math.min(1.25, d * 2.1), y = 1080 - q.h * Math.min(1, d * 2) + 900 * d * d; return <div key={i} style={{ position: "absolute", left: x - 75, top: y - 38, width: 150, height: 76, borderRadius: 8, background: "linear-gradient(135deg,#7FD08B,#2F8F4A)", border: "4px solid #CFF3D2", boxSizing: "border-box", fontFamily: "Anton", fontSize: 46, lineHeight: "64px", textAlign: "center", color: "#F1FFF0", transform: `rotate(${q.r + d * 160}deg) rotateX(${d * 400 + q.r}deg) scale(${q.z})`, boxShadow: "0 10px 20px rgba(0,0,0,.45)" }}>€</div>; })}
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.3) 0%, rgba(5,7,13,0) 14%, rgba(5,7,13,0) 74%, rgba(5,7,13,.95) 90%)" />
  </AbsoluteFill>);
};
// Moskova - İstanbul hattı ve Batrakov
const Yol: React.FC = () => {
  const t = useT(), u = t - 21.6, p = ip(t, 21.75, 23.3, 0, 1, E.io), P = (k: number): [number, number] => { const a = [800, 330], b = [640, 160], c = [230, 760]; return [0, 1].map((i) => (1 - k) ** 2 * a[i] + 2 * (1 - k) * k * b[i] + k * k * c[i]) as [number, number]; }, [ux, uy] = P(p), [vx, vy] = P(Math.min(1, p + 0.02)), l = yay(t, 23.2, 14, 0.6), bat = t > 25.2;
  return (<AbsoluteFill style={{ background: "radial-gradient(circle at 60% 25%, #23304F, #070B16 75%)" }}><Duman y={200} o={0.2} renk="#8FB6FF" hiz={90} />
    <svg width={W} height={H} style={{ position: "absolute" }}><path d="M800 330Q640 160 230 760" fill="none" stroke="rgba(255,255,255,.3)" strokeWidth={7} strokeDasharray="4 22" strokeLinecap="round" /><path d="M800 330Q640 160 230 760" fill="none" stroke={ALTIN} strokeWidth={9} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} /></svg>
    <Logo ad="cska-moskova" x={840} y={400} h={230} /><Yaz x={840} y={570} b={74} aile="Barlow">MOSKOVA</Yaz>
    <Logo ad="galatasaray" x={230} y={840} h={270 * (0.75 + 0.25 * Math.min(1.1, l))} /><Yaz x={235} y={1030} b={74} aile="Barlow">İSTANBUL</Yaz>
    {p < 1 && <svg width={130} height={130} viewBox="0 0 24 24" style={{ position: "absolute", left: ux - 65, top: uy - 65, transform: `rotate(${(Math.atan2(vy - uy, vx - ux) * 180) / Math.PI + 90}deg)`, filter: "drop-shadow(0 12px 16px rgba(0,0,0,.6))" }}><path fill="white" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.500L13 19v-5.500z" /></svg>}
    <Kat s="kayma" ax={600} ay={0} x={700 + (1 - ip(t, 23.0, 23.5, 0, 1) + ip(t, 25.0, 25.28, 0, 1, E.in)) * 1000} y={760} k={0.72 + u * 0.006} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.3) 0%, rgba(5,7,13,0) 14%, rgba(5,7,13,0) 58%, rgba(5,7,13,.96) 86%)" />
    <Yuksel t={t} a={24.2} c={25.1} x={540} y={1280} b={170}>MİLLİ TAKIM</Yuksel><Yuksel t={t} a={24.8} c={25.1} x={540} y={1450} b={170} renk={ALTIN}>ARKADAŞI</Yuksel>
    <AbsoluteFill style={{ background: "#060A14", opacity: ip(t, 25.05, 25.3, 0, 0.82, E.lin) }} />
    {bat && <><div style={{ position: "absolute", left: 270, top: 700, transform: `translateY(${(1 - Math.min(1, yay(t, 25.22, 14, 0.65))) * 1300}px) scale(1.22)`, transformOrigin: "50% 0", filter: "drop-shadow(0 30px 60px rgba(0,0,0,.6))" }}><svg width={640} height={620} viewBox="0 0 320 310"><defs><clipPath id="fr"><path d="M108 12Q160 40 212 12L262 32Q296 60 314 128L262 150L252 118V310H68V118L58 150L6 128Q24 60 58 32Z" /></clipPath><linearGradient id="gg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stopColor="rgba(255,255,255,.18)" /><stop offset="1" stopColor="rgba(0,0,0,.45)" /></linearGradient></defs><g clipPath="url(#fr)"><rect width={160} height={310} fill="#FDB913" /><rect x={160} width={160} height={310} fill="#A6192E" /><rect width={320} height={310} fill="url(#gg)" /><path d="M108 12Q160 46 212 12" fill="none" stroke="#6E0F1E" strokeWidth={9} /></g></svg></div>
      <Cak t={t} a={25.28} x={540} y={1130} b={196}>BATRAKOV</Cak><Yuksel t={t} a={25.86} x={540} y={1410} b={150} renk={ALTIN}>ZATEN ORADA</Yuksel></>}
  </AbsoluteFill>);
};
const Final: React.FC = () => {
  const t = useT(), u = t - 27.2, g = ip(t, 27.2, 27.55, 0, 1), son = ip(t, 29.6, 29.92, 0, 1, E.io), q = yay(t, 28.98, 17, 0.55), metin = "Bence ", tus = Math.floor(Math.max(0, (t - 30.0) / 0.07)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", clipPath: `polygon(0 0, ${g * 135}% 0, ${g * 135 - 35}% 100%, 0 100%)` }}><Fon s="bg_gs" k={1.2 + u * 0.015} f="brightness(1.1)" /><Duman y={400} o={0.25} renk="#FFB45A" hiz={70} />
    <Kat s="yakin" ax={700} ay={0} x={540} y={640 - u * 8} k={0.92 + u * 0.014} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.8) 0%, rgba(5,7,13,.3) 30%, rgba(5,7,13,0) 44%, rgba(5,7,13,0) 60%, rgba(5,7,13,1) 88%)" />
    <Yuksel t={t} a={27.72} x={590} y={160} b={120}>KISLYAK</Yuksel><Yuksel t={t} a={28.24} x={540} y={340} b={196} renk={ALTIN}>35 MİLYON</Yuksel>
    {q > 0 && <Cak t={t} a={28.98} x={540} y={550} b={200}>EDER Mİ?</Cak>}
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
const SON_YAZI = 29.62;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < Math.min((SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04, p[p.length - 1].e + 0.45));
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.12, 0, 1), h = p.map((k) => k.w).join(" ").length;
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1592, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Anton", fontSize: h > 24 ? 62 : 72, lineHeight: 1.3, color: t >= k.s - 0.03 && t < k.e + 0.1 ? ALTIN : "white", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95), 0 0 6px rgba(0,0,0,.9)" }}>{k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr").replace("KİSLYAK", "KISLYAK").replace("KİRALA", "KİRALA")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
const VURUS: [number, number][] = [[2.56, 15], [19.12, 14], [25.28, 14]];
export const Kislyak: React.FC<{ ses?: boolean }> = ({ ses = true }) => {
  const f = useCurrentFrame(), t = f / FPS; let x = 0, y = 0, z = 1;
  for (const [v, g] of VURUS) if (t >= v) { const d = t - v, e = Math.exp(-d * 11); x += Math.sin(d * 95) * g * e * 0.6; y += Math.cos(d * 80) * g * e; z += (g / 900) * e; }
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <AbsoluteFill style={{ transform: `translate(${x}px,${y}px) scale(${z + 0.004})` }}>
      <Cevir a={0} b={3.48}><Bes /></Cevir><Cevir a={3.45} b={7.22}><Kim /></Cevir>
      <Cevir a={7.2} b={12.75}><Fiyat /></Cevir><Cevir a={12.4} b={18.22}><div style={{ position: "absolute", inset: 0, opacity: ip(t, 12.4, 12.6, 0, 1, E.lin) }}><Formul /></div></Cevir>
      <Cevir a={18.2} b={21.64}><Kasa /></Cevir><Cevir a={21.6} b={27.6}><Yol /></Cevir><Cevir a={27.2} b={99}><Final /></Cevir>
    </AbsoluteFill>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 70% at 50% 46%, transparent 55%, rgba(0,0,0,.45) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${s("gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.17 }} />
    <Altyazi />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 100, width: 110, opacity: 0.95 }} />
    {ses && <Audio src={s("miks.wav")} />}
  </AbsoluteFill>);
};
export const KislyakComposition = () => <Composition id="Kislyak" component={Kislyak} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
