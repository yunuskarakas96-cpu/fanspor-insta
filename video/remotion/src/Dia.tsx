// Ali Dia: tek telefonla Premier Lig. Ses Yunus'un kendi anlatımı. Sahneler kelimelere kilitli, her geçiş görüntüdeki bir nesneyle.
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import KEL from "./dia_kelimeler.json";
import OLCU from "./dia_olcu.json";
import HAR from "./dia_harita.json"; // kurgu zamanı (e) -> yayın zamanı (y): sahneler konuşmanın doğal hızına uyar

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Barlow", url: staticFile("BarlowCondensed-ExtraBoldItalic.ttf") });
loadFont({ family: "Kitabe", url: staticFile("PlayfairItalic.ttf") });

const FPS = 60, SURE = HAR.sure, W = 1080, H = 1920;
const TUR = "#FF5A1F", KREM = "#F7F1E6", ALTIN = "#FFC857", ZEMIN = "#05070D", KIRMIZI = "#FF2E3F", YESIL = "#3DFF7A";
const kurgu = (y: number) => { let a = 0, b = HAR.y.length - 1; if (y >= HAR.y[b]) return HAR.e[b] + y - HAR.y[b]; while (b - a > 1) { const m = (a + b) >> 1; if (HAR.y[m] <= y) a = m; else b = m; } return HAR.e[a] + ((y - HAR.y[a]) / (HAR.y[b] - HAR.y[a])) * (HAR.e[b] - HAR.e[a]); };
const useT = () => kurgu(useCurrentFrame() / FPS);
const E = { out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0), io: Easing.bezier(0.76, 0, 0.24, 1), lin: (x: number) => x };
const ip = (t: number, a: number, b: number, x: number, y: number, e: (n: number) => number = E.out) => interpolate(t, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const yay = (t: number, a: number, w = 15, z = 0.62) => { const d = t - a; if (d <= 0) return 0; const wd = w * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * w * d) * (Math.cos(wd * d) + ((z * w) / wd) * Math.sin(wd * d)); };
const f3 = (n: number) => String(n).padStart(3, "0");

/* ---------- temel katmanlar ---------- */
type Ad = keyof typeof OLCU;
const Kat: React.FC<{ s: Ad; ax: number; ay: number; x: number; y: number; k: number; r?: number; f?: string; o?: number }> = ({ s, ax, ay, x, y, k, r = 0, f, o = 1 }) => {
  const [, , w, h] = OLCU[s];
  return <Img src={staticFile(`dia/${s}.png`)} style={{ position: "absolute", left: 0, top: 0, width: w, height: h, maxWidth: "none", transformOrigin: `${ax}px ${ay}px`, transform: `translate(${x - ax}px, ${y - ay}px) rotate(${r}deg) scale(${k})`, filter: f, opacity: o }} />;
};
// Büyük fotoğraf: fotoğraftaki (ax, ay) noktası ekranın (x, y) noktasında
const Foto: React.FC<{ s: Ad; ax: number; ay: number; x: number; y: number; k: number; r?: number; f?: string }> = ({ s, ax, ay, x, y, k, r = 0, f }) => {
  const [, , w, h] = OLCU[s];
  return <Img src={staticFile(`dia/${s}.jpg`)} style={{ position: "absolute", left: 0, top: 0, width: w, height: h, maxWidth: "none", transformOrigin: `${ax}px ${ay}px`, transform: `translate(${x - ax}px, ${y - ay}px) rotate(${r}deg) scale(${k})`, filter: f }} />;
};
const Fon: React.FC<{ s: string; k?: number; x?: number; y?: number; o?: number; f?: string; org?: string }> = ({ s, k = 1.06, x = 0, y = 0, o = 1, f, org }) => (
  <Img src={staticFile(`dia/${s}.jpg`)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transformOrigin: org, transform: `translate(${x}px, ${y}px) scale(${k})`, opacity: o, filter: f }} />);
const Duman: React.FC<{ y: number; hiz?: number; o?: number; renk?: string; k?: number }> = ({ y, hiz = 40, o = 0.3, renk = "white", k = 1.4 }) => {
  const t = useT();
  return <div style={{ position: "absolute", left: -500, top: y, width: 3200, height: 1200, backgroundColor: renk, opacity: o, transform: `translateX(${-((t * hiz) % 1200)}px) scale(${k})`, WebkitMaskImage: `url(${staticFile("dia/duman.png")})`, WebkitMaskSize: "3200px 1200px", WebkitMaskRepeat: "repeat-x" }} />;
};
const Toz: React.FC<{ n?: number; renk?: string; seed?: number; hiz?: number }> = ({ n = 24, renk = "white", seed = 0, hiz = 1 }) => {
  const t = useT();
  return <>{Array.from({ length: n }, (_, i) => { const a = rnd(i + seed), b = rnd(i * 3 + seed + 9), z = 0.4 + rnd(i * 7 + seed) * 1.6, y = ((b * 2100 - t * 70 * z * hiz) % 2100 + 2100) % 2100 - 90;
    return <div key={i} style={{ position: "absolute", left: a * W + Math.sin(t * 0.8 + i) * 24 * z, top: y, width: 5 * z, height: 5 * z, borderRadius: 9, background: renk, opacity: 0.15 + 0.4 * rnd(i * 11 + seed) }} />; })}</>;
};
const Golge: React.FC<{ g?: string }> = ({ g }) => <AbsoluteFill style={{ background: g ?? "linear-gradient(180deg, rgba(5,7,13,.8) 0%, rgba(5,7,13,.15) 32%, rgba(5,7,13,0) 55%, rgba(5,7,13,.93) 100%)" }} />;
const Yaz: React.FC<{ x: number; y: number; b: number; renk?: string; aile?: string; style?: React.CSSProperties; children: React.ReactNode }> = ({ x, y, b, renk = "white", aile = "Anton", style, children }) => (
  <div style={{ position: "absolute", left: x, top: y, fontFamily: aile, fontSize: b, lineHeight: 1, color: renk, whiteSpace: "nowrap", transform: "translate(-50%,-50%)", letterSpacing: aile === "Barlow" ? 2 : -b * 0.012, ...style }}>{children}</div>);
