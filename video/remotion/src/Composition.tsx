import React from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  Easing,
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { TransitionSeries, linearTiming } from "@remotion/transitions";
import { wipe } from "@remotion/transitions/wipe";
import { slide } from "@remotion/transitions/slide";
import { loadFont } from "@remotion/fonts";
import kelimeler from "./kelimeler.json";

loadFont({ family: "Anton", url: staticFile("Anton-Regular.ttf") });
loadFont({ family: "Oswald", url: staticFile("Oswald.ttf"), weight: "700" });

const FPS = 30;
const T = 9; // geçiş süresi (kare)
const ZEMIN = "#080C16";
const BUZ = "#40D6FF";
const MAVI = "#2896FF";
const GRI = "#6B778F";

type Kelime = { w: string; s: number; e: number };
const K = kelimeler as Kelime[];
const bas = (w: string) => K.find((k) => k.w.startsWith(w))!.s;
const SON = K[K.length - 1].e + 1.0;
const kes = [0, bas("Transfermarkt"), bas("Peki"), bas("Sence"), SON].map((x) => Math.round(x * FPS));
const sure = (i: number) => kes[i + 1] - kes[i] + (i < 3 ? T : 0);
const TOPLAM = kes[4];

const ease = Easing.bezier(0.16, 1, 0.3, 1);
const ip = (f: number, a: number, b: number, x: number, y: number) =>
  interpolate(f, [a, b], [x, y], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });

/* ---------- ortak parçalar ---------- */

const Izgara: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill
      style={{
        backgroundColor: ZEMIN,
        backgroundImage: `radial-gradient(ellipse 70% 45% at 50% 38%, rgba(40,150,255,0.28), transparent 70%),
          linear-gradient(rgba(64,214,255,0.06) 1px, transparent 1px),
          linear-gradient(90deg, rgba(64,214,255,0.06) 1px, transparent 1px)`,
        backgroundSize: `100% 100%, 90px 90px, 90px 90px`,
        backgroundPosition: `0 0, 0 ${f * 0.6}px, 0 ${f * 0.6}px`,
      }}
    />
  );
};

const Kicker: React.FC<{ text: string; delay?: number }> = ({ text, delay = 0 }) => {
  const f = useCurrentFrame();
  const w = ip(f, delay, delay + 14, 0, 1);
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 18, opacity: w }}>
      <div style={{ width: 70 * w, height: 6, background: BUZ, borderRadius: 3 }} />
      <span style={{ fontFamily: "Oswald", fontWeight: 700, fontSize: 40, letterSpacing: 8, color: BUZ }}>{text}</span>
      <div style={{ width: 70 * w, height: 6, background: BUZ, borderRadius: 3 }} />
    </div>
  );
};

const Sayac: React.FC<{ from: number; to: number; start: number; dur: number; style?: React.CSSProperties }> = ({
  from, to, start, dur, style,
}) => {
  const f = useCurrentFrame();
  const v = Math.round(ip(f, start, start + dur, from, to));
  return <span style={style}>{v}</span>;
};

/* ---------- sahneler ---------- */

