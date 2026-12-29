// Icardi Türkiye'ye dönüyor iddiası. Fikir: Icardi'nin "kulak" hareketi = dedikoduyu duyan adam; başlıklar kulağına akar.
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./icardi_kelimeler.json";
import OLCU from "./icardi_olcu.json";

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Barlow", url: staticFile("BarlowCondensed-ExtraBoldItalic.ttf") });

const FPS = 60, SURE = 32.0, W = 1080, H = 1920;
const ALTIN = "#FFC93C", ZEMIN = "#05070D", KIRMIZI = "#E30A17";
const useT = () => useCurrentFrame() / FPS;
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x, yum: Easing.bezier(0.33, 0, 0.2, 1) };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const s = (p: string) => staticFile(`icardi/${p}`);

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

/* ---------- 1. dedikodu kulağına gelir (0 - 5.75) ---------- */
const HABER = ["ICARDI GERİ Mİ DÖNÜYOR?", "SÜRPRİZ İDDİA", "SÜPER LİG'E DÖNÜŞ", "MENAJERLE TEMAS", "BOMBA TRANSFER İDDİASI", "RAKİP Mİ OLUYOR?", "SON DAKİKA"];
const Kulak: React.FC = () => {
  const t = useT(), kay = ip(t, 3.92, 4.4, 0, 1, E.io), u = t, x = 560 + kay * 250, k = (0.9 + u * 0.012) * (1 - kay * 0.06);
  return (<AbsoluteFill style={{ background: ZEMIN }}>
    <Fon s="bg_tribun" k={1.12 + u * 0.012} /><Duman y={400} o={0.22} renk="#FF9A5A" hiz={80} />
    {kay > 0 && <div style={{ position: "absolute", inset: 0, clipPath: `polygon(0 0, ${kay * 62}% 0, ${kay * 38}% 100%, 0 100%)`, background: "linear-gradient(160deg,#B3122A,#5A0713 70%)" }}><div style={{ position: "absolute", inset: 0, background: "radial-gradient(circle at 25% 42%, rgba(255,180,40,.55), transparent 45%)" }} /></div>}
    <Kat s="kulak" ax={700} ay={0} x={x} y={560 - u * 5} k={k} f={kay > 0.02 ? `saturate(${1 - 0.0 * kay})` : undefined} />
    {/* başlıklar iki yandan kulağa akar, küçülüp içeri girer */}
    {t < 2.6 && HABER.map((h, i) => { const a = -0.45 + i * 0.36, d = (t - a) / 0.95; if (d <= 0 || d >= 1) return null; const sag = i % 2, e = d * d * (3 - 2 * d); const x0 = sag ? 1250 : -170, y0 = 420 + (i * 173) % 560, hx = sag ? 720 : 400, hy = 745;
      return <Kart key={i} x={x0 + (hx - x0) * e} y={y0 + (hy - y0) * e} k={1.35 - 1.22 * Math.pow(d, 2.2)} r={(sag ? 7 : -7) * (1 - d)} o={Math.min(1, (1 - d) * 5)}>{h}</Kart>; })}
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.72) 0%, rgba(5,7,13,.2) 26%, rgba(5,7,13,0) 44%, rgba(5,7,13,.2) 60%, rgba(5,7,13,.97) 82%, rgba(5,7,13,1) 100%)" />
    {t < 2.75 && <><Yuksel t={t} a={-0.5} c={2.42} x={540} y={265} b={270}>ICARDI</Yuksel><Yuksel t={t} a={0.56} c={2.42} x={540} y={480} b={138} renk={ALTIN}>DÖNÜYOR</Yuksel>
      {t < 2.46 && <Damga t={t} a={1.36} x={540} y={1330} b={150}>İDDİASI</Damga>}</>}
    {t > 2.5 && <><Logo ad="galatasaray" x={540 - kay * 290} y={330 + (1 - Math.min(1, yay(t, 2.68, 16, 0.6))) * -600 + kay * 430} h={360 + kay * 90} />{kay < 0.5 && <Carpi x={540} y={350} b={400} p={ip(t, 3.36, 3.6, 0, 1)} />}</>}
    <Yuksel t={t} a={3.36} c={3.9} x={540} y={1370} b={230}>DEĞİL</Yuksel>
    <Yuksel t={t} a={4.05} x={600} y={270} b={116}>GALATASARAY'IN</Yuksel>{t > 4.6 && <Cak t={t} a={4.62} x={540} y={1370} b={232} renk={ALTIN}>KARŞISINA</Cak>}
  </AbsoluteFill>);
};

