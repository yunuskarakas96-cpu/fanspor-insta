// 4:15 - 6:25: Rakamlar (27.32), Cevap (62.4), Forma (40.1). Yapay görüntü yok; rakamlar küçük, sayaç/grafik yok.
import React from "react";
import { AbsoluteFill, Composition, useCurrentFrame } from "remotion";
import { D, E, FPS, Foto, Goster, N3, ip, rnd, useT } from "./Duello";
import { Bolum, Kart, Vid, W, Yari, Yaz } from "./Film";
import { AT, Kam, Yer } from "./Ilk2";
import { GV } from "./Ilk";
const BANT = 138, Isikli = "brightness(1.12) contrast(1.04) saturate(1.05)", HAR = "brightness(.9) contrast(1.12) saturate(.85)";
const Yil: React.FC<{ a: number; b: number; children: React.ReactNode }> = ({ a, b, children }) => { const t = useT(); return t < a || t >= b ? null : <div style={{ position: "absolute", right: 150, bottom: 175, fontFamily: "OswaldV", fontWeight: 300, fontSize: 84, letterSpacing: 10, color: "white", textShadow: "0 0 30px #000, 0 0 12px #000" }}>{children}</div>; };
/* on yılın sahipleri: gerçek fotoğraflar, müziğin ritminde sert kesme */
const YILLAR: [number, string, N3, number?][] = [[2008, "kupa08", [0.36, 0.36, 1.5]], [2009, "krampon", [0.47, 0.2, 1.35]], [2010, "sirt", [0.225, 0.268, 1.9], 800], [2011, "VID", [0, 0, 0]], [2012, "m91", [0.55, 0.13, 1.7]], [2013, "rbd", [0.4, 0.62, 1.6]], [2014, "rbd", [0.5, 0.2, 1.7]], [2015, "boat2", [0.78, 0.25, 1.7]], [2016, "euro", [0.6, 0.27, 1.25]], [2017, "rforma", [0.4, 0.37, 1.55]]];
const Rakamlar: React.FC = () => { const A = 13.1, S = 0.417; return (<>
  <Goster a={0} b={4.75} gir={0.6}><Foto s="m91" a={0} b={4.75} p={[0.13, 0.56, 2.1]} q={[0.24, 0.5, 1.75]} f={Isikli} vin={0.55} /><Bolum no="DÖRT" ad="RAKAMLAR" /></Goster>
  <Goster a={4.75} b={9.6}><Foto s="m91" a={4.75} b={9.6} p={[0.43, 0.2, 1.5]} q={[0.45, 0.28, 1.02]} d={0.05} e={E.sin} f={Isikli} vin={0.4} /><Kart a={4.95} b={9.4} ust="2012" alt="LIONEL MESSI" y={735} /></Goster>
  <Goster a={9.6} b={13.1} cik={0.25}><Foto s="m91" a={9.6} b={13.1} p={[0.55, 0.13, 2.15]} q={[0.55, 0.12, 2.4]} px={1240} f={Isikli} vin={0.55} /><Yaz a={W(4, 3, 0) - 0.05} b={13.1} x={470} y={540} boy={200}>91</Yaz></Goster>
  {YILLAR.map(([y, s, p, px], i) => { const a = A + i * S, b = i === 9 ? W(4, 4, 10) - 0.05 : A + (i + 1) * S; return <React.Fragment key={y}>{s === "VID" ? <Vid s="y_hug.mp4" a={a} b={b} bas={1.4} k={[1.05, 1.08]} f="saturate(.95) contrast(1.08) brightness(1.08)" /> : <Foto s={s} a={a} b={b} p={p} q={[p[0], p[1] - 0.004, p[2] * 1.05]} px={px} f={Isikli} vin={0.45} />}<Yil a={a} b={b}>{y}</Yil></React.Fragment>; })}
  <Foto s="rbd" a={W(4, 4, 10) - 0.05} b={W(4, 4, 12) - 0.05} p={[0.5, 0.25, 1.25]} q={[0.5, 0.245, 1.32]} f={Isikli} vin={0.4} /><Foto s="mbd" a={W(4, 4, 12) - 0.05} b={19.6} p={[0.53, 0.2, 1.8]} q={[0.53, 0.198, 1.92]} f={Isikli} vin={0.4} />
  <Vid s="g6_kroos.mp4" a={19.6} b={20.75} k={[1, 1.02]} f={GV} /><Vid s="g6_iniesta.mp4" a={20.75} b={21.75} k={[1, 1.02]} f={GV} /><Foto s="rucl" a={21.75} b={22.6} p={[0.88, 0.67, 1.75]} q={[0.88, 0.67, 1.82]} f={Isikli} vin={0.4} />
  <Goster a={22.6} b={27.32} cik={1.0}><Foto s="monaco" a={22.6} b={27.32} p={[0.6, 0.36, 1.15]} q={[0.82, 0.33, 1.95]} e={E.sin} f={Isikli} vin={0.45} /></Goster></>); };