const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s1 = spring({ frame: f - 3, fps, config: { damping: 12, mass: 0.7 } });
  const s2 = spring({ frame: f - 14, fps, config: { damping: 14 } });
  const isik = interpolate(f, [18, 48], [-120, 220], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill>
      <Img src={staticFile("para.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover",
        transform: `scale(${1.15 - f * 0.0012}) translateY(${f * 0.4}px)` }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,12,22,0.92) 0%, rgba(8,12,22,0.2) 45%, rgba(8,12,22,0.85) 100%)" }} />
      <AbsoluteFill style={{ alignItems: "center", paddingTop: 210 }}>
        <div style={{ fontFamily: "Anton", fontSize: 150, color: "white", transform: `scale(${0.6 + 0.4 * s1})`, opacity: s1,
          textShadow: "0 8px 40px rgba(0,0,0,0.6)" }}>
          <Sayac from={0} to={100} start={3} dur={24} /> MİLYON €
        </div>
        <div style={{ position: "relative", overflow: "hidden", marginTop: -10 }}>
          <div style={{ fontFamily: "Anton", fontSize: 260, lineHeight: 1.05, color: BUZ,
            transform: `translateY(${(1 - s2) * 110}%)`, textShadow: `0 0 60px rgba(40,150,255,0.55)` }}>
            İLK TÜRK
          </div>
          <div style={{ position: "absolute", top: 0, bottom: 0, left: `${isik}%`, width: "35%",
            background: "linear-gradient(100deg, transparent, rgba(255,255,255,0.55), transparent)", mixBlendMode: "overlay" }} />
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Halka: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const R = 300, C = 2 * Math.PI * R;
  const p = ip(f, 8, 52, 0, 100 / 120);
  const chip = spring({ frame: f - 50, fps, config: { damping: 10 } });
  const nab = 1 + 0.03 * Math.sin(f / 5) * ip(f, 52, 60, 0, 1);
  return (
    <AbsoluteFill>
      <Izgara />
      <AbsoluteFill style={{ alignItems: "center", paddingTop: 200, gap: 18 }}>
        <Kicker text="TRANSFERMARKT" />
        <div style={{ fontFamily: "Anton", fontSize: 130, color: "white", opacity: ip(f, 4, 16, 0, 1),
          transform: `translateY(${ip(f, 4, 18, 40, 0)}px)` }}>ARDA GÜLER</div>
        <div style={{ position: "relative", width: 720, height: 720, transform: `scale(${nab})` }}>
          <svg width={720} height={720} viewBox="0 0 720 720">
            <defs>
              <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0" stopColor={MAVI} /><stop offset="1" stopColor={BUZ} />
              </linearGradient>
              <filter id="glow"><feGaussianBlur stdDeviation="12" /></filter>
            </defs>
            <circle cx={360} cy={360} r={R} stroke="rgba(255,255,255,0.08)" strokeWidth={34} fill="none" />
            <circle cx={360} cy={360} r={R} stroke="url(#g)" strokeWidth={34} fill="none" strokeLinecap="round"
              strokeDasharray={C} strokeDashoffset={C * (1 - p)} transform="rotate(-90 360 360)" filter="url(#glow)" opacity={0.7} />
            <circle cx={360} cy={360} r={R} stroke="url(#g)" strokeWidth={34} fill="none" strokeLinecap="round"
              strokeDasharray={C} strokeDashoffset={C * (1 - p)} transform="rotate(-90 360 360)" />
          </svg>
          <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
            <Sayac from={90} to={100} start={8} dur={44}
              style={{ fontFamily: "Anton", fontSize: 250, color: "white", lineHeight: 1, textShadow: `0 0 50px ${MAVI}` }} />
            <div style={{ fontFamily: "Oswald", fontWeight: 700, fontSize: 48, color: BUZ, letterSpacing: 4 }}>MİLYON €</div>
          </AbsoluteFill>
        </div>
        <div style={{ marginTop: -20, padding: "14px 34px", borderRadius: 14, background: BUZ, color: ZEMIN,
          fontFamily: "Anton", fontSize: 58, transform: `scale(${chip})` }}>+10 MİLYON</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Bar: React.FC<{ ad: string; deger: number; not: string; kazanan: boolean; delay: number }> = ({ ad, deger, not, kazanan, delay }) => {
  const f = useCurrentFrame();
  const w = ip(f, delay, delay + 36, 0, deger / 120);
  return (
    <div style={{ width: 900, opacity: ip(f, delay - 6, delay + 6, 0, 1) }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginBottom: 14 }}>
        <span style={{ fontFamily: "Anton", fontSize: 76, color: "white" }}>{ad}</span>
        <span style={{ fontFamily: "Oswald", fontWeight: 700, fontSize: 46, color: kazanan ? BUZ : GRI }}>{not}</span>
      </div>
      <div style={{ height: 96, borderRadius: 18, background: "rgba(255,255,255,0.07)", overflow: "hidden" }}>
        <div style={{ height: "100%", width: `${w * 100}%`, borderRadius: 18, display: "flex", alignItems: "center",
          justifyContent: "flex-end", paddingRight: 26,
          background: kazanan ? `linear-gradient(90deg, ${MAVI}, ${BUZ})` : "linear-gradient(90deg, #39445A, #6B778F)",
          boxShadow: kazanan ? `0 0 40px rgba(64,214,255,0.45)` : "none" }}>
          <Sayac from={0} to={deger} start={delay} dur={36}
            style={{ fontFamily: "Anton", fontSize: 64, color: kazanan ? ZEMIN : "white" }} />
        </div>
      </div>
    </div>
  );
};