const Yuksel: React.FC<{ t: number; a: number; x: number; y: number; b: number; renk?: string; aile?: string; c?: number; children: React.ReactNode }> = ({ t, a, x, y, b, renk, aile, c, children }) => {
  const p = ip(t, a, a + 0.42, 0, 1), q = c ? ip(t, c, c + 0.2, 0, 1, E.in) : 0;
  return <Yaz x={x} y={y} b={b} renk={renk} aile={aile} style={{ overflow: "hidden", padding: `${b * 0.2}px ${b * 0.14}px`, opacity: t < a || q >= 1 ? 0 : 1, filter: "drop-shadow(0 8px 22px rgba(0,0,0,.75))" }}>
    <span style={{ display: "inline-block", transform: `translateY(${(1 - p) * 135 - q * 135}%) rotate(${(1 - p) * 5}deg)`, transformOrigin: "0 100%" }}>{children}</span></Yaz>;
};
// Kişi künyesi: küçük turuncu ad + büyük italik soyad
const Kunye: React.FC<{ a: number; ad: string; soy: string; y: number; b?: number; x?: number }> = ({ a, ad, soy, y, b = 210, x = 90 }) => {
  const t = useT(), p = ip(t, a, a + 0.45, 0, 1), q = ip(t, a + 0.1, a + 0.6, 0, 1); if (t < a) return null;
  return <div style={{ position: "absolute", left: x, top: y, filter: "drop-shadow(0 8px 26px rgba(0,0,0,.85))" }}>
    <div style={{ fontFamily: "Barlow", fontSize: b * 0.36, lineHeight: 1, color: TUR, opacity: p, transform: `translateX(${(1 - p) * -60}px)` }}>{ad}</div>
    <div style={{ overflow: "hidden", padding: "0 40px 30px 0" }}><div style={{ fontFamily: "Kitabe", fontSize: b, lineHeight: 1.12, color: "white", letterSpacing: -b * 0.02, whiteSpace: "nowrap", transform: `translateY(${(1 - q) * 115}%)` }}>{soy}</div></div></div>;
};
const Damga: React.FC<{ a: number; x: number; y: number; b: number; r?: number; renk?: string; children: React.ReactNode }> = ({ a, x, y, b, r = -8, renk = KIRMIZI, children }) => {
  const t = useT(), p = yay(t, a, 24, 0.7); if (t < a) return null;
  return <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) rotate(${r}deg) scale(${2.3 - 1.3 * p})`, opacity: Math.min(1, p * 3), border: `${b * 0.08}px solid ${renk}`, borderRadius: b * 0.13, padding: `0 ${b * 0.2}px`, background: "rgba(8,9,14,.78)", fontFamily: "Anton", fontSize: b, lineHeight: 1.28, color: renk, whiteSpace: "nowrap" }}>{children}</div>;
};
const Yagmur: React.FC<{ o: number; n?: number }> = ({ o, n = 90 }) => { const t = useT(); return <svg width={W} height={H} style={{ position: "absolute", opacity: o }}>{Array.from({ length: n }, (_, i) => { const z = 0.5 + rnd(i) * 1.1, y = ((rnd(i * 5) * 2300 + t * 3100 * z) % 2300) - 200, x = rnd(i * 9) * 1250 - y * 0.09, l = 110 * z; return <line key={i} x1={x} y1={y} x2={x - l * 0.09} y2={y + l} stroke="#CFE4FF" strokeWidth={2.4 * z} strokeLinecap="round" opacity={0.18 + 0.34 * rnd(i * 13)} />; })}</svg>; };
const Kosu: React.FC<{ d: "k1" | "k2"; i: number; k?: number; org?: string; f?: string }> = ({ d, i, k = 1.05, org = "50% 60%", f }) => <Img src={staticFile(`dia/${d}/${f3(Math.max(0, Math.min(d === "k1" ? 99 : 59, Math.round(i))))}.jpg`)} style={{ position: "absolute", width: W, height: H, transformOrigin: org, transform: `scale(${k})`, filter: f }} />;
// Kural hakemi tabelası
const Tabela: React.FC<{ x: number; y: number; k?: number; r?: number; sol?: string; sag?: string; solR?: string; sagR?: string }> = ({ x, y, k = 1, r = 0, sol, sag, solR = KIRMIZI, sagR = YESIL }) => (
  <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) rotate(${r}deg) scale(${k})`, display: "flex", gap: 26, padding: "26px 30px", borderRadius: 34, background: "linear-gradient(180deg,#23262F,#0B0D13)", border: "3px solid #3B404D", boxShadow: "0 50px 110px rgba(0,0,0,.75), inset 0 2px 0 rgba(255,255,255,.18)" }}>
    {[[sol, solR], [sag, sagR]].filter((z) => z[0]).map(([n, c], i) => <div key={i} style={{ width: 330, height: 350, borderRadius: 18, background: "#030406", display: "flex", alignItems: "center", justifyContent: "center", position: "relative", overflow: "hidden", boxShadow: "inset 0 0 40px #000" }}>
      <span style={{ fontFamily: "Anton", fontSize: 300, lineHeight: 1, color: c as string, textShadow: `0 0 34px ${c}, 0 0 90px ${c}` }}>{n}</span>
      <div style={{ position: "absolute", inset: 0, backgroundImage: "linear-gradient(rgba(0,0,0,.62) 3px, transparent 3px), linear-gradient(90deg, rgba(0,0,0,.62) 3px, transparent 3px)", backgroundSize: "11px 11px" }} /></div>)}
  </div>);

