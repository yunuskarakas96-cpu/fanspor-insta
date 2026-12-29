// rashford-756: @fanspor.tr Shorts
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./rashford_kelimeler.json";
import OLCU from "./rashford_olcu.json";

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Barlow", url: staticFile("BarlowCondensed-ExtraBoldItalic.ttf") });

const FPS = 60, SURE = 32.0, W = 1080, H = 1920;
const ALTIN = "#FFC93C", ZEMIN = "#05070D", KIRMIZI = "#E30A17";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const s = (p: string) => staticFile(`rashford/${p}`);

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


// gün sayacı: karanlıkta bekleyen adam, saat gibi dönen halka
const Sayac: React.FC = () => {
  const t = useT(), p = ip(t, 0, 1.25, 0.12, 1, E.yum), v = Math.round(756 * p), i = ip(t, 1.95, 2.3, 0, 1), c = ip(t, 7.1, 7.42, 0, 1, E.in);
  return (<AbsoluteFill style={{ background: "#020308" }}><div style={{ position: "absolute", inset: 0, transform: `scale(${1 + c * 1.4})`, transformOrigin: "50% 40%" }}>
    <Fon s="bg_gece" k={1.15 + t * 0.012} f="brightness(.8)" /><Duman y={300} o={0.28} renk="#B9C6E8" hiz={70} />
    <svg width={1000} height={1000} viewBox="0 0 100 100" style={{ position: "absolute", left: 40, top: 130, transform: `rotate(${-90}deg)`, opacity: 0.95 }}>{Array.from({ length: 60 }, (_, k) => <line key={k} x1={88} y1={50} x2={k % 5 ? 92 : 95} y2={50} stroke={k / 60 < (t < 1.4 ? (p * 4) % 1 : 1) ? KIRMIZI : "rgba(255,255,255,.22)"} strokeWidth={k % 5 ? 0.8 : 1.4} strokeLinecap="round" transform={`rotate(${k * 6} 50 50)`} />)}</svg>
    <Kat s="sevinc" ax={560} ay={0} x={540} y={840 - t * 5} k={0.84 + t * 0.006} f={`brightness(${0.02 + 0.62 * i}) saturate(${0.25 + 0.3 * i}) drop-shadow(0 0 3px rgba(255,90,90,.8)) drop-shadow(0 0 30px rgba(227,10,23,.55))`} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.5) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,.1) 50%, rgba(5,7,13,.9) 78%, rgba(5,7,13,1) 90%)" />
    <Yaz x={540} y={455} b={410} style={{ textShadow: "0 0 80px rgba(227,10,23,.75), 0 14px 50px #000", transform: `translate(-50%,-50%) scale(${1 + 0.1 * Math.exp(-Math.max(0, t - 1.25) * 7) * (t > 1.25 ? 1 : 0)})` }}>{v}</Yaz>
    {t > 1.26 && <Cak t={t} a={1.28} x={540} y={735} b={150} renk={KIRMIZI}>GÜN</Cak>}
    {t > 1.98 && <Cak t={t} a={2.02} x={540} y={1290} b={220}>RASHFORD</Cak>}
    <Yuksel t={t} a={4.95} x={540} y={1475} b={128} renk={ALTIN}>GOL İÇİN BEKLEDİ</Yuksel>
  </div></AbsoluteFill>);
};
const Son: React.FC = () => {
  const t = useT(), u = t - 7.4, sb = ip(t, 9.0, 11.2, 0, 1, E.lin), y = yay(t, 9.05, 14, 0.65), c = ip(t, 11.3, 11.6, 0, 1, E.in);
  return (<AbsoluteFill style={{ filter: `saturate(${1 - sb * 0.9})` }}><div style={{ position: "absolute", inset: 0, overflow: "hidden", background: ZEMIN, transform: `translateY(${c * 1920}px)` }}>
    <Fon s="bg_ot" k={1.15 + u * 0.015} f="brightness(1.2)" /><Duman y={400} o={0.2} renk="#FF9A9A" hiz={90} />
    <Kat s="everton" ax={420} ay={0} x={600} y={330 - u * 7} k={0.92 + u * 0.01} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.6) 0%, rgba(5,7,13,0) 24%, rgba(5,7,13,0) 50%, rgba(5,7,13,.6) 70%, rgba(5,7,13,1) 88%)" />
    <Yuksel t={t} a={7.5} x={585} y={180} b={160}>SON GOLÜ</Yuksel>
    {y > 0 && <div style={{ position: "absolute", left: 90, top: 1010, width: 460, height: 500, transform: `translateY(${(1 - Math.min(1, y)) * 900}px) rotate(-5deg)`, background: "#F7F3EA", borderRadius: 34, overflow: "hidden", boxShadow: "0 40px 90px rgba(0,0,0,.65)" }}><div style={{ height: 120, background: KIRMIZI, fontFamily: "Anton", fontSize: 82, lineHeight: "116px", textAlign: "center", color: "white" }}>ARALIK</div><Yaz x={230} y={265} b={290} renk="#14161D">1</Yaz><Yaz x={230} y={445} b={86} renk="#8A8577">2024</Yaz></div>}
  </div></AbsoluteFill>);
};
// kapının önü: iki kiralık durak
const Kira: React.FC = () => {
  const t = useT(), g = ip(t, 13.3, 13.65, 0, 1, E.io), b = ip(t, 14.7, 15.05, 0, 1, E.io), kp = ip(t, 12.1, 12.75, 0, 1, E.io), l1 = yay(t, 13.75, 15, 0.6), l2 = yay(t, 15.1, 15, 0.6);
  return (<AbsoluteFill style={{ background: ZEMIN }}>
    <div style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,#2A0A0E,#0A0406)" }}>
      <div style={{ position: "absolute", left: 260, top: 350, width: 560, height: 1060, background: "#1A0507", border: "18px solid #6E1019", boxSizing: "border-box" }}><div style={{ position: "absolute", inset: 0, background: "radial-gradient(ellipse at 50% 60%, rgba(255,210,150,.75), rgba(255,150,80,.12) 70%)" }} /></div>
      <div style={{ position: "absolute", left: 278, top: 368, width: 524, height: 1024, perspective: 1800 }}><div style={{ position: "absolute", inset: 0, background: "linear-gradient(120deg,#B3141F,#7C0B14)", transformOrigin: "0 50%", transform: `rotateY(${-(1 - kp) * 105}deg)`, boxShadow: "inset 0 0 0 14px #8F0E19" }}><Logo ad="manchester-united" x={262} y={360} h={300} /><div style={{ position: "absolute", right: 44, top: 540, width: 34, height: 110, borderRadius: 20, background: "#E7C56A" }} /></div></div>
      <Yuksel t={t} a={11.95} x={615} y={190} b={128}>KAPI KAPANDI</Yuksel><Golge g="linear-gradient(180deg, transparent 74%, rgba(5,7,13,.96) 90%)" /></div>
    {g > 0 && <div style={{ position: "absolute", inset: 0, clipPath: `polygon(${100 - g * 135}% 0, 100% 0, 100% 100%, ${135 - g * 135}% 100%)`, background: ZEMIN }}><div style={{ position: "absolute", inset: 0, background: "linear-gradient(160deg,#7A1236,#2A0714 65%)" }} /><Duman y={400} o={0.25} renk="#95BFE5" hiz={100} />{l1 > 0 && <Logo ad="aston-villa" x={820} y={430} h={430 * l1} />}<Kat s="villa" ax={600} ay={0} x={470} y={440} k={0.9 + (t - 13.3) * 0.02} /><Golge /><Cak t={t} a={13.5} x={540} y={1360} b={188}>ASTON VILLA</Cak><Yuksel t={t} a={13.7} x={585} y={165} b={92} aile="Barlow">1. KİRALIK</Yuksel></div>}
    {b > 0 && <div style={{ position: "absolute", inset: 0, clipPath: `polygon(${100 - b * 135}% 0, 100% 0, 100% 100%, ${135 - b * 135}% 100%)`, background: ZEMIN }}><div style={{ position: "absolute", inset: 0, background: "linear-gradient(160deg,#0B2C6E 45%,#8A0F3C)" }} /><Duman y={400} o={0.25} renk="#FFB37A" hiz={100} />{l2 > 0 && <Logo ad="barcelona" x={800} y={420} h={420 * l2} />}<Kat s="barca" ax={560} ay={0} x={570} y={490} k={0.9 + (t - 14.7) * 0.02} /><Golge /><Cak t={t} a={14.96} x={540} y={1360} b={206}>BARCELONA</Cak><Yuksel t={t} a={15.1} x={585} y={165} b={92} aile="Barlow">2. KİRALIK</Yuksel></div>}
  </AbsoluteFill>);
};
// defter kapanır, sonra ışıklar yanar
const ISIK = 18.6;
const Donus: React.FC = () => {
  const t = useT(), u = t - 16.4, kap = ip(t, 17.1, 17.75, 0, 1, E.io), i = ip(t, ISIK, ISIK + 0.09, 0, 1, E.lin) * (t > ISIK + 0.13 && t < ISIK + 0.19 ? 0.35 : 1), p = ip(t, ISIK, 21.2, 0, 1, E.lin), g = t > 20.24;
  return (<AbsoluteFill style={{ background: "#020308" }}>
    {t < ISIK ? <><AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, #2A2F3D, #05070D 70%)" }} /><Yuksel t={t} a={16.5} x={612} y={200} b={118}>HERKES DEDİ Kİ</Yuksel>
      <div style={{ position: "absolute", left: 540, top: 470, width: 440, height: 640, background: "#EFE8D8", borderRadius: "0 20px 20px 0", boxShadow: "0 40px 90px rgba(0,0,0,.6)", transform: `translateX(${-kap * 220}px)` }}>{Array.from({ length: 9 }, (_, k) => <div key={k} style={{ position: "absolute", left: 50, right: 40, top: 70 + k * 60, height: 5, background: "#CFC6B2" }} />)}</div>
      <div style={{ position: "absolute", left: 540, top: 470, width: 440, height: 640, perspective: 1900, transform: `translateX(${-kap * 220}px)` }}><div style={{ position: "absolute", inset: 0, transformOrigin: "0 50%", transform: `rotateY(${-(1 - kap) * 180}deg)`, background: kap > 0.5 ? "linear-gradient(135deg,#B3141F,#6B0A12)" : "#E4DCC9", borderRadius: "0 20px 20px 0" }}>{kap > 0.5 && <><Yaz x={220} y={250} b={92}>RASHFORD</Yaz><Yaz x={220} y={360} b={62} aile="Barlow" renk={ALTIN}>DOSYASI</Yaz></>}</div></div>
      <Damga t={t} a={17.6} x={540} y={1300} b={190}>KAPANDI</Damga>
      <AbsoluteFill style={{ background: "#020308", opacity: ip(t, 18.35, 18.56, 0, 1, E.lin) }} /></>
      : <><Fon s="bg_gece" k={1.12 + u * 0.012} f={`brightness(${0.3 + 1.2 * i})`} /><Duman y={300} o={0.3} renk="#FF8A8A" hiz={100} />
      <Kat s="sevinc" ax={560} ay={0} x={540} y={(g ? 330 : 420) - p * 26} k={(g ? 1.02 : 0.96) + p * 0.05} f={`brightness(${1.12 * i})`} />
      <Golge g="linear-gradient(180deg, rgba(5,7,13,.6) 0%, rgba(5,7,13,0) 24%, rgba(5,7,13,0) 50%, rgba(5,7,13,.8) 74%, rgba(5,7,13,1) 90%)" />
      {t < 20.24 && <Cak t={t} a={18.66} x={540} y={1330} b={216}>GERİ DÖNDÜ</Cak>}<Yuksel t={t} a={19.6} x={585} y={165} b={110} aile="Barlow">27 ARALIK 2026</Yuksel>
      {g && <Cak t={t} a={20.28} x={540} y={1330} b={360} renk={ALTIN} r={-3} golge="0 0 90px rgba(255,170,40,.6), 0 16px 50px rgba(0,0,0,.9)">GOOOL</Cak>}</>}
  </AbsoluteFill>);
};
// puan tablosu: son sıradan 17.'liğe, kırmızı çizginin üstüne
const Tablo: React.FC = () => {
  const t = useT(), u = t - 21.15, c = ip(t, 23.0, 23.95, 0, 1, E.io), RH = 200, Y = (r: number) => 420 + (r - 16) * RH, r = 20 - 3 * c, dn = ip(t, 27.3, 27.6, 0, 1);
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_ot" k={1.2 + u * 0.01} f="brightness(.45)" /><Duman y={400} o={0.18} renk="#FF8A8A" hiz={80} />
    <Yuksel t={t} a={21.3} x={612} y={150} b={106}>PREMIER LEAGUE</Yuksel><Yuksel t={t} a={21.45} x={540} y={270} b={72} aile="Barlow" renk={ALTIN}>27 ARALIK</Yuksel>
    <div style={{ position: "absolute", left: 0, top: Y(17) + 104, width: W, height: 1500 - Y(17) - 104, background: `rgba(227,10,23,${0.16 + dn * 0.16})` }} />
    {[16, 17, 18, 19, 20].map((k) => { const kay = k >= 17 ? Math.min(1, Math.max(0, k - r + (k === 20 ? 0 : 1))) : 0, yy = k === 16 ? Y(16) : k === 20 ? -999 : Y(k) + kay * RH; return yy < 0 ? null : <div key={k} style={{ position: "absolute", left: 220, top: yy - 82, width: 790, height: 164, borderRadius: 26, background: "rgba(255,255,255,.08)" }}><div style={{ position: "absolute", left: 40, top: 42, width: 80, height: 80, borderRadius: 99, background: "rgba(255,255,255,.14)" }} /><div style={{ position: "absolute", left: 160, top: 64, width: 380, height: 34, borderRadius: 20, background: "rgba(255,255,255,.12)" }} /></div>; })}
    {[16, 17, 18, 19, 20].map((k) => <Yaz key={k} x={125} y={Y(k)} b={92} renk={k > 17 ? "#FF6A74" : "white"}>{k}</Yaz>)}
    <div style={{ position: "absolute", left: 40, right: 40, top: Y(17) + 96, height: 9, borderRadius: 9, background: KIRMIZI, boxShadow: "0 0 30px rgba(227,10,23,.9)" }} /><Yaz x={860} y={Y(20) + 145} b={64} aile="Barlow" renk="#FF6A74">DÜŞME HATTI</Yaz>
    <div style={{ position: "absolute", left: 200, top: Y(r) - 96, width: 830, height: 192, borderRadius: 30, background: "linear-gradient(90deg,#C8101E,#7A0912)", boxShadow: "0 30px 70px rgba(0,0,0,.7), 0 0 50px rgba(227,10,23,.5)", transform: `scale(${1 + 0.06 * Math.sin(Math.PI * c)})` }}><Logo ad="manchester-united" x={105} y={96} h={158} /><Yaz x={510} y={98} b={92}>MANCHESTER UTD</Yaz></div>
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.2) 0%, rgba(5,7,13,0) 14%, rgba(5,7,13,0) 76%, rgba(5,7,13,.95) 88%)" />
    {t > 25.1 && t < 28.95 && <Damga t={t} a={25.44} x={560} y={Y(18) + 100} b={122} r={-5}>YANLIŞ DUYMADIN</Damga>}
  </AbsoluteFill>);
};
const Final: React.FC = () => {
  const t = useT(), u = t - 28.85, g = ip(t, 28.85, 29.2, 0, 1), son = ip(t, 30.75, 31.07, 0, 1, E.io), metin = "Bence ", tus = Math.floor(Math.max(0, (t - 31.15) / 0.06)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", clipPath: `polygon(0 0, ${g * 135}% 0, ${g * 135 - 35}% 100%, 0 100%)` }}><Fon s="bg_ot" k={1.2 + u * 0.015} f="brightness(1.1)" /><Duman y={400} o={0.25} renk="#FF8A8A" hiz={70} />
    <Logo ad="manchester-united" x={540} y={1000} h={880} o={0.5} f="brightness(.6)" />
    <Kat s="sevinc" ax={560} ay={0} x={540} y={600 - u * 8} k={0.92 + u * 0.014} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.82) 0%, rgba(5,7,13,.4) 26%, rgba(5,7,13,0) 40%, rgba(5,7,13,0) 58%, rgba(5,7,13,1) 88%)" />
    <Yuksel t={t} a={29.28} x={590} y={160} b={134}>RASHFORD</Yuksel><Yuksel t={t} a={29.68} x={540} y={325} b={148} renk={ALTIN}>UNITED'DA</Yuksel>{t > 30.0 && <Cak t={t} a={30.04} x={540} y={510} b={196}>KALMALI MI?</Cak>}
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
const SON_YAZI = 30.78;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < Math.min((SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04, p[p.length - 1].e + 0.45));
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.12, 0, 1), h = p.map((k) => k.w).join(" ").length;
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1592, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Anton", fontSize: h > 24 ? 62 : 72, lineHeight: 1.3, color: t >= k.s - 0.03 && t < k.e + 0.1 ? ALTIN : "white", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95), 0 0 6px rgba(0,0,0,.9)" }}>{k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr").replace("ASTON VİLLA'YA", "ASTON VILLA'YA").replace("VİLLA", "VILLA").replace("UNİTED", "UNITED")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
const VURUS: [number, number][] = [[1.28, 15], [18.6, 14], [20.3, 22]];
export const Rashford: React.FC<{ ses?: boolean }> = ({ ses = true }) => {
  const f = useCurrentFrame(), t = f / FPS; let x = 0, y = 0, z = 1;
  for (const [v, g] of VURUS) if (t >= v) { const d = t - v, e = Math.exp(-d * 11); x += Math.sin(d * 95) * g * e * 0.6; y += Math.cos(d * 80) * g * e; z += (g / 900) * e; }
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <AbsoluteFill style={{ transform: `translate(${x}px,${y}px) scale(${z + 0.004})` }}>
      <Cevir a={0} b={7.42}><Sayac /></Cevir><Cevir a={11.3} b={16.42}><Kira /></Cevir><Cevir a={7.4} b={11.62}><Son /></Cevir>
      <Cevir a={16.4} b={21.17}><Donus /></Cevir><Cevir a={21.15} b={29.25}><Tablo /></Cevir><Cevir a={28.85} b={99}><Final /></Cevir>
    </AbsoluteFill>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 70% at 50% 46%, transparent 55%, rgba(0,0,0,.45) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${s("gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.17 }} />
    <Altyazi />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 100, width: 110, opacity: 0.95 }} />
    {ses && <Audio src={s("miks.wav")} />}
  </AbsoluteFill>);
};
export const RashfordComposition = () => <Composition id="Rashford" component={Rashford} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