const Kiyas: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const roz = spring({ frame: f - 70, fps, config: { damping: 9 } });
  return (
    <AbsoluteFill>
      <Izgara />
      <AbsoluteFill style={{ alignItems: "center", paddingTop: 230, gap: 26 }}>
        <Kicker text="AYNI GÜNCELLEME" />
        <div style={{ fontFamily: "Anton", fontSize: 120, color: "white", opacity: ip(f, 4, 16, 0, 1) }}>PİYASA DEĞERİ</div>
        <div style={{ display: "flex", flexDirection: "column", gap: 60, marginTop: 50 }}>
          <Bar ad="DIOMANDE" deger={120} not="+30 M€" kazanan delay={14} />
          <Bar ad="ARDA" deger={100} not="+10 M€" kazanan={false} delay={30} />
        </div>
        <div style={{ marginTop: 40, padding: "16px 40px", borderRadius: 14, border: `4px solid ${BUZ}`, color: BUZ,
          fontFamily: "Anton", fontSize: 64, transform: `scale(${roz}) rotate(${-3 * roz}deg)` }}>+30 MİLYON</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Kapanis: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const a = spring({ frame: f - 4, fps, config: { damping: 13 } });
  const b = spring({ frame: f - 14, fps, config: { damping: 11 } });
  return (
    <AbsoluteFill>
      <Img src={staticFile("stadyum.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${1.05 + f * 0.001})` }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,12,22,0.9) 0%, rgba(8,12,22,0.25) 50%, rgba(8,12,22,0.9) 100%)" }} />
      <AbsoluteFill style={{ alignItems: "center", paddingTop: 230 }}>
        <div style={{ fontFamily: "Anton", fontSize: 220, color: "white", transform: `translateY(${(1 - a) * -80}px)`, opacity: a }}>ARDA</div>
        <div style={{ fontFamily: "Anton", fontSize: 200, color: BUZ, transform: `scale(${b})`, textShadow: `0 0 60px rgba(40,150,255,0.6)` }}>KAÇ EDER?</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* ---------- kelime kelime altyazı ---------- */

const SAYFALAR: Kelime[][] = (() => {
  const out: Kelime[][] = [];
  let cur: Kelime[] = [];
  K.forEach((k, i) => {
    cur.push(k);
    const sonraki = K[i + 1];
    if (cur.length >= 3 || /[.?!:]$/.test(k.w) || !sonraki || sonraki.s - k.e > 0.35) { out.push(cur); cur = []; }
  });
  return out;
})();

const Altyazi: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const idx = SAYFALAR.findIndex((p, i) => t >= p[0].s - 0.05 && t < (SAYFALAR[i + 1]?.[0].s ?? SON) - 0.05);
  if (idx < 0) return null;
  const sayfa = SAYFALAR[idx];
  const g0 = Math.round(sayfa[0].s * FPS);
  const giris = ip(f, g0 - 2, g0 + 4, 0, 1);
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 330 }}>
      <div style={{ display: "flex", gap: 22, flexWrap: "wrap", justifyContent: "center", maxWidth: 920,
        transform: `translateY(${(1 - giris) * 30}px)`, opacity: giris }}>
        {sayfa.map((k, i) => {
          const aktif = t >= k.s && t < k.e + 0.08;
          const gecti = t >= k.s;
          const pop = aktif ? ip(f, Math.round(k.s * FPS), Math.round(k.s * FPS) + 4, 0.85, 1.08) : 1;
          return (
            <span key={i} style={{ fontFamily: "Anton", fontSize: 92,
              color: aktif ? ZEMIN : gecti ? "white" : "rgba(255,255,255,0.55)",
              background: aktif ? BUZ : "transparent", padding: "0 16px", borderRadius: 14,
              transform: `scale(${pop})`, textShadow: aktif ? "none" : "0 4px 0 rgba(0,0,0,0.85), 0 8px 24px rgba(0,0,0,0.7)" }}>
              {k.w.replace(/[.,?!:]/g, "").toLocaleUpperCase("tr")}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

/* ---------- ana video ---------- */

const Ilerleme: React.FC = () => {
  const f = useCurrentFrame();
  return <div style={{ position: "absolute", left: 0, bottom: 0, height: 10, width: `${(f / TOPLAM) * 100}%`,
    background: `linear-gradient(90deg, ${MAVI}, ${BUZ})` }} />;
};

export const FanSporVideo: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: ZEMIN }}>
    <TransitionSeries>
      <TransitionSeries.Sequence name="Hook" durationInFrames={sure(0)}><Hook /></TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={wipe({ direction: "from-right" })} timing={linearTiming({ durationInFrames: T })} />
      <TransitionSeries.Sequence name="Halka" durationInFrames={sure(1)}><Halka /></TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={slide({ direction: "from-bottom" })} timing={linearTiming({ durationInFrames: T })} />
      <TransitionSeries.Sequence name="Kıyas" durationInFrames={sure(2)}><Kiyas /></TransitionSeries.Sequence>
      <TransitionSeries.Transition presentation={wipe({ direction: "from-left" })} timing={linearTiming({ durationInFrames: T })} />
      <TransitionSeries.Sequence name="Kapanış" durationInFrames={sure(3)}><Kapanis /></TransitionSeries.Sequence>
    </TransitionSeries>
    <Altyazi />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 60, left: 60, width: 120 }} />
    <Audio src={staticFile("ses.mp3")} />
    <Audio src={staticFile("muzik.mp3")} volume={(fr) => interpolate(fr, [0, 15, TOPLAM - 30, TOPLAM], [0, 0.12, 0.12, 0], { extrapolateRight: "clamp" })} />
    <Ilerleme />
  </AbsoluteFill>
);

export const MyComposition = () => (
  <Composition id="FanSpor" component={FanSporVideo} durationInFrames={TOPLAM} fps={FPS} width={1080} height={1920} />
);