/* ---------- 2. Gaziantep (5.7 - 9.3) ---------- */
const Antep: React.FC = () => {
  const t = useT(), u = t - 5.7, l = yay(t, 6.62, 15, 0.55), dal = ip(t, 8.98, 9.32, 0, 1, E.in);
  return (<AbsoluteFill style={{ background: ZEMIN }}><div style={{ position: "absolute", inset: 0, transform: `scale(${1 + dal * 2.4})`, transformOrigin: "50% 62%" }}>
    <Foto ad="stat" w={3200} ax={1600} ay={1250} x={540} y={1010} k={0.98 + u * 0.05} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.5) 0%, rgba(5,7,13,0) 34%, rgba(5,7,13,0) 60%, rgba(5,7,13,.92) 92%)" />
    {l > 0 && <><div style={{ position: "absolute", left: 540 - 330 * l, top: 1090 - 36, width: 660 * l, height: 90, borderRadius: "50%", background: "rgba(0,0,0,.55)", filter: "blur(18px)" }} /><Logo ad="gaziantep" x={540} y={850 - (1 - Math.min(1, l)) * 1100} h={520 * (0.8 + 0.2 * l)} /></>}
    <Damga t={t} a={5.95} x={540} y={250} b={104} r={-4}>İDDİA</Damga>
    <Yuksel t={t} a={7.9} x={540} y={1240} b={128}>MENAJERİYLE</Yuksel><Yuksel t={t} a={8.42} x={540} y={1415} b={196} renk={ALTIN}>GÖRÜŞTÜ</Yuksel>
  </div></AbsoluteFill>);
};

/* ---------- 3. 77 gol = 77 top (9.3 - 12.62) ---------- */
const TOPLAR = (() => { const o: [number, number][] = []; let n = 0; for (let r = 0; n < 77; r++) { const c = r % 2 ? 8 : 9; for (let i = 0; i < c && n < 77; i++, n++) o.push([60 + (r % 2 ? 60 : 0) + i * 120, 1880 - r * 104]); } return o; })();
const Yetmis: React.FC = () => {
  const t = useT(), u = t - 9.3, g = ip(t, 9.3, 9.75, 0, 1), n = TOPLAR.filter((_, i) => t > 9.72 + i * 0.0145 + 0.3).length, v = yay(t, 10.95, 17, 0.55);
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_tribun" k={1.2 + u * 0.02} f="brightness(1.15)" /><Duman y={300} o={0.25} renk="#FFB45A" hiz={100} />
    {TOPLAR.map(([x, y], i) => { const a = 9.72 + i * 0.0145, d = t - a; if (d < 0) return null; const T = 0.3, yy = d < T ? y - 1700 * (1 - (d / T) ** 2) : y - Math.abs(Math.sin(Math.min(1, (d - T) / 0.2) * Math.PI)) * 22; return <Img key={i} src={s("top.png")} style={{ position: "absolute", left: x - 61, top: yy - 61, width: 122, height: 122, transform: `rotate(${i * 47 + (d < T ? d * 500 : T * 500)}deg)`, filter: "brightness(.82) drop-shadow(0 8px 10px rgba(0,0,0,.6))" }} />; })}
    <Kat s="kollar" ax={810} ay={0} x={540} y={590 - u * 10 + (1 - g) * 900} k={0.86 + u * 0.012} f="drop-shadow(0 0 50px rgba(0,0,0,.6))" />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.72) 0%, rgba(5,7,13,.1) 34%, rgba(5,7,13,0) 60%, rgba(5,7,13,.88) 92%)" />
    <Yuksel t={t} a={9.36} x={600} y={150} b={92} aile="Barlow">GALATASARAY'DA</Yuksel>
    <Yaz x={400} y={370} b={400} renk={ALTIN} style={{ opacity: ip(t, 9.95, 10.05, 0, 1, E.lin), transform: `translate(-50%,-50%) scale(${1 + 0.08 * Math.exp(-Math.max(0, t - 11.15) * 8) * (t > 11.15 ? 1 : 0)})`, textShadow: "0 0 90px rgba(255,170,40,.55), 0 14px 50px #000" }}>{n}</Yaz><Yuksel t={t} a={10.62} x={790} y={420} b={210}>GOL</Yuksel>
    {v > 0 && <div style={{ transform: `translateY(${(1 - Math.min(1, v)) * 60}px)`, opacity: Math.min(1, v * 2) }}><Yaz x={540} y={1440} b={92} aile="Barlow" style={{ textShadow: "0 6px 30px #000, 0 0 10px #000" }}>134 MAÇ · 4 ŞAMPİYONLUK</Yaz></div>}
    <AbsoluteFill style={{ background: "#020308", opacity: ip(t, 12.48, 12.62, 0, 1, E.lin) }} />
  </AbsoluteFill>);
};