/* ---------- 1. kanca: 33 numara koşar, kamera rakamın siyahına dalar ---------- */
const Kanca: React.FC = () => {
  const t = useT(), d = ip(t, 2.0, 2.46, 0, 1, Easing.bezier(0.7, 0, 0.9, 0.5));
  return (<AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
    <Kosu d="k1" i={12 + t * 35} k={(1.05 + t * 0.02) * Math.pow(26, d)} org="57% 74.5%" />
    <Golge g={`linear-gradient(180deg, rgba(3,8,3,.82) 0%, rgba(3,8,3,.35) 24%, rgba(3,8,3,0) 40%, rgba(3,8,3,0) 70%, rgba(3,5,8,${0.82 * (1 - d)}) 100%)`} />
    <div style={{ opacity: 1 - ip(t, 2.0, 2.18, 0, 1, E.lin), transform: `scale(${1 + 0.05 * Math.exp(-t * 9)})`, transformOrigin: "50% 15%" }}>
      <Yaz x={540} y={196} b={116} aile="Barlow" renk={TUR} style={{ textShadow: "0 6px 24px #000" }}>TEK TELEFONLA</Yaz>
      <Yaz x={540} y={388} b={200} style={{ textShadow: "0 12px 40px rgba(0,0,0,.8)" }}>PREMIER LİG</Yaz></div>
    <AbsoluteFill style={{ background: "#020204", opacity: ip(t, 2.34, 2.46, 0, 1, E.lin) }} />
  </AbsoluteFill>);
};
/* ---------- 2. portre karanlıktan çıkar ---------- */
const Portre: React.FC = () => {
  const t = useT(), u = t - 2.42, g = ip(t, 2.42, 2.95, 0, 1), c = ip(t, 4.32, 4.6, 0, 1, E.in);
  return (<AbsoluteFill style={{ background: "#020204", overflow: "hidden" }}><AbsoluteFill style={{ opacity: g }}>
    <Fon s="bg_kirmizi" k={1.25 + u * 0.03} f="brightness(1.5)" /><Duman y={500} o={0.28} renk="#FF7A6A" hiz={90} /><Toz renk="#FFB9A8" n={20} /></AbsoluteFill>
    <Yuksel t={t} a={3.4} x={540} y={330} b={232}>İLGİSİ YOK</Yuksel>
    <Kat s="dia" ax={700} ay={1551} x={540} y={1990 + c * 500} k={(0.92 + u * 0.035) * (1.22 - 0.22 * g)} f={`brightness(${0.15 + 0.85 * g})`} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.35) 0%, rgba(5,7,13,0) 35%, rgba(5,7,13,0) 62%, rgba(5,7,13,.95) 100%)" />
    <AbsoluteFill style={{ background: "#020204", opacity: c }} />
  </AbsoluteFill>);
};
/* ---------- 3. 1996 rakamının içinden Southampton'a ---------- */
const Yil: React.FC = () => {
  const t = useT(), u = t - 5.7, z = ip(t, 5.72, 6.24, 0, 1, Easing.bezier(0.75, 0, 0.7, 0.5)), g = yay(t, 4.68, 18, 0.7), k = (0.8 + 0.2 * g + (t - 4.68) * 0.03) * Math.pow(9, z);
  const p = ip(t, 5.95, 7.95, 0, 1, Easing.bezier(0.3, 0, 0.5, 1));
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Foto s="atki" ax={0} ay={0} x={-150 - p * 590} y={90} k={1.3 + u * 0.012} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(5,7,13,.75) 0%, rgba(5,7,13,0) 12%, rgba(5,7,13,0) 50%, rgba(5,7,13,.96) 78%, #05070D 88%)" }} />
    <Kunye a={6.92} ad="Graeme" soy="Souness" y={1190} b={230} />
    {z < 1 && <svg width={W} height={H} style={{ position: "absolute" }}><defs><mask id="yil"><rect width={W} height={H} fill="white" /><g transform={`translate(193 765) scale(${k}) translate(-193 -765)`}><text x={540} y={1130} textAnchor="middle" fontFamily="Anton" fontSize={500} letterSpacing={-4} fill="black" opacity={ip(t, 4.66, 4.8, 0, 1, E.lin)}>1996</text></g></mask></defs>
      <rect width={W} height={H} fill="#020204" mask="url(#yil)" opacity={1 - ip(t, 6.08, 6.23, 0, 1, E.lin)} /></svg>}
  </AbsoluteFill>);
};
/* ---------- 4. bayrak: kumaş ekranı siler, kamera Souness'e kayar ---------- */
const Bayrak: React.FC = () => {
  const t = useT(), p = ip(t, 8.1, 10.75, 0, 1, Easing.bezier(0.5, 0, 0.2, 1)), z = ip(t, 10.6, 12.0, 0, 1, E.out), dip = ip(t, 11.75, 11.98, 0, 1, E.lin);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Foto s="bayrak" ax={620 + p * 860} ay={960} x={540} y={960 - z * 60} k={1.03 + p * 0.05 + z * 0.13} f="contrast(1.05)" />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.45) 0%, rgba(5,7,13,0) 22%, rgba(5,7,13,0) 55%, rgba(5,7,13,.9) 100%)" />
    <Yuksel t={t} a={8.9} x={540} y={1250} b={84} aile="Barlow" renk={ALTIN}>24 NİSAN 1996</Yuksel>
    <Yuksel t={t} a={9.12} x={540} y={1425} b={210}>KADIKÖY</Yuksel>
    <AbsoluteFill style={{ background: "#010103", opacity: dip }} />
  </AbsoluteFill>);
};
const Kumas: React.FC = () => { const t = useT(), p = ip(t, 7.6, 8.42, 0, 1, Easing.bezier(0.4, 0, 0.6, 1)); return p > 0 && p < 1 ? <Kat s="kumas" ax={465} ay={450} x={-1900 + p * 5000} y={820 + Math.sin(p * 6) * 60} k={3.9} r={-14 + p * 26} f="blur(3px)" /> : null; };
/* ---------- 5. telefon çalar, ahize kalkar ve kamerayı kapatır ---------- */
const cal = (t: number) => (t > 12.02 && t < 12.5) || (t > 12.72 && t < 13.36) ? 1 : 0;
const Telefon: React.FC = () => {
  const t = useT(), u = t - 12, c = cal(t), jx = c * Math.sin(t * 210) * 7, jr = c * Math.sin(t * 190) * 1.1, kalk = ip(t, 13.42, 13.95, 0, 1), yak = ip(t, 14.82, 15.2, 0, 1, Easing.bezier(0.6, 0, 0.9, 0.5)), k = 1.02 + u * 0.035;
  const [ax, ay, aw, ah] = OLCU.ahize, led = c ? 1 : 0.35 + 0.2 * Math.sin(t * 5);
  return (<AbsoluteFill style={{ background: "#010103", overflow: "hidden", opacity: ip(t, 11.96, 12.04, 0, 1, E.lin) }}>
    <div style={{ position: "absolute", inset: 0, transformOrigin: "50% 45%", transform: `scale(${k})` }}>
      <Fon s={t < 13.42 ? "t_tam" : "t_ahizesiz"} k={1} x={jx * 0.35} />
      <div style={{ position: "absolute", left: 756 - 260, top: 1172 - 260, width: 520, height: 520, borderRadius: 999, background: "radial-gradient(circle, rgba(255,70,20,.85), rgba(255,50,10,.25) 28%, transparent 62%)", opacity: led, mixBlendMode: "screen" }} />
      {t < 13.42 && c === 1 && <Img src={staticFile("dia/ahize.png")} style={{ position: "absolute", left: ax, top: ay, transform: `translate(${jx}px, ${-6 + Math.cos(t * 230) * 5}px) rotate(${jr}deg)` }} />}
      {t < 13.42 && [0, 1, 2].map((i) => { const q = ((t * 1.9 + i / 3) % 1); return <div key={i} style={{ position: "absolute", left: 630 - 420 * (0.6 + q), top: 640 - 420 * (0.6 + q), width: 840 * (0.6 + q), height: 840 * (0.6 + q), borderRadius: 999, border: `5px solid ${TUR}`, opacity: c * 0.4 * (1 - q) }} />; })}
      {t >= 13.42 && <Img src={staticFile("dia/ahize.png")} style={{ position: "absolute", left: ax, top: ay, width: aw, height: ah, transform: `translate(${-kalk * 90}px, ${-kalk * 170 + Math.sin(t * 3) * 8 + yak * 560}px) rotate(${-kalk * 13 + yak * 40}deg) scale(${(1 + kalk * 0.16) * Math.pow(9, yak)})`, filter: `drop-shadow(0 60px 40px rgba(0,0,0,.6)) blur(${yak * 5}px)` }} />}
    </div>
    <Golge g="linear-gradient(180deg, rgba(3,4,8,.4) 0%, rgba(3,4,8,0) 25%, rgba(3,4,8,0) 62%, rgba(3,4,8,.9) 100%)" />
    {t > 14.2 && <div style={{ opacity: 1 - yak }}><Yuksel t={t} a={14.2} x={540} y={1330} b={110} aile="Kitabe">“Ben George Weah.”</Yuksel></div>}
    <AbsoluteFill style={{ background: "#7E0B08", opacity: ip(t, 15.06, 15.18, 0, 1, E.lin) }} />
  </AbsoluteFill>);
};
/* ---------- 6. Weah: altın top, topun içine dalış ---------- */
const Weah: React.FC = () => {
  const t = useT(), u = t - 15.15, g = ip(t, 15.15, 15.65, 0, 1), d = ip(t, 16.62, 17.02, 0, 1, Easing.bezier(0.7, 0, 0.9, 0.5));
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <div style={{ position: "absolute", inset: 0, transformOrigin: "26% 58%", transform: `scale(${Math.pow(7, d)})` }}>
      <Fon s="bg_altin" k={1.15 + u * 0.04} /><Duman y={400} o={0.3} renk={ALTIN} hiz={70} /><Toz renk="#FFE3A0" n={34} hiz={1.6} />
      <Yaz x={540} y={124} b={88} aile="Barlow" renk={ALTIN} style={{ opacity: ip(t, 15.7, 15.85, 0, 1, E.lin), textShadow: "0 6px 26px #000" }}>1995 · DÜNYANIN</Yaz>
      <Yuksel t={t} a={15.9} x={540} y={390} b={320}>EN İYİSİ</Yuksel>
      <Kat s="weah_smokin" ax={680} ay={1629} x={560 + (1 - g) * 120} y={2010} k={0.95 + u * 0.02} />
      <Golge g={`linear-gradient(180deg, rgba(5,7,13,.25) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,0) 64%, rgba(5,7,13,${0.9 * (1 - d)}) 96%)`} /></div>
    <AbsoluteFill style={{ background: "#7E0B08", opacity: 1 - g }} />
  </AbsoluteFill>);
};
/* ---------- 7. kuzen: iki yüz, kesik çizgi, sonra Dia tüm ekran ---------- */
const Kuzen: React.FC = () => {
  const t = useT(), u = t - 16.98, a = ip(t, 16.98, 17.5, 0, 1), b = ip(t, 18.2, 18.62, 0, 1), tam = ip(t, 18.95, 19.45, 0, 1, E.io), cik = ip(t, 20.18, 20.5, 0, 1, E.io);
  const s = 800 - tam * 1000; // dikişin sol yüksekliği
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", transform: `translateX(${-cik * 1080}px)` }}>
    <AbsoluteFill><Fon s="bg_yesil" k={1.3} f="brightness(1.5)" /><Duman y={100} o={0.2} renk="#E8FFC0" />
      <Kat s="weah_portre" ax={650} ay={0} x={540 - u * 8} y={150 - (1 - a) * 260} k={(0.8 + u * 0.01) * (1 + 0.55 * (1 - a))} f={a < 1 ? `brightness(${0.4 + 0.6 * a}) blur(${(1 - a) * 8}px)` : undefined} />
      <Golge g="linear-gradient(180deg, rgba(5,7,13,.3) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,.6) 60%, #05070D 70%)" />
      <Yuksel t={t} a={17.74} x={540} y={1290} b={250}>KUZENİM</Yuksel></AbsoluteFill>
    {b > 0 && <div style={{ position: "absolute", inset: 0, clipPath: `polygon(0 ${s + 90}px, 1080px ${s - 90}px, 1080px 1920px, 0 1920px)`, transform: `translateY(${(1 - b) * 1060}px)` }}>
      <Fon s="bg_kirmizi" k={1.2} f="brightness(1.7)" /><Duman y={800} o={0.3} renk="#FF7A6A" hiz={80} />
      <Kat s="dia" ax={690} ay={0} x={540 + u * 6} y={850 - tam * 350 - (t - 18.9) * 8} k={0.785 + tam * 0.175 + (t - 18.2) * 0.02} />
      <Golge g="linear-gradient(180deg, rgba(5,7,13,0) 60%, rgba(5,7,13,.94) 90%)" /></div>}
    {b > 0 && tam < 1 && <svg width={W} height={H} style={{ position: "absolute", transform: `translateY(${(1 - b) * 1060}px)` }}><line x1={-20} y1={s + 93} x2={1100} y2={s - 93} stroke={TUR} strokeWidth={11} /></svg>}
    {t > 18.95 && <Kunye a={19.1} ad="Ali" soy="Dia" y={120} b={270} x={300} />}
  </AbsoluteFill>);
};
/* ---------- 8. izleyiciye soru ---------- */
const Soru: React.FC = () => {
  const t = useT(), u = t - 20.35, g = ip(t, 20.18, 20.5, 0, 1, E.io), c = ip(t, 22.95, 23.2, 0, 1, E.in);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", transform: `translate(${(1 - g) * 1080}px, ${-c * 1920}px)` }}>
    <Fon s="bg_altin" k={1.4 - u * 0.03} f="brightness(.55) saturate(.9)" /><Duman y={600} o={0.3} renk="#FFB98A" hiz={90} /><Toz n={20} renk="#FFE3C8" />
    <Kat s="weah_gul" ax={560} ay={1580} x={540} y={2070} k={0.98 + u * 0.022} />
    <Golge />
    <Yuksel t={t} a={20.42} c={21.55} x={540} y={250} b={88} aile="Barlow" renk={ALTIN}>DÜNYANIN EN İYİSİ ARIYOR</Yuksel>
    <Yuksel t={t} a={21.72} x={540} y={190} b={200}>SEN YOK</Yuksel><Yuksel t={t} a={22.05} x={540} y={385} b={132} renk={TUR}>DİYEBİLİR MİYDİN?</Yuksel>
  </AbsoluteFill>);
};
/* ---------- 9. masa: sözleşme, sonra yağmurda silinen maç ---------- */
const Kagit: React.FC<{ y: number; r: number; h: number; children: React.ReactNode; o?: number }> = ({ y, r, h, children }) => (
  <div style={{ position: "absolute", left: 120, top: y, width: 840, height: h, transform: `rotate(${r}deg)`, background: "linear-gradient(160deg,#F8F2E4,#E3D8C0)", boxShadow: "0 50px 90px rgba(0,0,0,.7), 0 6px 12px rgba(0,0,0,.4)", borderRadius: 6, color: "#15161C", overflow: "hidden" }}>{children}</div>);
