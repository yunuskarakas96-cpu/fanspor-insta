import React from "react";
import {
  AbsoluteFill, Audio, Composition, Easing, Img, Sequence, interpolate, spring, staticFile,
  useCurrentFrame, useVideoConfig,
} from "remotion";
import { loadFont } from "@remotion/fonts";
import kelimeler from "./kelimeler.json";

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Oswald", url: staticFile("Oswald.ttf"), weight: "700" });

const FPS = 30;
const ZEMIN = "#080C16", BUZ = "#40D6FF", MAVI = "#2896FF", GRI = "#6B778F";
type Kelime = { w: string; s: number; e: number };
const K = kelimeler as Kelime[];
const SON = K[K.length - 1].e + 1.0;
const fr = (x: number) => Math.round(x * FPS);
const TOPLAM = fr(SON);

// sahne kesimleri (saniye) ve vuruşlar
const KES = [0, 1.4, 3.1, 4.8, 5.9, 7.9, 10.4, 11.8, 14.6, 16.9, 19.7, 21.9, 23.2, 24.5, SON];
const VURUS = [0.0, 4.1, 4.8, 8.9, 11.0, 13.6, 16.1, 19.1, 19.9, 21.9, 23.2, 26.1];

const ease = Easing.bezier(0.16, 1, 0.3, 1);
const ip = (f: number, a: number, b: number, x: number, y: number) =>
  interpolate(f, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });
const yay = (f: number, d = 0, damping = 12) => spring({ frame: f - d, fps: FPS, config: { damping, mass: 0.6 } });

/* ---------- yapı taşları ---------- */