/* ---------- 4. hoca kim? ışık yanar: Volkan Demirel (12.62 - 19.0) ---------- */
const LAMBA = 15.32;
const Volkan: React.FC = () => {
  const t = useT(), u = t - 12.62, i = ip(t, LAMBA, LAMBA + 0.09, 0, 1, E.lin) * (t > LAMBA + 0.13 && t < LAMBA + 0.19 ? 0.35 : 1), l = yay(t, 16.86, 13, 0.6), p = ip(t, LAMBA, 19, 0, 1, E.lin);
  return (<AbsoluteFill style={{ background: "#020308" }}>
    <Fon s="bg_mavi" k={1.15 + u * 0.01} o={0.12 + 0.88 * i} />
    <AbsoluteFill style={{ opacity: 1 - i, background: `radial-gradient(ellipse 62% 44% at 50% 42%, rgba(255,214,50,${0.32 + 0.12 * Math.sin(t * 7)}), rgba(20,40,120,.35) 60%, transparent 82%)` }} />
    {l > 0 && <Logo ad="fenerbahce" x={540} y={690} h={960 * l} r={(1 - Math.min(1, l)) * -40} o={0.95} f="brightness(.8) drop-shadow(0 0 80px rgba(255,220,60,.45))" />}
    <Duman y={400} o={0.24} renk={i > 0.5 ? "#FFE27A" : "#7FA0FF"} hiz={90} />
    <Kat s="volkan" ax={750} ay={0} x={545 - u * 3} y={560 - p * 26} k={0.98 + p * 0.04} f={`brightness(${1.1 * i}) ${i < 0.5 ? "drop-shadow(0 0 3px rgba(255,225,90,.95)) drop-shadow(0 0 24px rgba(255,210,50,.7))" : "drop-shadow(0 0 50px rgba(0,0,0,.6))"}`} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.6) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,.05) 50%, rgba(5,7,13,.85) 78%, rgba(5,7,13,1) 100%)" />
    <Yuksel t={t} a={12.76} c={15.2} x={540} y={235} b={118}>GAZİANTEP'İN</Yuksel><Yuksel t={t} a={13.82} c={15.2} x={540} y={420} b={196} renk={ALTIN}>HOCASI KİM?</Yuksel>
    {t > 14.4 && t < LAMBA + 0.04 && <Yaz x={540} y={1130} b={560} renk={ALTIN} style={{ transform: `translate(-50%,-50%) scale(${1.5 - 0.5 * yay(t, 14.42, 16, 0.5)})`, textShadow: "0 0 90px rgba(255,200,50,.7)" }}>?</Yaz>}
    {t > LAMBA && <><Cak t={t} a={15.38} x={540} y={1210} b={240}>VOLKAN</Cak>{t > 15.76 && <Cak t={t} a={15.78} x={540} y={1430} b={196} renk={ALTIN}>DEMİREL</Cak>}</>}
    <Yuksel t={t} a={17.0} x={615} y={165} b={92} aile="Barlow">FENERBAHÇE EFSANESİ</Yuksel>
  </AbsoluteFill>);
};