const Masa: React.FC = () => {
  const t = useT(), g = ip(t, 22.95, 23.2, 0, 1, E.in), p = yay(t, 23.18, 17, 0.72), kay = ip(t, 24.6, 25.1, 0, 1, E.io), yag = ip(t, 26.2, 26.7, 0, 1, E.lin), daire = ip(t, 23.62, 24.0, 0, 1, E.io);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", transform: `translateY(${(1 - g) * 1920}px)` }}>
    <Img src={staticFile("dia/masa.jpg")} style={{ position: "absolute", width: 1296, height: 3120, left: -108, top: -160 - kay * 900, filter: `brightness(${1.25 - yag * 0.55}) saturate(${1 - yag * 0.5})` }} />
    <div style={{ position: "absolute", inset: 0, transform: `translateY(${-kay * 1650}px) scale(${1 + (t - 23.2) * 0.014})` }}>
      <div style={{ position: "absolute", inset: 0, transform: `translateY(${(1 - p) * -500}px) scale(${1.5 - 0.5 * p})`, opacity: Math.min(1, p * 4) }}>
        <Kagit y={330} r={-4} h={1080}>
          <div style={{ background: "#B5121B", height: 26 }} />
          <div style={{ fontFamily: "Anton", fontSize: 130, textAlign: "center", marginTop: 44, letterSpacing: 4 }}>SÖZLEŞME</div>
          {[0, 1, 2].map((i) => <div key={i} style={{ height: 14, borderRadius: 7, background: "rgba(20,22,28,.16)", margin: `${i ? 24 : 44}px ${80 + i * 30}px 0 80px` }} />)}
          <div style={{ display: "flex", justifyContent: "space-between", margin: "56px 80px 0", fontFamily: "Barlow", fontSize: 58, color: "#6A6252" }}><span>OYUNCU</span><span style={{ color: "#15161C", fontSize: 84, marginTop: -16 }}>ALI DIA</span></div>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", margin: "20px 80px 0", fontFamily: "Barlow", fontSize: 58, color: "#6A6252" }}><span>SÜRE</span><span style={{ fontFamily: "Anton", color: "#B5121B", fontSize: 250, lineHeight: 1.2 }}>1 AY</span></div>
          <svg width={840} height={1080} style={{ position: "absolute", left: 0, top: 0 }}><path transform="translate(-52,-92) scale(1.06)" d="M420 800C420 660 560 630 620 632C760 636 806 720 796 812C784 910 640 936 560 926C450 912 404 850 440 770" fill="none" stroke={TUR} strokeWidth={13} strokeLinecap="round" strokeDasharray={1500} strokeDashoffset={1500 * (1 - daire)} /></svg>
        </Kagit></div>
      <Kagit y={2060} r={3} h={900}>
        <div style={{ filter: `blur(${yag * ip(t, 26.5, 27.9, 0, 3.4, E.lin)}px)`, opacity: 1 - 0.3 * yag, textAlign: "center" }}>
          <div style={{ fontFamily: "Barlow", fontSize: 74, color: "#B5121B", marginTop: 60 }}>YEDEK TAKIM MAÇI</div>
          <div style={{ fontFamily: "Anton", fontSize: 134, lineHeight: 1.25, marginTop: 30 }}>SOUTHAMPTON</div>
          <div style={{ fontFamily: "Kitabe", fontSize: 80, lineHeight: 1.1, color: "#6A6252" }}>ve</div>
          <div style={{ fontFamily: "Anton", fontSize: 134, lineHeight: 1.25 }}>ARSENAL</div>
          <div style={{ fontFamily: "Barlow", fontSize: 60, marginTop: 20, color: "#6A6252" }}>DIA İLK KEZ DENENECEK</div></div>
        {Array.from({ length: 16 }, (_, i) => { const q = ip(t, 26.25 + i * 0.09, 26.7 + i * 0.09, 0, 1); return <div key={i} style={{ position: "absolute", left: rnd(i * 3) * 800, top: rnd(i * 5 + 2) * 860, width: 130 * q * (0.5 + rnd(i)), height: 122 * q * (0.5 + rnd(i)), borderRadius: 99, background: "rgba(70,84,110,.24)", boxShadow: "inset 0 0 12px rgba(40,50,80,.35)" }} />; })}
      </Kagit></div>
    <Yagmur o={yag * 0.9} />
    <Golge g={`linear-gradient(180deg, rgba(5,7,13,.5) 0%, rgba(5,7,13,0) 25%, rgba(5,7,13,0) 62%, rgba(5,7,13,.92) 96%)`} />
    <Damga a={27.2} x={540} y={820} b={290} r={-11}>İPTAL</Damga>
  </AbsoluteFill>);
};
/* ---------- 10. siluet: kimse izlemedi ---------- */
const Siluet: React.FC<{ s: Ad; a: number; ust: string; alt: string; son?: number }> = ({ s, a, ust, alt, son = 0 }) => {
  const t = useT(), u = t - a, q = yay(t, a + 0.12, 16, 0.6), dia = s === "dia";
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Fon s="bg_gri" k={1.3 + u * 0.03} f="brightness(2.4)" /><Duman y={500} o={0.5} renk="#B9CDE8" hiz={90} /><Yagmur o={dia ? 0.7 : 0.35} n={dia ? 90 : 40} />
    <Kat s={s} ax={dia ? 700 : 650} ay={dia ? 1551 : 1666} x={540} y={2000} k={(dia ? 0.92 : 0.86) + u * 0.02} f="brightness(0)" />
    <Yaz x={540} y={dia ? 980 : 1010} b={620} renk={TUR} style={{ transform: `translate(-50%,-50%) scale(${1.6 - 0.6 * q})`, opacity: Math.min(1, q * 3), textShadow: `0 0 120px rgba(255,90,31,.7)` }}>?</Yaz>
    <Golge />
    <Yuksel t={t} a={a + 0.1} x={540} y={158} b={104} aile="Barlow" renk={KREM}>{ust}</Yuksel><Yuksel t={t} a={a + 0.4} x={540} y={390} b={222}>{alt}</Yuksel>
    <AbsoluteFill style={{ background: "#010103", opacity: son ? ip(t, son - 0.14, son, 0, 1, E.lin) : 0 }} />
  </AbsoluteFill>);
};
/* ---------- 11. Leeds maçı: gerçek görüntü, saat 32'ye koşar ---------- */
const Leeds: React.FC = () => {
  const t = useT(), u = t - 29.6, i = Math.max(1, Math.min(66, 6 + Math.floor(u * 24))), dk = Math.round(ip(t, 30.55, 31.15, 0, 32, E.io)), g = ip(t, 29.55, 29.95, 0, 1), v = yay(t, 31.15, 20, 0.6);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Img src={staticFile(`dia/leeds/${f3(i)}.jpg`)} style={{ position: "absolute", width: W, height: H, transform: `scale(${1.5 - 0.36 * g + u * 0.03})`, transformOrigin: "50% 32%", filter: "brightness(1.35) contrast(1.05)" }} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.86) 0%, rgba(5,7,13,.45) 24%, rgba(5,7,13,0) 40%, rgba(5,7,13,0) 62%, rgba(5,7,13,.9) 100%)" />
    <Yuksel t={t} a={29.68} x={585} y={176} b={76} aile="Barlow" renk={ALTIN}>23 KASIM 1996 · LEEDS MAÇI</Yuksel>
    {t > 30.45 && <Yaz x={540} y={395} b={330} style={{ opacity: ip(t, 30.45, 30.6, 0, 1, E.lin), transform: `translate(-50%,-50%) scale(${1 + 0.12 * Math.sin(Math.min(1, v) * Math.PI)})`, textShadow: "0 12px 50px #000" }}>{dk}<span style={{ color: TUR }}>'</span></Yaz>}
  </AbsoluteFill>);
};
/* ---------- 12. Le Tissier: yıldız söner ---------- */
const Yildiz: React.FC = () => {
  const t = useT(), u = t - 31.75, g = ip(t, 31.72, 32.15, 0, 1), s = ip(t, 33.44, 33.75, 0, 1), dus = ip(t, 33.5, 34.35, 0, 1, Easing.bezier(0.5, 0, 0.9, 0.6)), sol = ip(t, 34.1, 34.42, 0, 1, E.lin);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", clipPath: g < 1 ? `polygon(${(1 - g) * 130}% 0, 130% 0, 130% 100%, ${(1 - g) * 130 - 30 * (1 - g)}% 100%)` : undefined }}>
    <AbsoluteFill style={{ filter: s > 0 ? `grayscale(${s}) brightness(${1 - 0.45 * s})` : undefined }}>
      <Fon s="bg_kirmizi" k={1.25 + u * 0.03} f="brightness(1.9)" /><Duman y={500} o={0.3} renk="#FF9A8A" hiz={110} /><Toz n={26} renk="#FFE0D0" />
      {!s && <div style={{ position: "absolute", left: 540 - 700, top: 760 - 700, width: 1400, height: 1400, background: `radial-gradient(circle, rgba(255,200,87,.5), transparent 60%)`, mixBlendMode: "screen" }} />}
      <Yuksel t={t} a={31.95} x={540} y={225} b={270}>YILDIZ</Yuksel>
      <Kat s="lt" ax={560} ay={1500} x={560 - u * 10} y={1830 + dus * 160} k={0.93 + u * 0.018} r={dus * -17} /></AbsoluteFill>
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.2) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,.1) 55%, rgba(5,7,13,.94) 92%)" />
    {!s && <Kunye a={32.5} ad="Matt" soy="Le Tissier" y={1230} b={190} />}
    <Damga a={33.5} x={540} y={900} b={190} r={-7}>SAKATLANDI</Damga>
    <AbsoluteFill style={{ background: "#010103", opacity: sol }} />
  </AbsoluteFill>);
};
/* ---------- 13. bakış: sessizlik ---------- */
const Bakis: React.FC = () => {
  const t = useT(), u = t - 34.4, goz = t >= 35.86, v = t - 35.86, nab = [36.3, 36.75].reduce((a, x) => a + (t > x ? Math.exp(-(t - x) * 9) : 0), 0);
  return (<AbsoluteFill style={{ background: "#010103", overflow: "hidden" }}>
    {!goz ? <><AbsoluteFill style={{ opacity: ip(t, 34.4, 34.75, 0, 1, E.lin) }}><Fon s="bg_gri" k={1.3} f="brightness(1.2)" /><Kat s="souness" ax={600} ay={1480} x={560} y={2010} k={0.98 + u * 0.05} f="saturate(.8)" /></AbsoluteFill>
      <Golge g="linear-gradient(180deg, rgba(1,1,3,.6) 0%, rgba(1,1,3,0) 30%, rgba(1,1,3,0) 60%, rgba(1,1,3,.95) 95%)" /></>
      : <div style={{ position: "absolute", left: 0, right: 0, top: 640 - v * 10, height: 520 + v * 20, overflow: "hidden" }}><div style={{ position: "absolute", left: 0, top: -640, width: W, height: H }}><Kat s="souness" ax={475} ay={520} x={540} y={900} k={2.75 + v * 0.14 + nab * 0.03} f={`saturate(.65) contrast(1.08) brightness(${0.92 + nab * 0.12})`} /></div></div>}
  </AbsoluteFill>);
};
/* ---------- 14. değişiklik: tabela iner, 33 koşar ---------- */
const Degisim: React.FC = () => {
  const t = useT(), u = t - 37.17, p = yay(t, 37.17, 20, 0.62), kal = ip(t, 37.72, 38.0, 0, 1, E.io), c = ip(t, 38.46, 38.72, 0, 1, E.in);
  return (<AbsoluteFill style={{ background: "#000", overflow: "hidden", transform: `translateX(${-c * 1080}px)` }}>
    <Kosu d="k2" i={u * 38} k={1.55 - 0.5 * ip(t, 37.17, 37.9, 0, 1)} org="50% 55%" f="contrast(1.06)" />
    <Golge g={`linear-gradient(180deg, rgba(3,6,4,.85) 0%, rgba(3,6,4,.25) 34%, rgba(3,6,4,0) 60%, rgba(3,5,8,.9) 100%)`} />
    <Tabela x={540} y={900 - kal * 640} k={(1.7 - 0.55 * p) * (1 - kal * 0.42)} r={(1 - p) * 14 - 3 * (1 - kal)} sol="7" sag="33" />
  </AbsoluteFill>);
};
/* ---------- 15. alıntı: çekilişten çıkan bilet ---------- */
const Bilet: React.FC = () => {
  const t = useT(), g = ip(t, 38.46, 38.76, 0, 1, E.io), u = t - 38.6, b = yay(t, 40.82, 13, 0.55), ey = Math.sin(t * 1.7) * 2.2, c = ip(t, 43.55, 43.85, 0, 1, E.in), par = ((t - 41.1) * 0.55) % 1.6;
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", transform: `translateX(${(1 - g) * 1080}px)` }}>
    <Fon s="bg_kirmizi" k={1.3} f="brightness(1.4)" /><Duman y={600} o={0.25} renk="#FF9A8A" hiz={60} />
    <Kat s="lt" ax={560} ay={0} x={600 - u * 6} y={330} k={1.12 + u * 0.012} f={`brightness(${1 - 0.55 * ip(t, 40.6, 41.0, 0, 1)}) blur(${3 * ip(t, 40.6, 41.0, 0, 1)}px)`} />
    <Golge />
    <Yuksel t={t} a={38.86} c={40.5} x={540} y={170} b={100} aile="Barlow" renk={ALTIN}>LE TISSIER</Yuksel><Yuksel t={t} a={39.3} c={40.5} x={540} y={370} b={210}>NE DEDİ?</Yuksel>
    <Yuksel t={t} a={40.66} x={540} y={250} b={128} aile="Kitabe">“Ödül kazanmış</Yuksel><Yuksel t={t} a={42.5} x={540} y={400} b={128} aile="Kitabe">biri sandım.”</Yuksel>
    {b > 0 && <div style={{ position: "absolute", left: 540, top: 1010 + (1 - b) * 900 + c * 1300, transform: `translate(-50%,-50%) rotate(${-6 + ey + (1 - b) * 30}deg) perspective(1400px) rotateY(${(1 - b) * 200 + Math.sin(t * 1.3) * 9}deg)`, width: 930, height: 560, display: "flex", borderRadius: 30, overflow: "hidden", background: "linear-gradient(135deg,#FFE7A6,#F0B43C 45%,#C9821B)", boxShadow: "0 60px 120px rgba(0,0,0,.75)" }}>
      <div style={{ width: 370, position: "relative", overflow: "hidden", background: "#B5121B" }}><Img src={staticFile("dia/dia.png")} style={{ position: "absolute", width: 560, left: -100, top: 60 }} /></div>
      <div style={{ flex: 1, borderLeft: "8px dashed rgba(60,30,0,.45)", padding: "40px 20px 0", textAlign: "center", color: "#2A1602" }}>
        <div style={{ fontFamily: "Barlow", fontSize: 70, lineHeight: 1 }}>BÜYÜK ÖDÜL</div><div style={{ fontFamily: "Anton", fontSize: 204, lineHeight: 1.18, marginTop: 16 }}>1 GÜN</div><div style={{ fontFamily: "Anton", fontSize: 92, lineHeight: 1.1 }}>ANTRENMAN</div><div style={{ fontFamily: "Barlow", fontSize: 46, marginTop: 14, opacity: 0.75 }}>SOUTHAMPTON'LA</div></div>
      <div style={{ position: "absolute", top: -100, left: `${par * 140 - 30}%`, width: 150, height: 800, background: "linear-gradient(90deg, transparent, rgba(255,255,255,.75), transparent)", transform: "rotate(18deg)" }} /></div>}
  </AbsoluteFill>);
};
/* ---------- 16. 85. dakika: saat koşar, 33 kırmızı yanar ---------- */
const Dakika: React.FC = () => {
  const t = useT(), u = t - 43.75, dk = Math.round(ip(t, 44.0, 44.95, 32, 85, E.io)), v = yay(t, 44.95, 20, 0.55), s = ip(t, 45.95, 46.25, 0, 1), p = yay(t, 45.98, 18, 0.62), g = ip(t, 43.55, 43.9, 0, 1), c = ip(t, 46.95, 47.12, 0, 1, E.lin);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <Foto s="dia_kos" ax={600} ay={480} x={540} y={860} k={1.42 - 0.22 * g + u * 0.02} f={`grayscale(${s}) brightness(${1 - 0.4 * s})`} />
    <Golge g="linear-gradient(180deg, #05070D 0%, #05070D 15.5%, rgba(5,7,13,.45) 27%, rgba(5,7,13,0) 42%, rgba(5,7,13,0) 62%, rgba(5,7,13,.93) 95%)" />
    <Yaz x={540} y={330} b={380} style={{ opacity: ip(t, 43.9, 44.05, 0, 1, E.lin), transform: `translate(-50%,-50%) scale(${1 + 0.14 * Math.max(0, Math.sin(Math.min(1, v) * Math.PI))})`, textShadow: "0 12px 50px #000" }}>{dk}<span style={{ color: TUR }}>'</span></Yaz>
    {p > 0 && <Tabela x={540} y={1240} k={(2 - p) * 1.15} r={-4 * p} sag="33" sagR={KIRMIZI} />}
    <AbsoluteFill style={{ background: "#010103", opacity: c }} />
  </AbsoluteFill>);
};
/* ---------- 17. telefon sarkıyor / Weah değilmiş ---------- */
const Sarkik: React.FC = () => {
  const t = useT(), u = t - 47.1, r = Math.sin(u * 2.6) * 1.4;
  return (<AbsoluteFill style={{ background: "#010103", overflow: "hidden", opacity: ip(t, 47.1, 47.22, 0, 1, E.lin) }}>
    <Fon s="t_sarkik" k={1.1 + u * 0.06} org="50% 60%" f="brightness(1.25)" x={r * 4} />
    <Golge g="linear-gradient(180deg, rgba(3,4,8,.55) 0%, rgba(3,4,8,0) 30%, rgba(3,4,8,0) 70%, rgba(3,4,8,.9) 100%)" />
    <Yuksel t={t} a={47.3} x={540} y={270} b={190}>ARAYAN KİM?</Yuksel>
  </AbsoluteFill>);
};
const Degil: React.FC = () => {
  const t = useT(), u = t - 48.12, s = ip(t, 48.62, 49.0, 0, 1, E.lin);
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}><Fon s="bg_yesil" k={1.3} f={`brightness(${1.6 - s}) grayscale(${s})`} />
    <Kat s="weah_portre" ax={650} ay={1666} x={540} y={2000} k={0.98 - ip(t, 48.12, 49, 0, 0.12)} f={`brightness(${1 - s})`} /><Golge />
    <Damga a={48.42} x={540} y={1210} b={176} r={-7}>DEĞİLMİŞ</Damga></AbsoluteFill>);
};
/* ---------- 18. döngü: yine 33 ---------- */
const Son: React.FC = () => {
  const t = useT(), u = t - 50.75;
  return (<AbsoluteFill style={{ background: "#000", overflow: "hidden" }}><Kosu d="k1" i={30 + u * 38} k={1.05 + 0.4 * Math.exp(-u * 7)} />
    <Golge g="linear-gradient(180deg, rgba(3,8,3,.82) 0%, rgba(3,8,3,.35) 24%, rgba(3,8,3,0) 40%, rgba(3,8,3,0) 70%, rgba(3,5,8,.82) 100%)" />
    <Yuksel t={t} a={50.82} x={540} y={196} b={116} aile="Barlow" renk={TUR}>ÖZGEÇMİŞİNDE</Yuksel><Yaz x={540} y={388} b={200} style={{ transform: `translate(-50%,-50%) scale(${1.6 - 0.6 * yay(t, 51.0, 20, 0.65)})`, opacity: t < 51 ? 0 : 1, textShadow: "0 12px 40px rgba(0,0,0,.8)" }}>PREMIER LİG</Yaz>
  </AbsoluteFill>);
};