const Foto: React.FC<{ src: string; blur?: number; karart?: number; zoom?: number; gri?: boolean; ton?: boolean }> = ({
  src, blur = 0, karart = 0.55, zoom = 1, gri, ton,
}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover",
        transform: `scale(${(1.12 + f * 0.0025) * zoom})`, filter: `blur(${blur}px) ${gri ? "grayscale(1)" : ""}` }} />
      {ton && <AbsoluteFill style={{ background: MAVI, mixBlendMode: "color", opacity: 0.55 }} />}
      <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(8,12,22,${karart + 0.3}) 0%, rgba(8,12,22,${karart * 0.5}) 45%, rgba(8,12,22,${karart + 0.35}) 100%)` }} />
    </AbsoluteFill>
  );
};

const Izgara: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ backgroundColor: ZEMIN,
      backgroundImage: `radial-gradient(ellipse 75% 45% at 50% 40%, rgba(40,150,255,0.32), transparent 70%),
        linear-gradient(rgba(64,214,255,0.07) 1px, transparent 1px), linear-gradient(90deg, rgba(64,214,255,0.07) 1px, transparent 1px)`,
      backgroundSize: `100% 100%, 90px 90px, 90px 90px`, backgroundPosition: `0 0, 0 ${f * 1.2}px, 0 ${f * 1.2}px` }} />
  );
};

const Kesim: React.FC<{ src: string; h: number; x?: number; bottom?: number; from?: "alt" | "sag" | "sol"; d?: number; gri?: boolean }> = ({
  src, h, x = 0, bottom = 0, from = "alt", d = 0, gri,
}) => {
  const f = useCurrentFrame();
  const g = yay(f, d, 15);
  const dx = from === "sag" ? (1 - g) * 700 : from === "sol" ? (g - 1) * 700 : 0;
  const dy = from === "alt" ? (1 - g) * 500 : 0;
  return (
    <div style={{ position: "absolute", left: "50%", bottom, height: h,
      transform: `translateX(calc(-50% + ${x + dx - f * 0.8}px)) translateY(${dy}px) scale(${1 + f * 0.0015})`, transformOrigin: "bottom center" }}>
      <Img src={staticFile(src)} style={{ height: "100%", filter: `drop-shadow(0 0 50px rgba(40,150,255,0.55)) ${gri ? "grayscale(1) brightness(0.8)" : ""}` }} />
    </div>
  );
};

// Kelime "çakma" efekti: büyükten küçüğe oturur
const Cak: React.FC<{ children: React.ReactNode; d?: number; size: number; color?: string; glow?: boolean; style?: React.CSSProperties }> = ({
  children, d = 0, size, color = "white", glow, style,
}) => {
  const f = useCurrentFrame();
  const p = ip(f, d, d + 6, 0, 1);
  const sc = interpolate(p, [0, 1], [1.9, 1]);
  return (
    <div style={{ fontFamily: "Anton", fontSize: size, lineHeight: 1.12, paddingTop: size * 0.12, color, opacity: p,
      transform: `scale(${sc})`, textAlign: "center",
      textShadow: glow ? `0 0 50px rgba(40,150,255,0.7), 0 6px 0 rgba(0,0,0,0.5)` : "0 6px 30px rgba(0,0,0,0.7)", ...style }}>
      {children}
    </div>
  );
};

const Kicker: React.FC<{ text: string }> = ({ text }) => {
  const f = useCurrentFrame();
  const w = ip(f, 0, 10, 0, 1);
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 16, opacity: w }}>
      <div style={{ width: 60 * w, height: 6, background: BUZ }} />
      <span style={{ fontFamily: "Oswald", fontWeight: 700, fontSize: 40, letterSpacing: 8, color: BUZ }}>{text}</span>
      <div style={{ width: 60 * w, height: 6, background: BUZ }} />
    </div>
  );
};

const Sayac: React.FC<{ from: number; to: number; a: number; b: number; style?: React.CSSProperties; sonek?: string }> = ({ from, to, a, b, style, sonek = "" }) => {
  const f = useCurrentFrame();
  return <span style={style}>{Math.round(ip(f, a, b, from, to))}{sonek}</span>;
};

const Ust: React.FC<{ children: React.ReactNode; top?: number }> = ({ children, top = 190 }) => (
  <AbsoluteFill style={{ alignItems: "center", paddingTop: top }}>{children}</AbsoluteFill>
);

/* ---------- sahneler (yerel kare, sahne başı = 0) ---------- */

const S1 = () => (<><Foto src="tribun.jpg" ton karart={0.45} /><Ust top={330}>
  <Cak size={130}>TÜRK FUTBOL</Cak><Cak size={270} color={BUZ} glow d={5}>TARİHİ</Cak></Ust></>);

const S2 = () => (<><Foto src="stadyum2.jpg" blur={6} karart={0.5} />
  <Kesim src="arda_portre_k.png" h={1250} d={0} /><Ust top={200}><Cak size={240} color={BUZ} glow d={4}>İLK KEZ</Cak></Ust></>);

const S3: React.FC = () => {
  const f = useCurrentFrame();
  const dus = yay(f, 0, 9);
  return (<><Izgara />
    <div style={{ position: "absolute", left: "50%", top: 980, width: 860, transform: `translate(-50%, ${(1 - dus) * -900}px) rotate(${(1 - dus) * -12}deg)` }}>
      <Img src={staticFile("para_k.png")} style={{ width: "100%", filter: "drop-shadow(0 30px 60px rgba(0,0,0,0.7))" }} />
    </div>
    <Ust top={250}>
      <Sayac from={0} to={100} a={2} b={fr(1.0)} style={{ fontFamily: "Anton", fontSize: 330, lineHeight: 1.1, color: "white", textShadow: `0 0 60px ${MAVI}` }} />
      <Cak size={120} color={BUZ} glow d={fr(0.3)}>MİLYON €</Cak>
    </Ust></>);
};

const S4: React.FC = () => {
  const f = useCurrentFrame();
  return (<><Foto src="stadyum2.jpg" blur={8} karart={0.45} />
    <Kesim src="arda_sevinc_k.png" h={1150} from="sag" bottom={260} />
    <Ust top={170}><div style={{ display: "flex", gap: 0 }}>
      {"ARDA GÜLER".split("").map((h, i) => (
        <span key={i} style={{ fontFamily: "Anton", fontSize: 200, lineHeight: 1.15, color: i < 4 ? "white" : BUZ, whiteSpace: "pre",
          display: "inline-block", opacity: ip(f, i * 1.2, i * 1.2 + 4, 0, 1),
          transform: `translateY(${ip(f, i * 1.2, i * 1.2 + 6, -120, 0)}px)`, textShadow: "0 8px 30px rgba(0,0,0,0.7)" }}>{h}</span>))}
    </div></Ust></>);
};

const S5: React.FC = () => {
  const f = useCurrentFrame();
  const kart = yay(f, 2, 14);
  const ok = ip(f, 22, 34, 0, 1);
  return (<><Izgara /><Ust top={300}>
    <Kicker text="TRANSFERMARKT" /><Cak size={110} d={2}>SON GÜNCELLEME</Cak>
    <div style={{ marginTop: 70, width: 900, padding: "40px 46px", borderRadius: 28, background: "rgba(255,255,255,0.06)",
      border: "2px solid rgba(64,214,255,0.35)", transform: `translateY(${(1 - kart) * 300}px)`, opacity: kart,
      boxShadow: "0 30px 80px rgba(0,0,0,0.5)" }}>
      <div style={{ fontFamily: "Oswald", fontWeight: 700, fontSize: 44, color: GRI, letterSpacing: 4 }}>PİYASA DEĞERİ</div>
      <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginTop: 20 }}>
        <span style={{ fontFamily: "Anton", fontSize: 92, color: "white" }}>ARDA GÜLER</span>
      </div>
      <div style={{ display: "flex", alignItems: "center", gap: 30, marginTop: 20 }}>
        <span style={{ fontFamily: "Anton", fontSize: 110, color: GRI, textDecoration: ok > 0.5 ? "line-through" : "none" }}>90 M€</span>
        <span style={{ fontFamily: "Anton", fontSize: 90, color: BUZ, opacity: ok, transform: `translateX(${(1 - ok) * -40}px)` }}>➜</span>
        <span style={{ fontFamily: "Anton", fontSize: 130, color: BUZ, opacity: ok, transform: `scale(${0.6 + 0.4 * ok})`, textShadow: `0 0 40px ${MAVI}` }}>100 M€</span>
      </div>
    </div></Ust></>);
};

const S6: React.FC = () => {
  const f = useCurrentFrame();
  const R = 290, C = 2 * Math.PI * R;
  const p = ip(f, 4, 40, 90 / 120, 100 / 120);
  const chip = yay(f, fr(1.0), 8);
  return (<><Izgara /><Ust top={280}>
    <Cak size={110}>DEĞERİNE</Cak>
    <div style={{ position: "relative", width: 700, height: 700, marginTop: 20 }}>
      <svg width={700} height={700} viewBox="0 0 700 700"><defs>
        <linearGradient id="g6" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={MAVI} /><stop offset="1" stopColor={BUZ} /></linearGradient>
        <filter id="gl6"><feGaussianBlur stdDeviation="14" /></filter></defs>
        <circle cx={350} cy={350} r={R} stroke="rgba(255,255,255,0.08)" strokeWidth={36} fill="none" />
        {[true, false].map((b) => <circle key={String(b)} cx={350} cy={350} r={R} stroke="url(#g6)" strokeWidth={36} fill="none" strokeLinecap="round"
          strokeDasharray={C} strokeDashoffset={C * (1 - p)} transform="rotate(-90 350 350)" filter={b ? "url(#gl6)" : undefined} />)}
      </svg>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
        <Sayac from={90} to={100} a={4} b={40} style={{ fontFamily: "Anton", fontSize: 240, color: "white", lineHeight: 1.1, textShadow: `0 0 50px ${MAVI}` }} />
        <div style={{ fontFamily: "Oswald", fontWeight: 700, fontSize: 46, color: BUZ, letterSpacing: 4 }}>MİLYON €</div>
      </AbsoluteFill>
    </div>
    <div style={{ marginTop: 10, padding: "12px 36px", borderRadius: 14, background: BUZ, color: ZEMIN, fontFamily: "Anton", fontSize: 76,
      transform: `scale(${chip}) rotate(${-4 * chip}deg)` }}>+10 MİLYON</div></Ust></>);
};

const S7: React.FC = () => {
  const f = useCurrentFrame();
  const k = fr(0.6);
  const yuz = yay(f, k, 9);
  return (<><Izgara /><AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 0 }}>
    <div style={{ fontFamily: "Anton", fontSize: 300, lineHeight: 1.1, color: f < k ? "white" : GRI, opacity: ip(f, 0, 5, 0, 1),
      transform: `scale(${f < k ? 1 : 0.7}) translateY(${f < k ? 0 : -60}px)`, textDecoration: f < k ? "none" : "line-through" }}>90</div>
    <div style={{ fontFamily: "Anton", fontSize: 460, lineHeight: 1.05, color: BUZ, transform: `scale(${yuz})`, opacity: yuz,
      textShadow: `0 0 80px ${MAVI}` }}>100</div></AbsoluteFill></>);
};

const S8: React.FC = () => (<><Foto src="stadyum2.jpg" blur={10} karart={0.6} />
  <Kesim src="arda_tanitim_k.png" h={1300} x={-170} bottom={-40} from="sol" />
  <AbsoluteFill style={{ alignItems: "flex-end", paddingTop: 330, paddingRight: 70 }}>
    <Cak size={120} d={2} style={{ textAlign: "right" }}>HİÇBİR</Cak>
    <Cak size={170} color={BUZ} glow d={8} style={{ textAlign: "right" }}>TÜRK</Cak>
    <Sequence from={fr(1.8)} layout="none"><Damga text="BAŞARAMADI" /></Sequence>
  </AbsoluteFill></>);

const Damga: React.FC<{ text: string }> = ({ text }) => {
  const f = useCurrentFrame();
  const p = ip(f, 0, 5, 0, 1);
  return (<div style={{ marginTop: 40, padding: "10px 30px", border: `8px solid ${BUZ}`, borderRadius: 16, fontFamily: "Anton", fontSize: 96,
    lineHeight: 1.2, color: BUZ, opacity: p, transform: `scale(${interpolate(p, [0, 1], [2.2, 1])}) rotate(-8deg)`,
    background: "rgba(8,12,22,0.7)" }}>{text}</div>);
};

const S9: React.FC = () => {
  const f = useCurrentFrame();
  const q = yay(f, 4, 7);
  const nab = 1 + 0.05 * Math.sin(f / 3.5);
  return (<><Izgara /><Ust top={260}>
    <Cak size={100}>PEKİ AYNI</Cak><Cak size={120} color={BUZ} d={4}>GÜNCELLEMEDE?</Cak>
    <div style={{ fontFamily: "Anton", fontSize: 620, lineHeight: 1.1, color: BUZ, transform: `scale(${q * nab}) rotate(${(1 - q) * 40}deg)`,
      textShadow: `0 0 90px ${MAVI}`, marginTop: -20 }}>?</div></Ust></>);
};

const S10: React.FC = () => (<><Foto src="stadyum2.jpg" blur={10} karart={0.6} gri />
  <Kesim src="arda_portre_k.png" h={1050} x={-230} from="sol" gri />
  <AbsoluteFill style={{ alignItems: "flex-end", paddingTop: 300, paddingRight: 70 }}>
    <Cak size={110} d={2} style={{ textAlign: "right" }}>ARDA</Cak>
    <Cak size={140} color={BUZ} glow d={7} style={{ textAlign: "right" }}>YERİNE</Cak>
    <Cak size={110} d={12} style={{ textAlign: "right" }}>OYNUYOR</Cak>
    <Sequence from={fr(2.2)} layout="none"><Damga text="ELEŞTİRİLİYOR" /></Sequence>
  </AbsoluteFill></>);

const S11: React.FC = () => {
  const f = useCurrentFrame();
  const k = yay(f, 0, 13);
  return (<><Izgara /><Ust top={260}>
    <Kicker text="RAKİBİ" />
    <div style={{ marginTop: 40, width: 640, height: 820, borderRadius: 34, overflow: "hidden", position: "relative",
      background: "linear-gradient(160deg, #10203A, #080C16)", border: `3px solid ${BUZ}`, transform: `scale(${k}) rotateY(${(1 - k) * 90}deg)`,
      boxShadow: `0 0 80px rgba(40,150,255,0.45)` }}>
      <svg viewBox="0 0 640 820" width={640} height={820}>
        <circle cx={320} cy={300} r={140} fill="#1C2A44" /><path d="M60 820 C 80 560, 560 560, 580 820 Z" fill="#1C2A44" />
        <text x={320} y={360} textAnchor="middle" fontFamily="Anton" fontSize={190} fill={BUZ} opacity={0.85}>?</text>
      </svg>
      <div style={{ position: "absolute", bottom: 0, left: 0, right: 0, padding: "26px 0", background: "rgba(8,12,22,0.85)", textAlign: "center" }}>
        <div style={{ fontFamily: "Anton", fontSize: 96, color: "white", lineHeight: 1.15 }}>YAN DIOMANDE</div>
      </div>
    </div></Ust></>);
};

const S12: React.FC = () => (<><Izgara /><AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
  <Cak size={110}>TEK SEFERDE</Cak>
  <Cak size={330} color={BUZ} glow d={3}>+30</Cak>
  <Cak size={130} d={6}>MİLYON €</Cak></AbsoluteFill></>);

const Bar: React.FC<{ ad: string; deger: number; kazanan: boolean; d: number }> = ({ ad, deger, kazanan, d }) => {
  const f = useCurrentFrame();
  const w = ip(f, d, d + 18, 0, deger / 120);
  return (<div style={{ width: 920 }}>
    <div style={{ fontFamily: "Anton", fontSize: 84, color: "white", lineHeight: 1.2 }}>{ad}</div>
    <div style={{ height: 120, borderRadius: 20, background: "rgba(255,255,255,0.07)", overflow: "hidden" }}>
      <div style={{ height: "100%", width: `${w * 100}%`, borderRadius: 20, display: "flex", alignItems: "center", justifyContent: "flex-end", paddingRight: 28,
        background: kazanan ? `linear-gradient(90deg, ${MAVI}, ${BUZ})` : "linear-gradient(90deg, #39445A, #6B778F)",
        boxShadow: kazanan ? `0 0 50px rgba(64,214,255,0.5)` : "none" }}>
        <Sayac from={0} to={deger} a={d} b={d + 18} style={{ fontFamily: "Anton", fontSize: 80, color: kazanan ? ZEMIN : "white" }} />
      </div></div></div>);
};

const S13 = () => (<><Izgara /><Ust top={330}><Kicker text="PİYASA DEĞERİ · M€" />
  <div style={{ display: "flex", flexDirection: "column", gap: 60, marginTop: 80 }}>
    <Bar ad="DIOMANDE" deger={120} kazanan d={0} /><Bar ad="ARDA" deger={100} kazanan={false} d={6} /></div></Ust></>);

const S14: React.FC = () => {
  const f = useCurrentFrame();
  const yorum = yay(f, fr(2.2), 9);
  return (<><Foto src="stadyum2.jpg" blur={8} karart={0.5} />
    <div style={{ position: "absolute", left: "50%", bottom: 0, height: 1500, transform: `translateX(-50%) scale(${1 + f * 0.004})`, transformOrigin: "50% 40%" }}>
      <Img src={staticFile("arda_2032_k.png")} style={{ height: "100%", filter: "drop-shadow(0 0 60px rgba(40,150,255,0.5))" }} />
    </div>
    <Ust top={150}><Cak size={130}>SENCE</Cak><Cak size={190} color={BUZ} glow d={5}>KAÇ EDER?</Cak>
      <div style={{ marginTop: 30, display: "flex", alignItems: "center", gap: 20, padding: "16px 44px", borderRadius: 60, background: BUZ, color: ZEMIN,
        fontFamily: "Anton", fontSize: 64, lineHeight: 1.2, transform: `scale(${yorum})` }}>💬 YORUMLARA YAZ</div></Ust></>);
};

const SAHNELER = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14];

/* ---------- kamera: vuruşlarda zoom darbesi + hafif sarsıntı ---------- */

const Kamera: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  let z = 0, sh = 0;
  for (const b of VURUS) {
    if (t >= b) { const d = t - b; z += 0.075 * Math.exp(-d * 9); sh += 14 * Math.exp(-d * 14); }
  }
  const x = Math.sin(f * 2.3) * sh, y = Math.cos(f * 1.7) * sh;
  return <AbsoluteFill style={{ transform: `scale(${1 + z}) translate(${x}px, ${y}px)` }}>{children}</AbsoluteFill>;
};

// her kesimde 5 karelik giriş: hafif büyükten oturma + bulanıklıktan netleşme (beyaz flaş yok)
const Giris: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ transform: `scale(${ip(f, 0, 6, 1.12, 1)})`, filter: `blur(${ip(f, 0, 5, 14, 0)}px)` }}>{children}</AbsoluteFill>;
};

/* ---------- altyazı ---------- */

const SAYFALAR: Kelime[][] = (() => {
  const out: Kelime[][] = []; let cur: Kelime[] = [];
  K.forEach((k, i) => { cur.push(k); const n = K[i + 1];
    if (cur.length >= 3 || /[.?!:]$/.test(k.w) || !n || n.s - k.e > 0.35) { out.push(cur); cur = []; } });
  return out;
})();

const Altyazi: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const idx = SAYFALAR.findIndex((p, i) => t >= p[0].s - 0.05 && t < (SAYFALAR[i + 1]?.[0].s ?? SON) - 0.05);
  if (idx < 0) return null;
  const sayfa = SAYFALAR[idx]; const g0 = fr(sayfa[0].s);
  const giris = ip(f, g0 - 2, g0 + 3, 0, 1);
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 300 }}>
      <div style={{ display: "flex", gap: 18, flexWrap: "wrap", justifyContent: "center", maxWidth: 940, opacity: giris, transform: `translateY(${(1 - giris) * 24}px)` }}>
        {sayfa.map((k, i) => {
          const aktif = t >= k.s && t < k.e + 0.08;
          const pop = aktif ? ip(f, fr(k.s), fr(k.s) + 3, 0.85, 1.08) : 1;
          return (<span key={i} style={{ fontFamily: "Anton", fontSize: 84, lineHeight: 1.25, color: aktif ? ZEMIN : t >= k.s ? "white" : "rgba(255,255,255,0.6)",
            background: aktif ? BUZ : "transparent", padding: "0 14px", borderRadius: 12, transform: `scale(${pop})`,
            textShadow: aktif ? "none" : "0 4px 0 rgba(0,0,0,0.9), 0 8px 24px rgba(0,0,0,0.8)" }}>
            {k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr")}</span>);
        })}
      </div>
    </AbsoluteFill>
  );
};

const Ilerleme: React.FC = () => {
  const f = useCurrentFrame();
  return <div style={{ position: "absolute", left: 0, bottom: 0, height: 10, width: `${(f / TOPLAM) * 100}%`, background: `linear-gradient(90deg, ${MAVI}, ${BUZ})` }} />;
};

export const FanSporV2: React.FC<{ sesYok?: boolean }> = ({ sesYok }) => (
  <AbsoluteFill style={{ backgroundColor: ZEMIN }}>
    <Kamera>
      {SAHNELER.map((S, i) => (
        <Sequence key={i} name={`Sahne ${i + 1}`} from={fr(KES[i])} durationInFrames={fr(KES[i + 1]) - fr(KES[i])}>
          <Giris><S /></Giris>
        </Sequence>
      ))}
    </Kamera>
    <Altyazi />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 60, width: 120 }} />
    <Ilerleme />
    {!sesYok && <Audio src={staticFile("ses_dogal.wav")} />}
    <Audio src={staticFile("muzik.mp3")} volume={(x) => interpolate(x, [0, 15, TOPLAM - 30, TOPLAM], [0, 0.07, 0.07, 0], { extrapolateRight: "clamp" })} />
    <Sequence from={0} durationInFrames={fr(2)}><Audio src={staticFile("tribun.mp3")} volume={0.06} /></Sequence>
    {KES.slice(1, -1).map((k, i) => (
      <Sequence key={`w${i}`} from={Math.max(0, fr(k) - 4)} durationInFrames={fr(1)}><Audio src={staticFile("whoosh.mp3")} volume={0.07} /></Sequence>))}
    {VURUS.map((v, i) => (
      <Sequence key={`v${i}`} from={Math.max(0, fr(v - 0.12))} durationInFrames={fr(0.6)}><Audio src={staticFile("vurus.mp3")} volume={(x) => interpolate(x, [0, 8, 18], [0.05, 0.05, 0], { extrapolateRight: "clamp" })} /></Sequence>))}
  </AbsoluteFill>
);

export const V2Composition = () => (
  <Composition id="FanSporV2" component={FanSporV2} durationInFrames={TOPLAM} fps={FPS} width={1080} height={1920} />
);