/* ---------- 5. takvim: 12 ve 15 Ocak, ikisi de Gaziantep'te (18.95 - 24.0) ---------- */
const Takvim: React.FC = () => {
  const t = useT(), u = t - 18.95, g = yay(t, 18.98, 13, 0.75), ya = ip(t, 21.2, 21.9, 0, 1, E.io), c1 = ip(t, 21.44, 21.8, 0, 1, E.yum), c2 = ip(t, 22.2, 22.55, 0, 1, E.yum), G = 132, X0 = 78, Y0 = 392, gun = (d: number) => { const n = d - 1 + 4; return [X0 + (n % 7) * G + G / 2, Y0 + Math.floor(n / 7) * 122 + 61]; };
  const cember = (d: number, p: number) => { const [x, y] = gun(d); return <svg width={170} height={170} viewBox="0 0 100 100" style={{ position: "absolute", left: x - 85, top: y - 85, overflow: "visible" }}><ellipse cx={50} cy={50} rx={44} ry={38} fill="none" stroke={KIRMIZI} strokeWidth={7} strokeLinecap="round" strokeDasharray={262} strokeDashoffset={262 * (1 - p)} transform="rotate(-24 50 50)" /></svg>; };
  const mac = (a: number, y: number, gn: string, tur: string) => { const p = yay(t, a, 15, 0.7); return p <= 0 ? null : <div style={{ position: "absolute", left: 90, top: y, width: 900, height: 200, transform: `translateX(${(1 - p) * 1100}px)`, borderRadius: 30, background: "linear-gradient(90deg, rgba(200,16,46,.95), rgba(20,22,32,.96) 60%)", boxShadow: "0 26px 60px rgba(0,0,0,.6)" }}>
    <Logo ad="gaziantep" x={110} y={100} h={160} /><Logo ad="galatasaray" x={790} y={100} h={168} /><Yaz x={450} y={72} b={96}>{gn}</Yaz><Yaz x={450} y={154} b={56} aile="Barlow" renk={ALTIN}>{tur}</Yaz></div>; };
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_kirmizi" k={1.25 + u * 0.015} f="brightness(.8)" /><Duman y={500} o={0.22} renk="#FF8A6A" hiz={90} />
    <Yuksel t={t} a={19.1} x={600} y={128} b={104} aile="Barlow">DAHASI VAR</Yuksel>
    <div style={{ position: "absolute", inset: 0, transform: `perspective(1800px) translateY(${(1 - g) * 1500}px) rotateX(${(1 - Math.min(1, g)) * 40}deg) scale(${1 + ya * 0.035})`, transformOrigin: "50% 35%" }}>
      <div style={{ position: "absolute", left: 60, top: 205, width: 960, height: 830, background: "#F7F3EA", borderRadius: 34, overflow: "hidden", boxShadow: "0 50px 110px rgba(0,0,0,.65)" }}><div style={{ height: 130, background: "#C8102E", textAlign: "center", fontFamily: "Anton", fontSize: 92, lineHeight: "128px", color: "white", letterSpacing: 4 }}>OCAK 2027</div></div>
      {["PT", "SA", "ÇA", "PE", "CU", "CT", "PZ"].map((d, i) => <Yaz key={d} x={X0 + i * G + G / 2} y={364} b={40} aile="Barlow" renk="#8A8577">{d}</Yaz>)}
      {Array.from({ length: 31 }, (_, i) => { const [x, y] = gun(i + 1), v = i + 1 === 12 || i + 1 === 15; return <Yaz key={i} x={x} y={y + 8} b={v ? 76 : 62} renk={v && t > 21.4 ? KIRMIZI : "#1B1E27"} style={{ opacity: ya > 0.3 && !v ? 0.4 : 1 }}>{i + 1}</Yaz>; })}
      {cember(12, c1)}{cember(15, c2)}
    </div>
    {mac(21.6, 1085, "12 OCAK SALI", "KUPA · GAZİANTEP'TE")}{mac(22.3, 1310, "15 OCAK CUMA", "LİG · GAZİANTEP'TE")}
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.3) 0%, rgba(5,7,13,0) 14%, rgba(5,7,13,0) 72%, rgba(5,7,13,.92) 90%)" />
  </AbsoluteFill>);
};

