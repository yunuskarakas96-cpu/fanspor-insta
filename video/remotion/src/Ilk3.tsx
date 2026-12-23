// 3. ve 4. dakika: Roma (45.5 sn) ve El Clásico (61.7 sn). Yapay görüntü yok.
import React from "react";
import { AbsoluteFill, Composition, Img, useCurrentFrame } from "remotion";
import { D, E, FPS, Foto, Goster, Kat, ip, rnd, useT } from "./Duello";
import { Bolum, Kart, Vid, W, Yari, Yaz } from "./Film";
import { Nou } from "./Ilk";
import { IB, Kam, Yer } from "./Ilk2";
const BANT = 138, Isikli = "brightness(1.12) contrast(1.04) saturate(1.05)", V = "saturate(.95) contrast(1.08) brightness(1.08)", HAR = "brightness(.9) contrast(1.12) saturate(.85)";
const CL = "contrast(1.04) brightness(1.32)";
const RO = (lon: number, lat: number): [number, number] => [((lon - 2) / 24) * RW, ((49 - lat) / 15) * 2550], RW = 3058;
const Karsi: React.FC<{ a: number; b: number }> = ({ a, b }) => { const t = useT(); if (t < a || t >= b) return null; const u = t - a;
  return <><Yari a={a} b={b} ac={0.6} sol={<Foto s="kupa08" a={a} b={b} p={[0.33, 0.34, 1.25]} q={[0.33, 0.33, 1.36]} px={490} f={Isikli} vin={0.35} />} sag={<AbsoluteFill style={{ background: "#05080f" }}><Img src={D("f03.jpg")} style={{ position: "absolute", width: 2000, left: 300, top: -60, filter: "blur(12px) brightness(1.3)" }} /><Kat s="m08" ax={1130} ay={210} x={1440 - u * 5} y={430} k={1.12 + u * 0.018} f="brightness(1.12)" /></AbsoluteFill>} /></>; };
const Roma: React.FC = () => (<>
  <Goster a={0} b={6.6} gir={0.8}><Foto s="kupa08" a={0} b={6.6} p={[0.36, 0.36, 1.5]} q={[0.46, 0.44, 1.08]} f={Isikli} vin={0.45} /><Bolum no="İKİ" ad="ROMA" /></Goster>
  <Goster a={6.6} b={11.1} cik={0.4}><Foto s="kupa08" a={6.6} b={11.1} p={[0.7, 0.42, 1.45]} q={[0.66, 0.36, 1.72]} f={Isikli} vin={0.45} /></Goster>
  <Goster a={11.1} b={15.45} gir={0.4}><Kam a={11.1} b={15.45} w={RW} h={2550} s={["h_roma.jpg"]} p={[0.42, 0.48, 1.05]} q={[RO(12.5, 41.9)[0] / RW, RO(12.5, 41.9)[1] / 2550, 2.2]} e={E.io} f={HAR}>{(m) => <Yer n={RO(12.5, 41.9)} m={m} a={W(2, 3, 6) - 0.1} ad="ROMA" />}</Kam><Kart a={11.7} b={15.3} ust="27 MAYIS 2009" alt="ŞAMPİYONLAR LİGİ FİNALİ" y={735} /></Goster>
  <Karsi a={15.45} b={18.5} />
  <Foto s="kafa" a={18.5} b={22.05} p={[0.43, 0.17, 2.0]} q={[0.3, 0.22, 1.85]} d={0.02} e={E.sin} f={Isikli} vin={0.5} />
  <Foto s="kafa" a={22.05} b={26.95} p={[0.2, 0.3, 2.0]} q={[0.17, 0.32, 2.5]} px={760} d={0.03} f={Isikli} vin={0.5} />
  <Foto s="kafa" a={26.95} b={29.9} p={[0.45, 0.38, 1.3]} q={[0.5, 0.42, 1.03]} d={0.03} e={E.out} f={Isikli} vin={0.4} />
  <Goster a={29.9} b={33.3}><Foto s="krampon" a={29.9} b={33.3} p={[0.45, 0.3, 0.84]} q={[0.45, 0.29, 0.9]} px={1300} f={Isikli} vin={0.5} /><Yaz a={30.1} b={33.3} x={560} y={520} boy={200}>2 – 0</Yaz></Goster>
  <Goster a={33.3} b={38} cik={0.5}><Foto s="krampon" a={33.3} b={38} p={[0.47, 0.2, 1.5]} q={[0.47, 0.175, 1.82]} f={Isikli} vin={0.45} /></Goster>
  <Foto s="tanitim" a={38} b={41.55} p={[0.43, 0.25, 1.75]} q={[0.44, 0.4, 1.06]} d={0.04} e={E.sin} f={Isikli} vin={0.4} />
  <Goster a={41.55} b={45.5} cik={1.0}><Kam a={41.55} b={45.5} w={3322} h={2600} s={["h_iber.jpg"]} p={[0.62, 0.34, 1.7]} q={[0.7, 0.31, 2.2]} f={HAR}>{(m) => <><Yer n={IB(-3.7, 40.42)} m={m} a={41.85} ad="MADRİD" yon={-1} /><Yer n={IB(2.17, 41.39)} m={m} a={42.6} ad="BARCELONA" /></>}</Kam></Goster></>);