const RIO = AT(-43.2, -22.9);
const Cevap: React.FC = () => (<>
  <Goster a={0} b={3.35} gir={0.8}><Kam a={0} b={3.35} w={3081} h={3468} s={["h_atl.jpg"]} p={[0.42, 0.68, 1.05]} q={[RIO[0] / 3081, RIO[1] / 3468, 2.0]} e={E.io} f={HAR}>{(m) => <Yer n={RIO} m={m} a={1.5} ad="RIO DE JANEIRO" boy={36} />}</Kam><Bolum no="BEŞ" ad="CEVAP" /></Goster>
  <Goster a={3.35} b={6.8}><Foto s="dk14" a={3.35} b={6.8} p={[0.5, 0.5, 1.03]} q={[0.5, 0.45, 1.3]} d={0.02} f={Isikli} vin={0.4} /><Kart a={3.55} b={6.6} ust="13 TEMMUZ 2014" alt="DÜNYA KUPASI FİNALİ  ·  MARACANÃ" y={735} /></Goster>
  <Foto s="dk14" a={6.8} b={11.6} p={[0.5, 0.42, 1.95]} q={[0.53, 0.43, 2.45]} d={0.02} f={Isikli} vin={0.5} />
  <Goster a={11.6} b={14.6} cik={0.9}><Foto s="dk14" a={11.6} b={14.6} p={[0.59, 0.47, 3.1]} q={[0.59, 0.46, 3.45]} d={0} f={Isikli} vin={0.6} /></Goster>
  <Goster a={14.6} b={19.4} gir={0.3}><Foto s="boat1" a={14.6} b={19.4} p={[0.42, 0.3, 1.03]} q={[0.52, 0.33, 1.22]} d={0.05} f={Isikli} vin={0.4} /><Kart a={14.8} b={19.1} ust="6 MAYIS 2015" alt="ŞAMPİYONLAR LİGİ YARI FİNALİ  ·  NOU CAMP" y={735} /></Goster>
  <Foto s="boat2" a={19.4} b={24.2} p={[0.17, 0.46, 1.75]} q={[0.55, 0.36, 1.1]} d={0.03} e={E.io} f={Isikli} vin={0.4} />
  <Foto s="boat2" a={24.2} b={27.7} p={[0.76, 0.25, 1.6]} q={[0.77, 0.23, 1.85]} f={Isikli} vin={0.4} />
  <Foto s="rucl" a={27.7} b={W(5, 8, 0) - 0.05} p={[0.5, 0.52, 1.02]} q={[0.52, 0.38, 1.12]} e={E.sin} f={Isikli} vin={0.4} />
  <Foto s="rucl" a={W(5, 8, 0) - 0.05} b={W(5, 8, 1) - 0.05} p={[0.62, 0.36, 1.7]} q={[0.62, 0.355, 1.8]} f={Isikli} vin={0.4} /><Yil a={W(5, 8, 0) - 0.05} b={W(5, 8, 1) - 0.05}>2016</Yil>
  <Foto s="rucl" a={W(5, 8, 1) - 0.05} b={W(5, 8, 2) - 0.05} p={[0.27, 0.28, 1.6]} q={[0.27, 0.275, 1.7]} f={Isikli} vin={0.4} /><Yil a={W(5, 8, 1) - 0.05} b={W(5, 8, 2) - 0.05}>2017</Yil>
  <Foto s="rucl" a={W(5, 8, 2) - 0.05} b={37} p={[0.48, 0.34, 1.25]} q={[0.48, 0.36, 1.02]} e={E.sin} f={Isikli} vin={0.4} /><Yil a={W(5, 8, 2) - 0.05} b={W(5, 8, 3) - 0.05}>2018</Yil>
  <Goster a={37} b={42.6} cik={0.5}><Yari a={37} b={42.6} ac={0.6} sol={<Foto s="rucl" a={37} b={42.6} p={[0.66, 0.37, 0.9]} q={[0.66, 0.365, 0.98]} px={490} f="brightness(.95)" vin={0.4} />} sag={<Foto s="krampon" a={37} b={42.6} p={[0.47, 0.22, 0.9]} q={[0.47, 0.215, 0.98]} px={1440} f="brightness(.95)" vin={0.4} />} /><AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 52%, rgba(2,4,9,.88) 84%)" }} /><Yaz a={W(5, 9, 2)} b={42.5} x={470} y={790} boy={130} kalin={300} harf={6}>140</Yaz><Yaz a={W(5, 9, 7)} b={42.5} x={1440} y={790} boy={130} kalin={300} harf={6}>129</Yaz></Goster>
  <Goster a={42.6} b={46.15} gir={0.4}><Foto s="copa" a={42.6} b={46.15} p={[0.5, 0.3, 1.02]} q={[0.52, 0.27, 1.12]} f={Isikli} vin={0.45} /></Goster>
  <Goster a={46.15} b={52.3} cik={0.5}><Foto s="copa" a={46.15} b={52.3} p={[0.46, 0.22, 1.5]} q={[0.47, 0.205, 1.85]} f={Isikli} vin={0.5} /></Goster>
  <Foto s="euro" a={52.3} b={56.45} p={[0.55, 0.32, 1.02]} q={[0.6, 0.27, 1.3]} d={0.05} f={Isikli} vin={0.4} />
  <Goster a={56.45} b={62.4} cik={2.0}><Foto s="copa" a={56.45} b={62.4} p={[0.46, 0.21, 1.6]} q={[0.5, 0.4, 1.02]} d={0.02} e={E.sin} f="brightness(1.02) saturate(.8)" vin={0.55} /></Goster></>);