/* ---------- altyazı ---------- */
type K = { w: string; s: number; e: number };
const SAYFA: K[][] = (() => { const o: K[][] = []; let c: K[] = []; (KEL as K[]).forEach((k) => { c.push(k); if (c.length >= 3 || /[.?!:,]$/.test(k.w)) { o.push(c); c = []; } }); if (c.length) o.push(c); return o; })();
const BUYUK = (w: string) => w.replace(/[.,?!:]+$/g, "").toLocaleUpperCase("tr").replace("ALİ", "ALI").replace("DİA", "DIA").replace("PREMİER", "PREMIER").replace("LE TİSSİER", "LE TISSIER").replace("GRAEME", "GRAEME");
const Altyazi: React.FC = () => {
  const t = useCurrentFrame() / FPS, i = SAYFA.findIndex((p, j) => { const n = SAYFA[j + 1]?.[0].s ?? 99, son = p[p.length - 1].e; return t >= p[0].s - 0.04 && t < Math.min(n - 0.04, son + 0.35); });
  if (i < 0) return null;
  const p = SAYFA[i], g = ip(t, p[0].s - 0.04, p[0].s + 0.12, 0, 1), top = p.reduce((a, k) => a + k.w.length, 0), b = top > 22 ? 68 : 84;
  return <div style={{ position: "absolute", left: 0, right: 0, top: 1560, display: "flex", justifyContent: "center", gap: 20, transform: `translateY(${(1 - g) * 16}px) scale(${0.94 + 0.06 * g})` }}>
    {p.map((k, j) => <span key={j} style={{ fontFamily: "Anton", fontSize: b, lineHeight: 1.3, color: t >= k.s - 0.03 && t < (p[j + 1]?.s ?? k.e + 0.4) - 0.03 ? TUR : "white", textShadow: "0 3px 0 rgba(0,0,0,.75), 0 0 14px rgba(0,0,0,.8), 0 6px 26px rgba(0,0,0,.95)" }}>{BUYUK(k.w)}</span>)}</div>;
};