/* ---------- 6. başkan: görüşme yok; ama başlıklar üstünü kapatır (23.95 - 28.2) ---------- */
const YENI = ["ICARDI DÖNÜYOR MU?", "KİM HAKLI?", "GERÇEKTEN GÖRÜŞÜLDÜ MÜ?", "BAŞKAN YALANLADI", "ICARDI NEREYE GİDECEK?", "SON DURUM NE?"];
const Baskan: React.FC = () => {
  const t = useT(), u = t - 23.95, dr = t > 25.9 ? 1 : 0, sr = dr * Math.sin(t * 70) * 3 * ip(t, 26.8, 27.4, 1, 0, E.lin);
  return (<AbsoluteFill style={{ background: ZEMIN }}><Foto ad="baskan" w={2400} ax={1290} ay={420} x={540} y={640} k={1.62} f="blur(26px) brightness(.45)" />
    <div style={{ position: "absolute", inset: 0, WebkitMaskImage: "linear-gradient(180deg, transparent 285px, black 470px, black 1200px, transparent 1480px)" }}><Foto ad="baskan" w={2400} ax={1290} ay={420} x={540 + sr} y={690} k={1.0 + u * 0.022} f={`saturate(${1 - dr * 0.6}) brightness(${1.08 - dr * 0.4})`} /></div>
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.72) 0%, rgba(5,7,13,.05) 30%, rgba(5,7,13,0) 52%, rgba(5,7,13,.92) 88%)" />
    <Yuksel t={t} a={24.02} x={615} y={185} b={80} aile="Barlow">GAZİANTEP FK BAŞKANI</Yuksel><Yuksel t={t} a={24.2} x={540} y={340} b={104}>MÜSLÜM ÖZMEN</Yuksel>
    <Damga t={t} a={24.82} x={540} y={1330} b={150} r={-6}>GÖRÜŞME YOK</Damga>
    {YENI.map((h, i) => { const a = 25.88 + i * 0.2, p = yay(t, a, 16, 0.62); return p <= 0 ? null : <Kart key={i} x={540 + (i % 2 ? 70 : -70)} y={560 + i * 176 - (1 - Math.min(1, p)) * -900} k={1.12} r={[-5, 4, -3, 5, -4, 3][i]}>{h}</Kart>; })}
  </AbsoluteFill>);
};