const Sars: React.FC<{ t0: number; children: React.ReactNode }> = ({ t0, children }) => { const v = useT() - t0, e = v < 0 || v > 1.2 ? 0 : Math.exp(-v * 7); return <AbsoluteFill style={{ transform: `translate(${e * 80 * Math.sin(v * 75)}px,${e * 40 * Math.cos(v * 61)}px) scale(${1 + e * 0.12})`, filter: `blur(${e * 12}px) brightness(${1 + e * 1.4})` }}>{children}</AbsoluteFill>; };
const Forma6: React.FC = () => { const d = W(6, 2, 2) - 0.03, p = W(6, 2, 3) - 0.05, s = W(6, 2, 4) - 0.05; return (<>
  <Goster a={0} b={5.45} gir={0.6}><Vid s="g6_giris.mp4" a={0} b={5.45} k={[1, 1.02]} f={GV} /><Bolum no="ALTI" ad="FORMA" /><Kart a={W(6, 1, 4) - 0.1} b={5.4} ust="23 NİSAN 2017" alt="BERNABÉU" y={735} /></Goster>
  <Sars t0={d}><Foto s="pamuk" a={5.45} b={d} p={[0.36, 0.148, 2.3]} q={[0.36, 0.15, 2.5]} f="brightness(1)" vin={0.7} /><Foto s="pamuk" a={d} b={p} p={[0.36, 0.17, 2.6]} q={[0.36, 0.17, 2.5]} f={Isikli} vin={0.6} /></Sars>
  <Foto s="pamuk" a={p} b={s} p={[0.37, 0.215, 1.7]} q={[0.37, 0.215, 1.55]} f={Isikli} vin={0.5} />
  <Vid s="g6_sut.mp4" a={s} b={11.1} k={[1, 1]} f={GV} /><Vid s="g6_sevinc.mp4" a={11.1} b={14.3} k={[1, 1.03]} f={GV} />
  <Vid s="g6_tek.mp4" a={14.3} b={16.75} k={[1, 1]} f="contrast(1.04) brightness(1.02) saturate(.85)" />
  <Foto s="forma" a={16.75} b={20.4} p={[0.6, 0.47, 1.3]} q={[0.52, 0.45, 1.06]} d={0.035} f={Isikli} vin={0.4} />
  <Goster a={20.4} b={25.9} cik={0.4}><Yari a={20.4} b={25.9} sol={<Vid s="pn_yari.mp4" a={20.4} b={25.9} k={[1, 1.03]} f="contrast(1.05) brightness(1.05)" />} sag={<Foto s="forma" a={20.4} b={25.9} p={[0.62, 0.45, 1.0]} q={[0.62, 0.45, 1.08]} px={1440} f={Isikli} vin={0.35} />} /><AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 58%, rgba(2,4,9,.85) 86%)" }} /><Yaz a={21} b={25.8} x={430} y={815} boy={58} kalin={300} harf={8}>23 NİSAN 2008</Yaz><Yaz a={21.8} b={25.8} x={1480} y={815} boy={58} kalin={300} harf={8}>23 NİSAN 2017</Yaz></Goster>
  <Goster a={25.9} b={29.85} gir={0.2}><Foto s="rforma" a={25.9} b={29.85} p={[0.4, 0.4, 1.75]} q={[0.4, 0.37, 1.5]} e={E.sin} f={Isikli} vin={0.45} /><Kart a={26.0} b={29.6} ust="13 AĞUSTOS 2017" alt="NOU CAMP" y={735} /></Goster>
  <Foto s="rforma" a={29.85} b={34.1} p={[0.6, 0.18, 1.12]} q={[0.5, 0.31, 1.02]} d={0.03} e={E.sin} f={Isikli} vin={0.4} />
  <Goster a={34.1} b={40.1} cik={1.4}><Yari a={34.1} b={40.1} ac={0.7} sol={<Foto s="forma" a={34.1} b={40.1} p={[0.42, 0.42, 0.88]} q={[0.42, 0.42, 0.96]} px={430} f={Isikli} vin={0.35} />} sag={<Foto s="rforma" a={34.1} b={40.1} p={[0.52, 0.27, 0.68]} q={[0.52, 0.27, 0.75]} px={1430} f={Isikli} vin={0.35} />} /></Goster></>); };
const B = [Rakamlar, Cevap, Forma6], SU = [27.32, 62.4, 40.1];
const Kabuk: React.FC<{ no: number }> = ({ no }) => { const f = useCurrentFrame(), C = B[no]; return (<AbsoluteFill style={{ background: "#000", overflow: "hidden" }}><C />
  <div style={{ position: "absolute", inset: -512, backgroundImage: `url(${D("gren.png")})`, backgroundPosition: `${Math.floor(rnd(f) * 512)}px ${Math.floor(rnd(f + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.1 }} />
  <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: BANT, background: "#000" }} /><div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: BANT, background: "#000" }} /></AbsoluteFill>); };
void ip;
export const Ilk5Compositions = () => <>{B.map((_, i) => <Composition key={i} id={`Ilk${5 + i}`} component={Kabuk} durationInFrames={Math.round(SU[i] * FPS)} fps={FPS} width={1920} height={1080} defaultProps={{ no: i }} />)}</>;
