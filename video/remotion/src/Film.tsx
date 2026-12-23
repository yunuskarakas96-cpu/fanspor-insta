// "23 Nisan" bölüm 1-10. Zamanlar anlatıma bağlı (film_zaman.json), bölüm içi saniye.
import React from "react";
import { AbsoluteFill, Composition, Img, OffthreadVideo, Sequence, useCurrentFrame } from "remotion";
import Z from "./film_zaman.json";
import { D, Duman, E, FPS, Flas, Foto, Goster, Kart as KartHam, Kat, KOYU, Klip, Res, Sis, Toz, ip, rnd, useT } from "./Duello";
const BUZ = "#9FD3FF", ALTIN = "#E9C988", BORDO = "#E0527A", BANT = 138;
type S = { t: number; d: number; x: string; w: [string, number][] };
const ZZ = Z as unknown as Record<string, { sure: number; l: S[] }>;
export const W = (b: number, n: number, i: number) => ZZ[b].l[n - 1].w[i][1];
const Sahne: React.FC<{ a: number; b: number; gir?: number; cik?: number; children: React.ReactNode }> = Goster;
/* tam ekran klip (16:9 ya da 2.36) */
export const Vid: React.FC<{ s: string; a: number; b: number; bas?: number; hiz?: number; k?: [number, number]; org?: string; f?: string; dy?: number }> = ({ s, a, b, bas = 0, hiz = 1, k = [1, 1.05], org = "50% 50%", dy = 0, f = "saturate(.72) contrast(1.12) brightness(.8)" }) => { const t = useT(); if (t < a - 1e-6 || t >= b) return null;
  return (<AbsoluteFill style={{ background: "#000", overflow: "hidden" }}><Sequence from={Math.round(a * FPS)} layout="none"><OffthreadVideo muted startFrom={Math.round(bas * FPS)} playbackRate={hiz} src={D(s)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", transformOrigin: org, transform: `translateY(${dy}px) scale(${ip(t, a, b, k[0], k[1], E.lin)})`, filter: f }} /></Sequence>
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(10,24,48,.28), rgba(6,12,26,.12) 50%, rgba(4,8,16,.45)), radial-gradient(ellipse 78% 88% at 50% 50%, transparent 45%, rgba(2,4,9,.72) 100%)" }} /></AbsoluteFill>); };
export const Kart: React.FC<React.ComponentProps<typeof KartHam>> = (q) => { const t = useT(), a = q.a as number, b = q.b as number; if (t < a || t > b) return null; const o = ip(t, a, a + 0.6, 0, 1) * (1 - ip(t, b - 0.5, b, 0, 1)); return <><AbsoluteFill style={{ opacity: o, background: `radial-gradient(ellipse 58% 46% at ${q.x ? 56 : 14}% 84%, rgba(2,4,9,.88), rgba(2,4,9,.5) 45%, transparent 75%)` }} /><KartHam {...q} /></>; };
export const Bolum: React.FC<{ no: string; ad: string; a?: number }> = ({ no, ad, a = 0.35 }) => { const t = useT(), b = a + 2.9; if (t < a || t > b) return null; const p = ip(t, a, a + 1.1, 0, 1, E.out), o = p * (1 - ip(t, b - 0.6, b, 0, 1));
  return <><AbsoluteFill style={{ opacity: o, background: "radial-gradient(ellipse 46% 50% at 90% 24%, rgba(2,4,9,.92), rgba(2,4,9,.55) 45%, transparent 75%)" }} /><div style={{ position: "absolute", right: 150, top: 205, textAlign: "right", opacity: o, fontFamily: "OswaldV", color: "white" }}><div style={{ fontSize: 26, fontWeight: 300, letterSpacing: 12, color: ALTIN, marginRight: -12 }}>{no}</div><div style={{ height: 1.5, width: 190 * p, background: ALTIN, margin: "14px 0 14px auto", opacity: 0.7 }} /><div style={{ fontSize: 46, fontWeight: 300, letterSpacing: 9 + (1 - p) * 10, marginRight: -9, textShadow: "0 0 26px rgba(0,0,0,.8)" }}>{ad}</div></div></>; };
export const Yaz: React.FC<{ a: number; b: number; x?: number; y?: number; boy?: number; renk?: string; kalin?: number; harf?: number; alt?: string; children: React.ReactNode }> = ({ a, b, x = 960, y = 540, boy = 300, renk = "white", kalin = 200, harf = 12, alt, children }) => { const t = useT(); if (t < a || t > b) return null; const p = ip(t, a, a + 0.5, 0, 1, E.out);
  return <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${1.05 - 0.05 * p + (t - a) * 0.006})`, textAlign: "center", whiteSpace: "nowrap", opacity: p * (1 - ip(t, b - 0.4, b, 0, 1)), fontFamily: "OswaldV", color: renk, fontWeight: kalin, fontSize: boy, letterSpacing: harf, lineHeight: 1.05, textShadow: "0 0 70px rgba(0,0,0,.75)" }}>{children}{alt && <div style={{ fontSize: Math.max(28, boy * 0.13), fontWeight: 300, letterSpacing: 10, color: "#D5E6F8", marginTop: 14 }}>{alt}</div>}</div>; };
export const Yari: React.FC<{ a: number; b: number; sol: React.ReactNode; sag: React.ReactNode; ac?: number }> = ({ a, b, sol, sag, ac = 0.9 }) => { const t = useT(); if (t < a - 1e-6 || t >= b) return null; const p = ip(t, a, a + ac, 0, 1, E.out), k = (1 - p) * 90;
  return (<AbsoluteFill style={{ background: "#020308" }}><div style={{ position: "absolute", inset: 0, clipPath: "polygon(0 0, 985px 0, 925px 1080px, 0 1080px)", transform: `translateY(${k}px)`, opacity: p }}>{sol}</div><div style={{ position: "absolute", inset: 0, clipPath: "polygon(995px 0, 1920px 0, 1920px 1080px, 935px 1080px)", transform: `translateY(${-k}px)`, opacity: p }}>{sag}</div></AbsoluteFill>); };
/* ikisi yan yana: biri silinir */
const Eksik: React.FC<{ a: number; b: number; giden: "m" | "r"; ne: number }> = ({ a, b, giden, ne }) => { const t = useT(); if (t < a - 1e-6 || t >= b) return null; const u = t - a, y = 1 - ip(t, ne, ne + 1.7, 0, 1);
  return (<AbsoluteFill style={{ background: KOYU }}><Res s="f32.jpg" k={1.2} y={-u * 5} f="blur(4px) brightness(.7)" org="50% 30%" /><Duman y={250} o={0.13} />
    <Kat s="m10" ax={230} ay={400} x={650 - u * 6} y={560} k={0.98 + u * 0.007} o={giden === "m" ? y : 1} f={giden === "m" ? `blur(${(1 - y) * 16}px)` : undefined} /><Kat s="r10" ax={300} ay={400} x={1280 + u * 6} y={530} k={0.98 + u * 0.007} o={giden === "r" ? y : 1} f={giden === "r" ? `blur(${(1 - y) * 16}px)` : undefined} />
    <Sis bas={a} o={0.26} y={300} k={1.5} /><AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 45%, rgba(4,6,11,.95) 90%), radial-gradient(ellipse 75% 85% at 50% 45%, transparent 45%, rgba(2,4,9,.7) 100%)" }} /></AbsoluteFill>); };
/* tribün ışıkları: her ışık bir gol / bir maç */
const Isik: React.FC<{ n: number; a: number; sure: number; renk?: (i: number) => string; kol?: number; boy?: number; y?: number; ara?: number }> = ({ n, a, sure, renk = () => "#FFF4DC", kol = 23, boy = 30, y = 540, ara = 72 }) => { const t = useT(), sat = Math.ceil(n / kol);
  return <>{Array.from({ length: n }, (_, i) => { const c = i % kol, r = Math.floor(i / kol), en = r === sat - 1 ? n - r * kol : kol, on = a + (i / n) * sure, p = t < on ? 0 : ip(t, on, on + 0.3, 0, 1, E.out), pr = 1 + 0.9 * Math.exp(-Math.max(0, t - on) * 5) * (t >= on ? 1 : 0), x = 960 + (c - (en - 1) / 2) * ara, yy = y + (r - (sat - 1) / 2) * ara;
    return <div key={i} style={{ position: "absolute", left: x - boy * 2.5, top: yy - boy * 2.5, width: boy * 5, height: boy * 5, opacity: 0.05 + 0.95 * p * (0.93 + 0.07 * Math.sin(t * 6 + i)), transform: `scale(${pr})`, background: `radial-gradient(circle, #fff 5%, ${renk(i)} 13%, ${renk(i)}33 30%, transparent 62%)` }} />; })}</>; };

/* ================= bölümler ================= */
const B1: React.FC = () => (<>
  <Sahne a={0} b={5.3} gir={1}><Vid s="k_ada.mp4" a={0} b={5.3} bas={0.5} k={[1.05, 1.16]} f="saturate(.5) contrast(1.15) brightness(.5) hue-rotate(8deg)" /><Bolum no="BİR" ad="İKİ ÇOCUK" /><Kart a={2.3} b={5.3} ust="MADEIRA" alt="PORTEKİZ" y={735} /></Sahne>
  <Foto s="rcocuk" a={5.3} b={7.7} p={[0.5, 0.29, 0.98]} q={[0.5, 0.275, 1.1]} />
  <Klip s="p_h.mp4" bas={0} a={7.7} b={12.05} k={[1, 1.08]} org="36% 45%" />
  <Sahne a={12.05} b={15} cik={0.9}><Foto s="rcocuk" a={12.05} b={15} p={[0.5, 0.26, 1.75]} q={[0.5, 0.262, 1.98]} f="brightness(.72) saturate(.6)" vin={0.95} /></Sahne>
  <Sahne a={15} b={19.35} gir={0.6}><Vid s="k_cocuk.mp4" a={15} b={19.35} bas={0.6} k={[1.12, 1.2]} f="saturate(.55) sepia(.22) contrast(1.1) brightness(.68)" /><Kart a={15.3} b={19.3} ust="ROSARIO" alt="ARJANTİN" y={735} /></Sahne>
  <Foto s="mcocuk" a={19.35} b={23.15} p={[0.52, 0.25, 1.01]} q={[0.52, 0.235, 1.17]} />
  <Foto s="mgenc" a={23.15} b={27.3} p={[0.47, 0.46, 1.04]} q={[0.44, 0.43, 1.2]} />
  <Sahne a={27.3} b={31.45}><Foto s="mnew" a={27.3} b={31.45} p={[0.5, 0.2, 0.74]} q={[0.5, 0.175, 0.86]} px={1330} f="brightness(.8)" /><Kart a={27.5} b={31.4} ust="14 ARALIK 2000" alt="BARCELONA" y={700} /></Sahne>
  <Klip s="p_j.mp4" bas={0} a={31.45} b={37.3} k={[1.02, 1.14]} org="60% 55%" />
  <Foto s="pec" a={37.3} b={41.7} p={[0.493, 0.43, 1.75]} q={[0.493, 0.442, 2.45]} d={0} tek={false}><Cizgi /></Foto>
  <Foto s="pec" a={41.7} b={46.7} p={[0.49, 0.46, 1.36]} q={[0.5, 0.5, 1.04]} d={0} />
  <Sahne a={46.7} b={56.7} cik={1.6}><Yari a={46.7} b={56.7} sol={<Foto s="rcocuk" a={46.7} b={56.7} p={[0.5, 0.3, 0.72]} q={[0.5, 0.285, 0.84]} px={490} />} sag={<Foto s="mcocuk" a={46.7} b={56.7} p={[0.52, 0.27, 0.66]} q={[0.52, 0.25, 0.77]} px={1430} />} /></Sahne></>);
const Cizgi: React.FC = () => { const t = useT(), p = ip(t, W(1, 10, 4), W(1, 10, 4) + 1.3, 0, 1, E.io); return <div style={{ position: "absolute", left: 962, top: 700, width: 452 * p, height: 34, background: "#FFD45E", transform: "rotate(-4.6deg)", transformOrigin: "0 50%", borderRadius: 4, opacity: 0.85 }} />; };

const B2: React.FC = () => (<>
  <Sahne a={0} b={6.6} gir={0.8}><Foto s="kupa08" a={0} b={6.6} p={[0.36, 0.36, 1.42]} q={[0.45, 0.42, 1.12]} /><Bolum no="İKİ" ad="ROMA" /></Sahne>
  <Sahne a={6.6} b={11.1} cik={0.7}><Foto s="kupa08" a={6.6} b={11.1} p={[0.7, 0.42, 1.5]} q={[0.66, 0.36, 1.72]} f="brightness(.9)" /></Sahne>
  <Sahne a={11.1} b={18.5} gir={0.5}><Klip s="p_s.mp4" bas={0} a={11.1} b={18.5} k={[1, 1.07]} /><Kart a={11.9} b={15.2} ust="27 MAYIS 2009" alt="ŞAMPİYONLAR LİGİ FİNALİ  ·  ROMA" y={735} /></Sahne>
  <Foto s="kafa" a={18.5} b={22.05} p={[0.43, 0.17, 2.0]} q={[0.3, 0.22, 1.85]} d={0.02} e={E.sin} />
  <Foto s="kafa" a={22.05} b={26.95} p={[0.2, 0.3, 2.0]} q={[0.17, 0.32, 2.5]} px={760} />
  <Foto s="kafa" a={26.95} b={29.9} p={[0.45, 0.38, 1.22]} q={[0.5, 0.42, 1.03]} d={0.03} e={E.out} />
  <Sahne a={29.9} b={33.3}><Foto s="krampon" a={29.9} b={33.3} p={[0.45, 0.3, 0.84]} q={[0.45, 0.29, 0.9]} px={1300} /><Yaz a={30.1} b={33.3} x={560} y={520} boy={260}>2 – 0</Yaz></Sahne>
  <Sahne a={33.3} b={38} cik={0.8}><Foto s="krampon" a={33.3} b={38} p={[0.47, 0.2, 1.55]} q={[0.47, 0.175, 1.86]} /></Sahne>
  <Foto s="tanitim" a={38} b={41.55} p={[0.43, 0.25, 1.75]} q={[0.44, 0.4, 1.06]} d={0.04} e={E.sin} />
  <Sahne a={41.55} b={45.5} cik={1.3}><Foto s="mucadele" a={41.55} b={45.5} p={[0.45, 0.28, 1.03]} q={[0.47, 0.3, 1.16]} /></Sahne></>);

const B3: React.FC = () => (<>
  <Sahne a={0} b={3.6} gir={0.7}><Foto s="sirt" a={0} b={3.6} p={[0.225, 0.268, 1.9]} q={[0.225, 0.262, 2.15]} px={800} /><Bolum no="ÜÇ" ad="EL CLÁSICO" /></Sahne>
  <Foto s="sirt" a={3.6} b={7.2} p={[0.786, 0.243, 1.9]} q={[0.786, 0.237, 2.15]} px={1120} />
  <Sahne a={7.2} b={12.7}><Foto s="sirt" a={7.2} b={12.7} p={[0.45, 0.22, 1.0]} q={[0.45, 0.26, 1.1]} f="brightness(.62)" /><Kart a={7.4} b={9.5} ust="29 KASIM 2010" alt="NOU CAMP" y={735} /><Yaz a={W(3, 2, 3)} b={12.7} y={540} boy={300}>5 – 0</Yaz></Sahne>
  <Vid s="y_kafa0.mp4" a={12.7} b={15.85} k={[1.08, 1.16]} />
  <Sahne a={15.85} b={19.3}><Vid s="y_kafa2.mp4" a={15.85} b={19.3} k={[1.1, 1.22]} /><Kart a={16} b={19.2} ust="20 NİSAN 2011" alt="KRAL KUPASI FİNALİ  ·  UZATMALAR" y={735} /></Sahne>
  <Vid s="y_kafa1.mp4" a={19.3} b={23.05} k={[1.25, 1.5]} org="55% 45%" />
  <Vid s="k_kafa.mp4" a={23.05} b={26.2} bas={5.9} hiz={0.95} k={[1.02, 1.08]} org="50% 5%" dy={122} />
  <Sahne a={26.2} b={36.0}><Vid s="y_solo.mp4" a={26.2} b={30.35} k={[1.04, 1.12]} /><Vid s="k_solo.mp4" a={30.35} b={36.0} bas={2.0} k={[1.12, 1.34]} org="60% 45%" /><Kart a={26.4} b={30.2} ust="27 NİSAN 2011" alt="ŞAMPİYONLAR LİGİ YARI FİNALİ  ·  BERNABÉU" y={735} /></Sahne>
  <Sahne a={36.0} b={39.2} cik={0.5}><Vid s="y_hug.mp4" a={36.0} b={39.2} k={[1.05, 1.14]} /></Sahne>
  <Sahne a={39.2} b={42.4} gir={0.4}><AbsoluteFill style={{ background: "#000" }}><NouCamp a={39.2} b={42.4} /></AbsoluteFill><Kart a={39.5} b={42.3} ust="21 NİSAN 2012" alt="NOU CAMP" y={735} /></Sahne>
  <Vid s="y_calma.mp4" a={42.4} b={49.1} k={[1.03, 1.2]} org="50% 6%" dy={122} />
  <Vid s="k_kafa.mp4" a={49.1} b={W(3, 12, 2) - 0.05} bas={4.4} k={[1.2, 1.3]} /><Vid s="k_solo.mp4" a={W(3, 12, 2) - 0.05} b={W(3, 12, 4) - 0.05} bas={16.6} k={[1.05, 1.12]} /><Vid s="k_kafa.mp4" a={W(3, 12, 4) - 0.05} b={W(3, 12, 6) - 0.05} bas={6.8} k={[1.02, 1.08]} org="50% 5%" dy={122} /><Vid s="k_solo.mp4" a={W(3, 12, 6) - 0.05} b={54.3} bas={22.15} k={[1.05, 1.12]} />
  <Sahne a={54.3} b={61.7} cik={1.5}><Foto s="tunel" a={54.3} b={61.7} p={[0.5, 0.565, 1.35]} q={[0.5, 0.505, 1.03]} d={0.05} e={E.sin} /></Sahne></>);
export const NouCamp: React.FC<{ a: number; b: number }> = ({ a, b }) => { const t = useT(), k = ip(t, a, b, 0.8, 0.88, E.lin); return <><Img src={D("nc.jpg")} style={{ position: "absolute", left: 0, top: 0, width: 2640, height: 1199, maxWidth: "none", transformOrigin: "0 0", transform: `translate(${940 - 1115 * k}px, ${590 - 660 * k}px) scale(${k})`, filter: "brightness(.85)" }} /><AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 88% at 50% 48%, transparent 45%, rgba(2,4,9,.8) 100%)" }} /></>; };

const TOPLAR: [string, "R" | "M"][] = [["2008", "R"], ["2009", "M"], ["2010", "M"], ["2011", "M"], ["2012", "M"], ["2013", "R"], ["2014", "R"], ["2015", "M"], ["2016", "R"], ["2017", "R"]];
const OnYil: React.FC = () => { const t = useT(), a = 13.1; return (<AbsoluteFill style={{ background: "#030409" }}><AbsoluteFill style={{ background: "radial-gradient(ellipse 60% 55% at 50% 50%, rgba(150,110,45,.32), transparent 75%)" }} /><Toz n={30} seed={9} />
  <div style={{ position: "absolute", inset: 0, transform: `scale(${1 + (t - a) * 0.012})` }}>{TOPLAR.map(([y, k], i) => { const on = a + 0.25 + i * 0.38, p = ip(t, on, on + 0.6, 0, 1, E.out), x = 960 + (i - 4.5) * 172; if (t < on) return null;
    return <div key={y} style={{ position: "absolute", left: x - 70, top: 420, width: 140, textAlign: "center", opacity: p, transform: `translateY(${(1 - p) * 40}px)`, fontFamily: "OswaldV", color: "white" }}><Img src={D("altintop.png")} style={{ width: 132, height: 132, transform: `rotate(${(1 - p) * -90 + i * 20}deg)`, filter: "drop-shadow(0 0 26px rgba(233,190,100,.35))" }} /><div style={{ fontWeight: 300, fontSize: 32, letterSpacing: 3, marginTop: 16, color: ALTIN }}>{y}</div><div style={{ fontWeight: 400, fontSize: 25, letterSpacing: 3, marginTop: 6, color: k === "R" ? BUZ : "#F08CA9" }}>{k === "R" ? "RONALDO" : "MESSI"}</div></div>; })}</div></AbsoluteFill>); };
const B4: React.FC = () => { const t = useT(); return (<>
  <Sahne a={0} b={4.75} gir={0.5}><AbsoluteFill style={{ background: "#020308" }}><AbsoluteFill style={{ background: "radial-gradient(ellipse 60% 50% at 50% 50%, rgba(60,100,165,.3), transparent 75%)" }} /><Isik n={30} a={1.7} sure={2.0} kol={15} ara={92} y={520} /></AbsoluteFill><Bolum no="DÖRT" ad="RAKAMLAR" /><Yaz a={W(4, 1, 4)} b={4.75} y={790} boy={110} harf={16}>30</Yaz></Sahne>
  <Sahne a={4.75} b={9.6} cik={0.4}><Foto s="m91" a={4.75} b={9.6} p={[0.43, 0.21, 1.5]} q={[0.45, 0.28, 1.02]} d={0.05} e={E.sin} /></Sahne>
  <Sahne a={9.6} b={13.1} gir={0.2} cik={0.5}><AbsoluteFill style={{ background: "#020308" }}><AbsoluteFill style={{ background: "radial-gradient(ellipse 60% 55% at 50% 50%, rgba(170,45,85,.34), transparent 75%)" }} /><div style={{ position: "absolute", inset: 0, opacity: 0.62, transform: `scale(${1 + (t - 9.6) * 0.02})` }}><Isik n={91} a={9.65} sure={1.1} kol={23} ara={78} boy={26} renk={() => "#FF9DB6"} /></div></AbsoluteFill><Yaz a={10} b={13.1} boy={430} kalin={300} harf={6}>91</Yaz></Sahne>
  <Sahne a={13.1} b={19.6} cik={0.3}><OnYil /></Sahne>
  <Foto s="toren" a={19.6} b={22.6} p={[0.5, 0.35, 1.08]} q={[0.52, 0.33, 1.2]} />
  <Sahne a={22.6} b={27.3} cik={1.2}><Foto s="monaco" a={22.6} b={27.3} p={[0.74, 0.36, 1.5]} q={[0.82, 0.33, 2.0]} e={E.sin} /></Sahne></>); };

const B5: React.FC = () => (<>
  <Sahne a={0} b={6.8} gir={0.9}><Foto s="dk14" a={0} b={6.8} p={[0.5, 0.5, 1.03]} q={[0.5, 0.45, 1.36]} d={0.02} /><Bolum no="BEŞ" ad="CEVAP" /><Kart a={1.7} b={6.2} ust="13 TEMMUZ 2014" alt="MARACANÃ  ·  RIO DE JANEIRO" y={735} /></Sahne>
  <Foto s="dk14" a={6.8} b={11.6} p={[0.5, 0.42, 2.1]} q={[0.53, 0.43, 2.55]} d={0.02} vin={0.9} />
  <Sahne a={11.6} b={14.6} cik={1.1}><Foto s="dk14" a={11.6} b={14.6} p={[0.59, 0.47, 3.3]} q={[0.59, 0.46, 3.7]} d={0} vin={0.95} /></Sahne>
  <Sahne a={14.6} b={19.4} gir={0.4}><Foto s="boat1" a={14.6} b={19.4} p={[0.4, 0.3, 1.02]} q={[0.5, 0.33, 1.16]} d={0.05} /></Sahne>
  <Foto s="boat2" a={19.4} b={24.2} p={[0.17, 0.46, 1.75]} q={[0.55, 0.36, 1.1]} d={0.03} e={E.io} />
  <Foto s="boat2" a={24.2} b={27.7} p={[0.76, 0.25, 1.6]} q={[0.77, 0.23, 1.8]} />
  <Foto s="rucl" a={27.7} b={W(5, 8, 0) - 0.05} p={[0.5, 0.5, 0.98]} q={[0.5, 0.4, 1.05]} />
  {[["2016", 0, [0.62, 0.36, 1.7]], ["2017", 1, [0.24, 0.3, 1.5]], ["2018", 2, [0.45, 0.35, 1.05]]].map(([y, i, c], j) => { const a = W(5, 8, i as number) - 0.05, b = j < 2 ? W(5, 8, j + 1) - 0.05 : 37, k = c as [number, number, number]; return <Sahne key={y as string} a={a} b={b}><Foto s="rucl" a={a} b={b} p={k} q={[k[0], k[1] - 0.01, k[2] * 1.06]} f="brightness(.62)" /><Yaz a={a} b={j < 2 ? b + 0.4 : 33.9} x={400} y={740} boy={220} kalin={300}>{y as string}</Yaz></Sahne>; })}
  <Sahne a={37} b={42.6} cik={0.6}><AbsoluteFill style={{ background: "#020308" }}><Res s="nc.jpg" k={1.3} f="brightness(.18) blur(6px)" /><Toz n={24} seed={3} /></AbsoluteFill><Yaz a={W(5, 9, 2)} b={42.5} x={600} boy={330} renk={BUZ} alt="RONALDO">140</Yaz><Yaz a={W(5, 9, 7)} b={42.5} x={1330} boy={330} renk="#F29AB4" alt="MESSI">129</Yaz></Sahne>
  <Sahne a={42.6} b={46.15} gir={0.6}><Foto s="copa" a={42.6} b={46.15} p={[0.5, 0.26, 0.98]} q={[0.52, 0.25, 1.06]} f="brightness(.8)" /></Sahne>
  <Sahne a={46.15} b={52.3} cik={0.7}><Foto s="copa" a={46.15} b={52.3} p={[0.46, 0.21, 1.5]} q={[0.47, 0.2, 1.8]} f="brightness(.85)" /></Sahne>
  <Foto s="euro" a={52.3} b={56.45} p={[0.55, 0.31, 1.01]} q={[0.54, 0.28, 1.14]} d={0.05} />
  <Sahne a={56.45} b={62.4} cik={2.0}><AbsoluteFill style={{ background: "#010207" }}><Foto s="copa" a={56.45} b={62.4} p={[0.5, 0.42, 0.56]} q={[0.5, 0.42, 0.5]} tek f="brightness(.6)" vin={0.95} /></AbsoluteFill></Sahne></>);

const B6: React.FC = () => (<>
  <Sahne a={0} b={5.4} gir={0.6}><Klip s="p_e.mp4" bas={0} a={0} b={5.02} k={[1.12, 1.24]} org="62% 45%" /><Klip s="p_e.mp4" bas={4.9} a={5.02} b={5.4} k={[1.24, 1.24]} org="62% 45%" /><Bolum no="ALTI" ad="FORMA" /></Sahne>
  <Foto s="pamuk" a={5.4} b={W(6, 2, 3) - 0.05} p={[0.36, 0.2, 1.75]} q={[0.36, 0.2, 1.85]} />
  <Sahne a={W(6, 2, 3) - 0.05} b={W(6, 2, 4) - 0.05}><AbsoluteFill><Res s="pecete.jpg" k={1.1} org="53% 70%" f="saturate(.85) brightness(.85)" y={-40} /></AbsoluteFill></Sahne>
  <Klip s="p_g.mp4" bas={0} a={W(6, 2, 4) - 0.05} b={10.7} k={[1.05, 1.15]} org="58% 42%" />
  <Foto s="formag" a={10.7} b={14.35} p={[0.56, 0.5, 1.02]} q={[0.55, 0.4, 1.3]} d={0.03} />
  <Foto s="formag" a={14.35} b={16.75} p={[0.58, 0.23, 2.15]} q={[0.585, 0.22, 2.3]} />
  <Sahne a={16.75} b={20.4} cik={0.6}><Foto s="forma" a={16.75} b={20.4} p={[0.5, 0.42, 1.05]} q={[0.56, 0.46, 1.2]} d={0.04} /></Sahne>
  <Sahne a={20.4} b={25.9} cik={0.5}><Yari a={20.4} b={25.9} sol={<Foto s="ryuz" a={20.4} b={25.9} p={[0.29, 0.34, 1.12]} q={[0.29, 0.33, 1.2]} px={490} f="brightness(.75)" />} sag={<Foto s="forma" a={20.4} b={25.9} p={[0.62, 0.45, 0.95]} q={[0.62, 0.45, 1.02]} px={1440} f="brightness(.75)" />} /><AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 55%, rgba(2,4,9,.9) 84%)" }} /><Yaz a={21} b={25.8} x={430} y={800} boy={70} kalin={300}>23 NİSAN 2008</Yaz><Yaz a={21.8} b={25.8} x={1480} y={800} boy={70} kalin={300}>23 NİSAN 2017</Yaz></Sahne>
  <Sahne a={25.9} b={29.85} gir={0.2}><Foto s="rforma" a={25.9} b={29.85} p={[0.4, 0.4, 1.75]} q={[0.4, 0.37, 1.5]} e={E.sin} /><Kart a={26.0} b={28.6} ust="13 AĞUSTOS 2017" alt="NOU CAMP" y={735} /></Sahne>
  <Foto s="rforma" a={29.85} b={34.1} p={[0.6, 0.23, 1.22]} q={[0.5, 0.26, 0.96]} d={0.05} />
  <Sahne a={34.1} b={40.1} cik={1.6}><Yari a={34.1} b={40.1} sol={<Foto s="forma" a={34.1} b={40.1} p={[0.42, 0.42, 0.86]} q={[0.42, 0.42, 0.93]} px={430} />} sag={<Foto s="rforma" a={34.1} b={40.1} p={[0.52, 0.27, 0.66]} q={[0.52, 0.27, 0.72]} px={1430} />} /></Sahne></>);

const B7: React.FC = () => (<>
  <Sahne a={0} b={8.25} gir={0.6}><Vid s="t_rov1.mp4" a={0} b={8.25} k={[1, 1]} f="saturate(.75) contrast(1.12) brightness(.95)" /><Bolum no="YEDİ" ad="BOŞ KOLTUK" /><Kart a={1.7} b={6.5} ust="3 NİSAN 2018" alt="TORİNO" y={735} /></Sahne>
  <Vid s="t_rov2.mp4" a={8.25} b={13.1} k={[1, 1]} f="saturate(.8) contrast(1.12) brightness(1)" />
  <Vid s="t_rov3.mp4" a={13.1} b={15.4} k={[1, 1]} f="saturate(.8) contrast(1.1) brightness(.95)" />
  <Klip s="p_r.mp4" bas={0} a={15.4} b={21.35} k={[1.02, 1.1]} org="60% 50%" />
  <Sahne a={21.35} b={26.5} cik={0.6}><Foto s="juve" a={21.35} b={26.5} p={[0.42, 0.62, 1.35]} q={[0.42, 0.36, 1.12]} e={E.sin} f="brightness(.9)" /></Sahne>
  <Sahne a={26.5} b={32.8} gir={0.6} cik={0.7}><Eksik a={26.5} b={32.8} giden="r" ne={W(7, 6, 2)} /></Sahne>
  <Sahne a={32.8} b={37.95} gir={0.5}><Foto s="monaco2" a={32.8} b={37.95} p={[0.5, 0.33, 1.0]} q={[0.5, 0.28, 1.1]} /><Kart a={33.2} b={37.3} ust="AĞUSTOS 2019" alt="MONACO" y={735} /></Sahne>
  <Foto s="monaco" a={37.95} b={45.75} p={[0.5, 0.36, 1.45]} q={[0.42, 0.34, 1.16]} e={E.sin} />
  <Sahne a={45.75} b={50.3} cik={1.3}><Foto s="monaco" a={45.75} b={50.3} p={[0.22, 0.32, 1.75]} q={[0.35, 0.36, 1.12]} e={E.sin} /></Sahne></>);

const B8: React.FC = () => (<>
  <Sahne a={0} b={4.7} gir={0.8}><Vid s="y_pen2c.mp4" a={0} b={4.7} hiz={0.95} k={[1.5, 1.6]} org="50% 12%" f="saturate(.55) contrast(1.12) brightness(.62)" /><Bolum no="SEKİZ" ad="SON KARŞILAŞMA" /><Kart a={1.7} b={4.7} ust="8 ARALIK 2020" alt="NOU CAMP" y={735} /></Sahne>
  <Sahne a={4.7} b={7.5} cik={0.5}><NouCamp a={4.7} b={7.5} /></Sahne>
  <Sahne a={7.5} b={11.7} gir={0.5}><Klip s="p_t.mp4" bas={0.2} a={7.5} b={11.7} k={[1.05, 1.1]} org="35% 65%" /></Sahne>
  <Foto s="selam" a={11.7} b={16.3583} p={[0.5, 0.15, 1.9]} q={[0.5, 0.215, 1.35]} d={0.02} e={E.sin} />
  <Vid s="t_pen0.mp4" a={16.3583} b={20.4583} k={[1, 1.06]} />
  <Vid s="y_pen1w.mp4" a={20.4583} b={27.5583} bas={0} k={[1.25, 1.62]} org="49% 42%" />
  <Vid s="y_pen2a.mp4" a={27.5583} b={29.7083} k={[1.08, 1.14]} /><Vid s="y_pen2d.mp4" a={29.7083} b={31.9083} k={[1.05, 1.1]} />
  <Foto s="ryuz" a={31.9083} b={35.0583} p={[0.3, 0.35, 1.2]} q={[0.3, 0.33, 1.36]} />
  <Vid s="k_pen2.mp4" a={37.1583} b={38.7083} bas={7.4} k={[1.2, 1.32]} org="50% 60%" /><Vid s="y_pen2b.mp4" a={35.0583} b={37.1583} k={[1.12, 1.24]} org="50% 45%" />
  <Sahne a={38.7083} b={43.7583} cik={1.2}><Foto s="selam" a={38.7083} b={43.7583} p={[0.52, 0.18, 1.7]} q={[0.5, 0.265, 1.06]} d={0.05} e={E.sin} /></Sahne>
  <Sahne a={43.7583} b={49.1583} gir={0.7}><Foto s="veda" a={43.7583} b={49.1583} p={[0.52, 0.5, 1.03]} q={[0.52, 0.44, 1.46]} /></Sahne>
  <Sahne a={49.1583} b={54.6583} cik={1.5}><Yari a={49.1583} b={54.6583} sol={<Foto s="juve" a={49.1583} b={54.6583} p={[0.42, 0.33, 1.15]} q={[0.42, 0.32, 1.25]} px={490} f="brightness(.8)" />} sag={<Foto s="veda" a={49.1583} b={54.6583} p={[0.52, 0.42, 1.1]} q={[0.52, 0.41, 1.2]} px={1430} f="brightness(.85)" />} /></Sahne></>);

const B9: React.FC = () => (<>
  <Sahne a={0} b={6.0} gir={1.2}><Foto s="m26c" a={0} b={6.0} p={[0.47, 0.72, 1.7]} q={[0.47, 0.55, 1.45]} f="brightness(.75)" vin={0.95} /><Bolum no="DOKUZ" ad="AYNI DUVAR" /></Sahne>
  <Sahne a={6.0} b={13.9} cik={0.8}><Foto s="rtunel" a={6.0} b={13.9} p={[0.55, 0.48, 1.03]} q={[0.54, 0.36, 1.5]} d={0.04} /><Kart a={6.2} b={9.6} ust="KATAR 2022" alt="ÇEYREK FİNAL" y={735} /></Sahne>
  <Foto s="mkupa2" a={13.9} b={16.5} p={[0.5, 0.335, 1.01]} q={[0.5, 0.325, 1.12]} d={0.04} />
  <Sahne a={16.5} b={22.9} cik={3.2}><Foto s="mkupa" a={16.5} b={22.9} p={[0.42, 0.38, 1.24]} q={[0.48, 0.44, 1.03]} d={0.05} e={E.sin} /></Sahne>
  <Sahne a={22.9} b={26.8} gir={0.4}><Vid s="y_r30b2.mp4" a={22.9} b={26.8} bas={0} k={[1.01, 1.05]} org="50% 10%" /><Yaz a={W(9, 5, 8)} b={26.95} x={1560} y={760} boy={170}>41</Yaz></Sahne>
  <Sahne a={26.8} b={29.1}><Foto s="m26d" a={26.8} b={29.1} p={[0.44, 0.32, 1.12]} q={[0.44, 0.31, 1.2]} /><Yaz a={W(9, 5, 12)} b={29.1} x={1560} y={760} boy={170}>39</Yaz></Sahne>
  <Sahne a={29.1} b={34.5}><Vid s="y_r30c.mp4" a={29.1} b={34.5} bas={0} k={[1.03, 1.1]} /><Kart a={29.4} b={32.4} ust="SON 16" alt="PORTEKİZ 0 – 1 İSPANYA" y={735} x={900} /></Sahne>
  <Sahne a={34.5} b={39.2} cik={0.9}><Vid s="y_r30a.mp4" a={34.5} b={39.2} bas={0} k={[1.08, 1.26]} org="62% 35%" /></Sahne>
  <Sahne a={39.2} b={45.4} gir={0.5}><Foto s="m26e" a={39.2} b={45.4} p={[0.5, 0.42, 1.03]} q={[0.57, 0.22, 1.5]} d={0.03} /><Kart a={39.5} b={43.4} ust="FİNAL" alt="ARJANTİN 0 – 1 İSPANYA" y={735} /></Sahne>
  <Foto s="dk14" a={45.4} b={49.25} p={[0.55, 0.45, 1.5]} q={[0.53, 0.43, 1.85]} d={0.02} f="saturate(.45) brightness(.9)" />
  <Foto s="m26b" a={49.25} b={53.15} p={[0.46, 0.335, 1.01]} q={[0.62, 0.29, 1.3]} d={0.05} />
  <Sahne a={53.15} b={58.4} cik={0.7}><Foto s="m26c" a={53.15} b={58.4} p={[0.47, 0.3, 1.0]} q={[0.47, 0.52, 1.2]} d={0.04} e={E.sin} /></Sahne>
  <Foto s="ryuz" a={58.4} b={W(9, 12, 4) - 0.05} p={[0.3, 0.34, 1.35]} q={[0.3, 0.33, 1.45]} /><Foto s="pec" a={W(9, 12, 4) - 0.05} b={W(9, 12, 9) - 0.05} p={[0.49, 0.45, 1.5]} q={[0.49, 0.45, 1.65]} d={0} /><Foto s="mucadele" a={W(9, 12, 9) - 0.05} b={65.85} p={[0.45, 0.3, 1.0]} q={[0.47, 0.29, 1.12]} />
  <Sahne a={65.85} b={70.3} cik={2.2}><Vid s="s5.mp4" a={65.85} b={70.3} bas={1} k={[1.12, 1.2]} org="55% 40%" f="contrast(1.25) brightness(.55)" /></Sahne></>);

const B10: React.FC = () => (<>
  <Sahne a={0} b={4.3} gir={0.9} cik={0.4}><Foto s="toren" a={0} b={4.3} p={[0.55, 0.33, 1.2]} q={[0.56, 0.31, 1.34]} f="brightness(.75)" /><Bolum no="ON" ad="SON SÖZ" /></Sahne>
  <Sahne a={4.3} b={8.9} cik={0.3}><AbsoluteFill style={{ background: "#020308" }}><AbsoluteFill style={{ background: "radial-gradient(ellipse 60% 50% at 50% 48%, rgba(60,90,150,.28), transparent 75%)" }} /><Isik n={36} a={4.5} sure={1.6} kol={12} ara={108} boy={34} y={450} renk={(i) => (i < 16 ? "#F0759A" : i < 27 ? "#7CC4FF" : "#8B93A3")} /></AbsoluteFill><Yaz a={W(10, 2, 3)} b={8.9} x={620} y={770} boy={120} renk="#F29AB4" alt="MESSI">16</Yaz><Yaz a={W(10, 2, 7)} b={8.9} x={1000} y={770} boy={120} renk={BUZ} alt="RONALDO">11</Yaz><Yaz a={W(10, 2, 7) + 0.5} b={8.9} x={1370} y={770} boy={120} renk="#AEB6C4" alt="BERABERE">9</Yaz></Sahne>
  <Sahne a={8.9} b={W(10, 3, 4) - 0.05}><Foto s="mbd" a={8.9} b={W(10, 3, 4) - 0.05} p={[0.5, 0.4, 0.8]} q={[0.5, 0.36, 0.87]} px={1250} /><Yaz a={9.1} b={W(10, 3, 4)} x={480} boy={180}>8 – 5</Yaz></Sahne>
  <Sahne a={W(10, 3, 4) - 0.05} b={W(10, 3, 7) - 0.05}><Foto s="rucl" a={W(10, 3, 4) - 0.05} b={W(10, 3, 7) - 0.05} p={[0.45, 0.34, 0.9]} q={[0.45, 0.32, 0.97]} px={660} /><Yaz a={W(10, 3, 4)} b={W(10, 3, 7)} x={1610} boy={180}>5 – 4</Yaz></Sahne>
  <Sahne a={W(10, 3, 7) - 0.05} b={14.85}><Foto s="mkupa" a={W(10, 3, 7) - 0.05} b={14.85} p={[0.43, 0.4, 1.05]} q={[0.44, 0.38, 1.13]} /></Sahne>
  <Sahne a={14.85} b={18.7} cik={0.6}><Yari a={14.85} b={18.7} sol={<Foto s="rbd" a={14.85} b={18.7} p={[0.5, 0.3, 0.62]} q={[0.5, 0.29, 0.67]} px={490} />} sag={<Foto s="mbd" a={14.85} b={18.7} p={[0.5, 0.36, 0.62]} q={[0.5, 0.35, 0.67]} px={1430} />} /></Sahne>
  <Sahne a={18.7} b={28.2} gir={0.7} cik={0.7}><Klip s="p_n.mp4" bas={0} a={18.7} b={28.2} k={[1, 1.16]} org="48% 36%" /></Sahne>
  <Sahne a={28.2} b={33.0} gir={0.5} cik={0.4}><Eksik a={28.2} b={33.0} giden="r" ne={28.6} /></Sahne>
  <Sahne a={33.0} b={37.7} gir={0.5} cik={0.8}><Eksik a={33.0} b={37.7} giden="m" ne={33.4} /></Sahne>
  <Sahne a={37.7} b={45.5} gir={0.8} cik={1.4}><Klip s="p_m.mp4" bas={0} a={37.7} b={45.5} k={[1, 1.12]} org="50% 55%" /></Sahne>
  <Sahne a={45.5} b={50.9} cik={1.2}><AbsoluteFill style={{ background: "#000" }}><AbsoluteFill style={{ background: "radial-gradient(ellipse 50% 42% at 50% 50%, rgba(70,115,180,.32), transparent 75%)" }} /><Sis bas={45.6} o={0.3} k={1.5} y={140} /><Toz n={26} seed={77} /></AbsoluteFill><Yaz a={46.0} b={50.9} y={520} boy={128} kalin={300} harf={18}>SENCE KİM KAZANDI?</Yaz><Yaz a={47.6} b={50.9} y={680} boy={36} kalin={300} harf={14} renk={ALTIN}>23 NİSAN  ·  FAN SPOR</Yaz></Sahne></>);

const HEPSI = [B1, B2, B3, B4, B5, B6, B7, B8, B9, B10];
const Kabuk: React.FC<{ no: number }> = ({ no }) => { const f = useCurrentFrame(), C = HEPSI[no - 1];
  return (<AbsoluteFill style={{ background: "#000", overflow: "hidden" }}><C />
    <div style={{ position: "absolute", inset: -512, backgroundImage: `url(${D("gren.png")})`, backgroundPosition: `${Math.floor(rnd(f) * 512)}px ${Math.floor(rnd(f + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.16 }} />
    <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: BANT, background: "#000" }} /><div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: BANT, background: "#000" }} /></AbsoluteFill>); };
export const FilmCompositions = () => <>{HEPSI.map((_, i) => <Composition key={i} id={`Film${i + 1}`} component={Kabuk} durationInFrames={Math.round(ZZ[i + 1].sure * FPS)} fps={FPS} width={1920} height={1080} defaultProps={{ no: i + 1 }} />)}</>;
void BORDO; void Flas;