/* ---------- 7. sevinir mi, sevinmez mi (28.15 - son) ---------- */
const Final: React.FC = () => {
  const t = useT(), u = t - 28.15, a = ip(t, 28.15, 28.6, 0, 1), son = ip(t, 30.62, 30.94, 0, 1, E.io), q = yay(t, 30.0, 17, 0.55), metin = "Bence ", tus = Math.floor(Math.max(0, (t - 31.0) / 0.07)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><AbsoluteFill style={{ background: t > 28.6 ? ZEMIN : undefined, overflow: "hidden" }}>
    <div style={{ position: "absolute", inset: 0, clipPath: "polygon(0 0,100% 0,100% 40%,0 52%)", transform: `translateX(${(1 - a) * -1100}px)` }}><Fon s="bg_tribun" k={1.15 + u * 0.02} f="brightness(1.3) saturate(1.2)" /><Kat s="kulak" ax={700} ay={0} x={540} y={255 - u * 6} k={0.72 + u * 0.01} /><Golge g="linear-gradient(180deg, rgba(5,7,13,.55) 0%, rgba(5,7,13,0) 20%, rgba(5,7,13,.4) 50%)" /></div>
    <div style={{ position: "absolute", inset: 0, clipPath: "polygon(0 52.6%,100% 40.6%,100% 100%,0 100%)", transform: `translateX(${(1 - a) * 1100}px)` }}><Fon s="bg_mavi" k={1.2 + u * 0.02} f="brightness(.75)" /><Kat s="salla" ax={620} ay={0} x={540} y={905 - u * 6} k={0.78 + u * 0.01} f="saturate(.75)" /><Golge g="linear-gradient(180deg, rgba(5,7,13,0) 60%, rgba(5,7,13,.95) 92%)" /></div>
    <Yuksel t={t} a={28.9} x={620} y={150} b={80} aile="Barlow">GALATASARAY'A GOL ATSA</Yuksel>
    {q > 0 && <div style={{ position: "absolute", left: 540, top: 885, transform: `translate(-50%,-50%) rotate(-6.4deg) scale(${1.7 - 0.7 * q})`, background: ALTIN, borderRadius: 26, padding: "2px 46px", fontFamily: "Anton", fontSize: 176, lineHeight: 1.22, color: "#14161D", whiteSpace: "nowrap", boxShadow: "0 30px 80px rgba(0,0,0,.7)" }}>SEVİNİR Mİ?</div>}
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
const SON_YAZI = 30.62;
const Altyazi: React.FC = () => {
  const t = useT(), i = SAYFA.findIndex((p, j) => t >= p[0].s - 0.04 && t < Math.min((SAYFA[j + 1]?.[0].s ?? SON_YAZI) - 0.04, p[p.length - 1].e + 0.45));
  if (i < 0 || t > SON_YAZI) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.12, 0, 1), h = p.map((k) => k.w).join(" ").length;
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1592, display: "flex", justifyContent: "center", gap: 20, opacity: g, transform: `translateY(${(1 - g) * 18}px)` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Anton", fontSize: h > 24 ? 62 : 72, lineHeight: 1.3, color: t >= k.s - 0.03 && t < k.e + 0.1 ? ALTIN : "white", textShadow: "0 3px 0 rgba(0,0,0,.7), 0 6px 26px rgba(0,0,0,.95), 0 0 6px rgba(0,0,0,.9)" }}>{k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr").replace("ICARDİ", "ICARDI")}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
const VURUS: [number, number][] = [[1.36, 13], [15.36, 18], [24.82, 18]]; // yalnız 3 kamera vuruşu
export const Icardi: React.FC<{ ses?: boolean }> = ({ ses = true }) => {
  const f = useCurrentFrame(), t = f / FPS; let x = 0, y = 0, z = 1;
  for (const [v, g] of VURUS) if (t >= v) { const d = t - v, e = Math.exp(-d * 11); x += Math.sin(d * 95) * g * e * 0.6; y += Math.cos(d * 80) * g * e; z += (g / 900) * e; }
  const k1 = ip(t, 5.55, 5.88, 0, 1, E.io), k2 = ip(t, 23.86, 24.14, 0, 1, E.io), k3 = ip(t, 18.82, 19.05, 0, 1, E.in);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <AbsoluteFill style={{ transform: `translate(${x}px,${y}px) scale(${z + 0.004})` }}>
      <Cevir a={0} b={5.9}><Kulak /></Cevir>
      {t >= 5.55 && t < 9.32 && <div style={{ position: "absolute", inset: 0, overflow: "hidden", clipPath: k1 < 1 ? `polygon(${100 - k1 * 135}% 0, 100% 0, 100% 100%, ${135 - k1 * 135}% 100%)` : undefined }}><Antep /></div>}
      <Cevir a={9.3} b={12.62}><Yetmis /></Cevir>
      <Cevir a={12.62} b={19.05}><Volkan /></Cevir>
      <Cevir a={18.95} b={24.16}><Takvim /></Cevir>
      {t > 18.8 && t < 19.05 && <AbsoluteFill style={{ background: ZEMIN, opacity: t < 18.95 ? k3 * 1.4 : 1 - ip(t, 18.95, 19.05, 0, 1, E.lin) }} />}
      {t >= 23.86 && t < 28.62 && <div style={{ position: "absolute", inset: 0, overflow: "hidden", transform: `translateY(${(1 - k2) * -1920}px)` }}><Baskan /></div>}
      {t >= 28.15 && <AbsoluteFill><Final /></AbsoluteFill>}
    </AbsoluteFill>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 70% at 50% 46%, transparent 55%, rgba(0,0,0,.45) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${s("gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.17 }} />
    <Altyazi />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 100, width: 110, opacity: 0.95 }} />
    {ses && <Audio src={s("miks.wav")} />}
  </AbsoluteFill>);
};
export const IcardiComposition = () => <Composition id="Icardi" component={Icardi} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