const Clasico: React.FC = () => (<>
  <Goster a={0} b={3.6} gir={0.7}><Foto s="sirt" a={0} b={3.6} p={[0.225, 0.268, 1.9]} q={[0.225, 0.262, 2.15]} px={800} f={Isikli} vin={0.5} /><Bolum no="ÜÇ" ad="EL CLÁSICO" /></Goster>
  <Foto s="sirt" a={3.6} b={7.2} p={[0.786, 0.243, 1.9]} q={[0.786, 0.237, 2.15]} px={1120} f={Isikli} vin={0.5} />
  <Goster a={7.2} b={12.7}><Foto s="sirt" a={7.2} b={12.7} p={[0.45, 0.22, 1.02]} q={[0.45, 0.26, 1.12]} f="brightness(.9)" vin={0.5} /><Kart a={7.4} b={9.3} ust="29 KASIM 2010" alt="NOU CAMP" y={735} /><Yaz a={W(3, 2, 3)} b={12.7} y={540} boy={210}>5 – 0</Yaz></Goster>
  <Vid s="y_kafa0.mp4" a={12.7} b={15.85} k={[1.08, 1.16]} f={V} />
  <Goster a={15.85} b={19.3}><Vid s="y_kafa2.mp4" a={15.85} b={19.3} k={[1.1, 1.22]} f={V} /><Kart a={16} b={19.2} ust="20 NİSAN 2011" alt="KRAL KUPASI FİNALİ  ·  UZATMALAR" y={735} /></Goster>
  <Vid s="y_kafa1.mp4" a={19.3} b={23.05} k={[1.25, 1.5]} org="55% 45%" f={V} />
  <Vid s="y_sevk.mp4" a={23.05} b={26.2} k={[1.02, 1.08]} org="50% 5%" dy={122} f={V} />
  <Goster a={26.2} b={36}><Vid s="y_solo.mp4" a={26.2} b={30.35} k={[1.04, 1.12]} f={V} /><Vid s="k_solo.mp4" a={30.35} b={36} bas={2} k={[1.12, 1.34]} org="60% 45%" f={V} /><Kart a={26.4} b={30.2} ust="27 NİSAN 2011" alt="ŞAMPİYONLAR LİGİ YARI FİNALİ  ·  BERNABÉU" y={735} /></Goster>
  <Goster a={36} b={39.2} cik={0.5}><Vid s="y_hug.mp4" a={36} b={39.2} k={[1.05, 1.14]} f={V} /></Goster>
  <Goster a={39.2} b={41.3} gir={0.3}><Nou a={39.2} b={41.3} k={[0.8, 0.92]} p={[0.5, 0.5]} q={[0.46, 0.52]} flas={20} /><Kart a={39.35} b={41.3} ust="21 NİSAN 2012" alt="NOU CAMP" y={735} /></Goster>
  <Vid s="cl_gol.mp4" a={41.3} b={46.75} k={[1, 1]} f={CL} /><Vid s="cl_kos.mp4" a={46.75} b={49.0417} k={[1, 1]} f={CL} /><Vid s="cl_calma.mp4" a={49.0417} b={56.8917} k={[1, 1]} f={CL} />
  <Vid s="k_kafa.mp4" a={56.8917} b={W(3, 12, 2) - 0.05} bas={4.4} k={[1.2, 1.3]} f={V} /><Vid s="k_solo.mp4" a={W(3, 12, 2) - 0.05} b={W(3, 12, 4) - 0.05} bas={23.05} k={[1.02, 1.06]} org="50% 40%" dy={28} f={V} /><Vid s="k_kafa.mp4" a={W(3, 12, 4) - 0.05} b={W(3, 12, 6) - 0.05} bas={6.8} k={[1.02, 1.08]} org="50% 5%" dy={122} f={V} /><Vid s="k_solo.mp4" a={W(3, 12, 6) - 0.05} b={62.0917} bas={24.0} k={[1.02, 1.08]} f={V} />
  <Goster a={62.0917} b={69.4917} cik={1.3}><Foto s="tunel" a={62.0917} b={69.4917} p={[0.5, 0.565, 1.35]} q={[0.5, 0.505, 1.03]} d={0.05} e={E.sin} f={Isikli} vin={0.45} /></Goster></>);
const Kabuk: React.FC<{ no: number }> = ({ no }) => { const f = useCurrentFrame(); return (<AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>{no === 3 ? <Roma /> : <Clasico />}
  <div style={{ position: "absolute", inset: -512, backgroundImage: `url(${D("gren.png")})`, backgroundPosition: `${Math.floor(rnd(f) * 512)}px ${Math.floor(rnd(f + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.1 }} />
  <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: BANT, background: "#000" }} /><div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: BANT, background: "#000" }} /></AbsoluteFill>); };
void ip;
export const Ilk3Compositions = () => <><Composition id="Ilk3" component={Kabuk} durationInFrames={Math.round(45.5 * FPS)} fps={FPS} width={1920} height={1080} defaultProps={{ no: 3 }} /><Composition id="Ilk4" component={Kabuk} durationInFrames={Math.round((61.72 + 187 / 24) * FPS)} fps={FPS} width={1920} height={1080} defaultProps={{ no: 4 }} /></>;