/* ---------- birleştirme ---------- */
const Cevir: React.FC<{ a: number; b: number; children: React.ReactNode }> = ({ a, b, children }) => { const t = useT(); return t >= a && t < b ? <AbsoluteFill>{children}</AbsoluteFill> : null; };
const VURUS: [number, number][] = [[10.8, 9], [27.24, 13], [37.19, 24]]; // yalnız 3 kamera vuruşu
export const Dia: React.FC<{ ses?: boolean }> = ({ ses = true }) => {
  const f = useCurrentFrame(), t = kurgu(f / FPS);
  let x = 0, y = 0, z = 1; for (const [v, g] of VURUS) if (t >= v) { const d = t - v, e = Math.exp(-d * 11); x += Math.sin(d * 95) * g * e * 0.6; y += Math.cos(d * 80) * g * e; z += (g / 700) * e; }
  return (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
    <AbsoluteFill style={{ transform: `translate(${x}px,${y}px) scale(${z + 0.004})` }}>
      <Cevir a={0} b={2.46}><Kanca /></Cevir>
      <Cevir a={2.42} b={4.6}><Portre /></Cevir>
      <Cevir a={4.6} b={8.02}><Yil /></Cevir>
      <Cevir a={8.02} b={11.99}><Bayrak /></Cevir>
      <Cevir a={7.6} b={8.42}><Kumas /></Cevir>
      <Cevir a={11.98} b={15.2}><Telefon /></Cevir>
      <Cevir a={15.18} b={17.0}><Weah /></Cevir>
      <Cevir a={16.98} b={20.5}><Kuzen /></Cevir>
      <Cevir a={20.18} b={23.2}><Soru /></Cevir>
      <Cevir a={22.95} b={27.98}><Masa /></Cevir>
      <Cevir a={27.95} b={29.58}><Siluet s="dia" a={27.95} ust="ONU MAÇTA" alt="GÖREN YOK" /></Cevir>
      <Cevir a={29.55} b={32.15}><Leeds /></Cevir>
      <Cevir a={31.72} b={34.42}><Yildiz /></Cevir>
      <Cevir a={34.4} b={37.17}><Bakis /></Cevir>
      <Cevir a={37.17} b={38.73}><Degisim /></Cevir>
      <Cevir a={38.46} b={43.86}><Bilet /></Cevir>
      <Cevir a={43.55} b={47.12}><div style={{ position: "absolute", inset: 0, opacity: ip(t, 43.6, 43.8, 0, 1, E.lin) }}><Dakika /></div></Cevir>
      <Cevir a={47.1} b={48.14}><Sarkik /></Cevir>
      <Cevir a={48.12} b={49.02}><Degil /></Cevir>
      <Cevir a={49.0} b={50.77}><Siluet s="weah_portre" a={49.0} ust="30 YIL GEÇTİ" alt="HÂLÂ SIR" /></Cevir>
      <Cevir a={50.75} b={99}><Son /></Cevir>
    </AbsoluteFill>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 70% at 50% 46%, transparent 55%, rgba(0,0,0,.5) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${staticFile("dia/gren.png")})`, backgroundPosition: `${Math.floor(rnd(Math.floor(f / 2)) * 512)}px ${Math.floor(rnd(Math.floor(f / 2) + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.26 }} />
    <Altyazi />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 56, left: 54, width: 100, opacity: 0.95 }} />
    {ses && <Audio src={staticFile("dia/miks.wav")} />}
  </AbsoluteFill>);
};
export const DiaKapak: React.FC = () => (<AbsoluteFill style={{ background: ZEMIN, overflow: "hidden" }}>
  <Fon s="bg_kirmizi" k={1.2} f="brightness(1.9)" /><Duman y={500} o={0.35} renk="#FF7A6A" />
  <Kat s="dia" ax={700} ay={1551} x={540} y={1900} k={1.02} />
  <Golge g="linear-gradient(180deg, rgba(5,7,13,.85) 0%, rgba(5,7,13,.1) 34%, rgba(5,7,13,0) 55%, rgba(5,7,13,.95) 84%)" />
  <Yaz x={540} y={1250} b={128} aile="Barlow" renk={TUR} style={{ textShadow: "0 8px 30px #000" }}>TEK TELEFONLA</Yaz><Yaz x={540} y={1430} b={200} style={{ textShadow: "0 14px 50px #000" }}>PREMIER LİG</Yaz>
  <Img src={staticFile("dia/ahize.png")} style={{ position: "absolute", left: 156, top: 170, transform: "rotate(-12deg) scale(1.05)", filter: "drop-shadow(0 40px 40px rgba(0,0,0,.7))" }} />
  <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 60, width: 110 }} />
</AbsoluteFill>);
export const DiaComposition = () => <><Composition id="Dia" component={Dia} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} /><Composition id="DiaKapak" component={DiaKapak} durationInFrames={1} fps={FPS} width={W} height={H} /></>;
