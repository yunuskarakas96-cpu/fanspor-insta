// 6:24 - son: Boş koltuk (50.26), Son karşılaşma (54.698), Aynı duvar (70.3), Son söz (50.86). Yapay görüntü yok.
import React from "react";
import { AbsoluteFill, Composition, useCurrentFrame } from "remotion";
import { D, E, FPS, Foto, Goster, ip, rnd, useT } from "./Duello";
import { Bolum, Kart, Vid, W, Yari, Yaz } from "./Film";
import { Nou } from "./Ilk";
import { IB, Kam } from "./Ilk2";
const BANT = 138, Isikli = "brightness(1.12) contrast(1.04) saturate(1.05)", V = "saturate(.95) contrast(1.06) brightness(1.1)", TOR = "saturate(.95) contrast(1.06) brightness(1.18)", PEN = "contrast(1.05) brightness(1.12)", HAR = "brightness(.9) contrast(1.12) saturate(.85)";
const K = 6.958333;
const BosKoltuk: React.FC = () => (<>
  <Goster a={0} b={8.25} gir={0.6}><Vid s="t_rov1.mp4" a={0} b={8.25} k={[1, 1]} f={TOR} /><Bolum no="YEDİ" ad="BOŞ KOLTUK" /><Kart a={1.7} b={6.5} ust="3 NİSAN 2018" alt="ŞAMPİYONLAR LİGİ ÇEYREK FİNALİ  ·  TORİNO" y={735} /></Goster>
  <Vid s="t_rov2.mp4" a={8.25} b={13.1} k={[1, 1]} f={TOR} />
  <Vid s="t_rov4.mp4" a={13.1} b={15.4} k={[1, 1]} f={TOR} />
  <Vid s="t_rov5.mp4" a={15.4} b={18.1} k={[1, 1.03]} f="saturate(.95) contrast(1.06) brightness(1.3)" /><Vid s="t_rov6.mp4" a={18.1} b={21.3} k={[1, 1]} f="saturate(.95) contrast(1.06) brightness(1.3)" />
  <Goster a={21.3} b={26.5} cik={0.5}><Foto s="juve" a={21.3} b={26.5} p={[0.42, 0.6, 1.35]} q={[0.42, 0.36, 1.12]} e={E.sin} f={Isikli} vin={0.45} /></Goster>
  <Goster a={26.5} b={32.8} gir={0.4} cik={0.7}><Foto s="sirt" a={26.5} b={32.8} p={[0.47, 0.235, 1.03]} q={[0.225, 0.262, 1.85]} px={960} e={(n) => E.io(Math.min(1, Math.max(0, (n - 0.16) / 0.56)))} f={Isikli} vin={0.5} /></Goster>
  <Goster a={32.8} b={37.95} gir={0.4}><Foto s="monaco2" a={32.8} b={37.95} p={[0.5, 0.26, 1.02]} q={[0.5, 0.235, 1.08]} f={Isikli} vin={0.45} /><Kart a={33.1} b={37.3} ust="29 AĞUSTOS 2019" alt="MONACO" y={735} /></Goster>
  <Foto s="monaco" a={37.95} b={45.75} p={[0.5, 0.33, 1.6]} q={[0.42, 0.35, 1.18]} e={E.sin} f={Isikli} vin={0.45} />
  <Goster a={45.75} b={50.26} cik={1.2}><Foto s="monaco" a={45.75} b={50.26} p={[0.27, 0.32, 1.8]} q={[0.36, 0.36, 1.12]} e={E.sin} f={Isikli} vin={0.45} /></Goster></>);
const SonMac: React.FC = () => (<>
  <Goster a={0} b={4.7} gir={0.8}><Vid s="y_pen2c.mp4" a={0} b={4.7} hiz={0.95} k={[1.28, 1.36]} org="50% 20%" f={V} /><Bolum no="SEKİZ" ad="SON KARŞILAŞMA" /><Kart a={1.7} b={4.7} ust="8 ARALIK 2020" alt="NOU CAMP" y={735} /></Goster>
  <Nou a={4.7} b={7.2} k={[0.8, 0.9]} p={[0.5, 0.5]} q={[0.47, 0.52]} />
  <Vid s="b_ag.mp4" a={7.2} b={9.8} k={[1, 1.04]} f={V} /><Vid s="b_bos.mp4" a={9.8} b={11.9} k={[1.04, 1.1]} org="50% 20%" f={V} />
  <Foto s="selam" a={11.9} b={9.4 + K} p={[0.5, 0.15, 1.9]} q={[0.5, 0.215, 1.35]} d={0.02} e={E.sin} f={Isikli} vin={0.45} />
  <Vid s="t_pen0.mp4" a={9.4 + K} b={13.5 + K} k={[1, 1.06]} f={V} />
  <Vid s="y_pen1w.mp4" a={13.5 + K} b={20.6 + K} k={[1.25, 1.62]} org="49% 42%" f={V} />
  <Vid s="y_pen2a.mp4" a={20.6 + K} b={22.75 + K} k={[1.06, 1.1]} f={V} /><Vid s="y_pen2d.mp4" a={22.75 + K} b={24.95 + K} k={[1.05, 1.1]} f={V} />
  <Vid s="pn_b2.mp4" a={24.95 + K} b={28.1 + K} k={[1, 1.02]} f={PEN} />
  <Vid s="y_pen2b.mp4" a={28.1 + K} b={30.2 + K} k={[1, 1.03]} org="50% 0%" dy={26} f={V} /><Vid s="k_pen2.mp4" a={30.2 + K} b={31.75 + K} bas={7.4} k={[1.2, 1.32]} org="50% 60%" f={V} />
  <Goster a={31.75 + K} b={36.8 + K} cik={0.9}><Foto s="selam" a={31.75 + K} b={36.8 + K} p={[0.52, 0.18, 1.7]} q={[0.5, 0.265, 1.06]} d={0.05} e={E.sin} f={Isikli} vin={0.45} /></Goster>
  <Goster a={36.8 + K} b={42.2 + K} gir={0.5}><Foto s="veda" a={36.8 + K} b={42.2 + K} p={[0.52, 0.5, 1.03]} q={[0.52, 0.52, 1.3]} f={Isikli} vin={0.45} /></Goster>
  <Goster a={42.2 + K} b={54.698} cik={1.3}><Yari a={42.2 + K} b={54.698} ac={0.7} sol={<Foto s="juve" a={42.2 + K} b={54.698} p={[0.42, 0.33, 0.9]} q={[0.42, 0.32, 0.98]} px={490} f={Isikli} vin={0.35} />} sag={<Foto s="veda" a={42.2 + K} b={54.698} p={[0.5, 0.42, 0.9]} q={[0.5, 0.41, 0.98]} px={1430} f={Isikli} vin={0.35} />} /></Goster></>);
const Duvar: React.FC = () => (<>
  <Goster a={0} b={6.0} gir={1.0}><Foto s="m26c" a={0} b={6.0} p={[0.47, 0.72, 1.7]} q={[0.47, 0.56, 1.4]} f="brightness(.98)" vin={0.7} /><Bolum no="DOKUZ" ad="AYNI DUVAR" /></Goster>
  <Goster a={6.0} b={13.9} cik={0.7}><Foto s="rtunel" a={6.0} b={13.9} p={[0.55, 0.5, 1.04]} q={[0.54, 0.34, 1.5]} d={0.04} f="brightness(1.3) contrast(1.04)" vin={0.4} /><Kart a={6.2} b={9.6} ust="KATAR 2022" alt="ÇEYREK FİNAL" y={735} /></Goster>
  <Foto s="mkupa2" a={13.9} b={16.5} p={[0.5, 0.235, 1.02]} q={[0.5, 0.282, 1.04]} d={0.04} f={Isikli} vin={0.35} />
  <Goster a={16.5} b={22.9} cik={1.7}><Foto s="mkupa" a={16.5} b={22.9} p={[0.42, 0.36, 1.24]} q={[0.48, 0.42, 1.03]} d={0.05} e={E.sin} f={Isikli} vin={0.35} /></Goster>
  <Goster a={22.9} b={26.65} gir={0.3}><Vid s="y_r30b2.mp4" a={22.9} b={26.65} k={[1.01, 1.05]} org="50% 5%" dy={95} f={V} /><AbsoluteFill style={{ background: "radial-gradient(ellipse 34% 46% at 84% 76%, rgba(2,4,9,.85), rgba(2,4,9,.5) 50%, transparent 78%)" }} /><Yaz a={W(9, 5, 8)} b={26.65} x={1580} y={770} boy={120}>41</Yaz></Goster>
  <Goster a={26.65} b={29.1}><Foto s="m26d" a={26.65} b={29.1} p={[0.44, 0.32, 1.12]} q={[0.44, 0.31, 1.2]} f={Isikli} vin={0.45} /><AbsoluteFill style={{ background: "radial-gradient(ellipse 34% 46% at 84% 76%, rgba(2,4,9,.85), rgba(2,4,9,.5) 50%, transparent 78%)" }} /><Yaz a={W(9, 5, 12)} b={29.1} x={1580} y={770} boy={120}>39</Yaz></Goster>
  <Goster a={29.1} b={34.5}><Vid s="y_r30c.mp4" a={29.1} b={34.5} k={[1.03, 1.1]} f={V} /><Kart a={29.4} b={32.9} ust="SON 16" alt="PORTEKİZ 0 – 1 İSPANYA" y={735} x={900} /></Goster>
  <Goster a={34.5} b={39.2} cik={0.7}><Vid s="y_r30a.mp4" a={34.5} b={39.2} k={[1.03, 1.16]} org="58% 8%" dy={70} f={V} /></Goster>
  <Goster a={39.2} b={45.4} gir={0.4}><Foto s="m26e" a={39.2} b={45.4} p={[0.5, 0.42, 1.04]} q={[0.57, 0.22, 1.5]} d={0.03} f={Isikli} vin={0.4} /><Kart a={39.5} b={43.4} ust="FİNAL" alt="ARJANTİN 0 – 1 İSPANYA" y={735} /></Goster>
  <Foto s="dk14" a={45.4} b={49.25} p={[0.55, 0.45, 1.5]} q={[0.53, 0.43, 1.85]} d={0.02} f="saturate(.6) brightness(1.1)" vin={0.45} />
  <Foto s="m26b" a={49.25} b={53.15} p={[0.3, 0.64, 1.3]} q={[0.62, 0.25, 1.27]} d={0.03} e={(n) => E.io(Math.min(1, Math.max(0, (n - 0.08) / 0.5)))} f={Isikli} vin={0.4} />
  <Goster a={53.15} b={58.2} cik={0.5}><Foto s="m26c" a={53.15} b={58.2} p={[0.47, 0.32, 1.03]} q={[0.47, 0.52, 1.22]} d={0.04} e={E.sin} f={Isikli} vin={0.45} /></Goster>
  <Vid s="pn_d2.mp4" a={58.2} b={W(9, 12, 4) - 0.05} bas={0.05} k={[1, 1.02]} f={PEN} /><Foto s="pec" a={W(9, 12, 4) - 0.05} b={W(9, 12, 9) - 0.05} p={[0.49, 0.45, 1.6]} q={[0.49, 0.45, 1.8]} d={0} f={Isikli} vin={0.45} /><Foto s="mucadele" a={W(9, 12, 9) - 0.05} b={65.6} p={[0.45, 0.3, 1.03]} q={[0.47, 0.29, 1.15]} f={Isikli} vin={0.45} />
  <Goster a={65.6} b={70.3} cik={1.8}><Kam a={65.6} b={70.3} w={3322} h={2600} s={["h_iber.jpg"]} p={[IB(-3.7, 40)[0] / 3322, IB(-3.7, 40)[1] / 2600, 2.1]} q={[IB(-3.7, 39.8)[0] / 3322, IB(-3.7, 39.8)[1] / 2600, 1.35]} e={E.sin} f={HAR} /></Goster></>);
const Cocuklar: React.FC<{ a: number; b: number }> = ({ a, b }) => <Yari a={a} b={b} ac={0.8} sol={<Foto s="rcocuk" a={a} b={b} p={[0.5, 0.3, 0.74]} q={[0.5, 0.285, 0.86]} px={490} f="brightness(.8) saturate(.85)" vin={0.4} />} sag={<Foto s="mcocuk" a={a} b={b} p={[0.52, 0.27, 0.68]} q={[0.52, 0.25, 0.79]} px={1430} f="brightness(.8) saturate(.85)" vin={0.4} />} />;
const SonSoz: React.FC = () => { const b = W(10, 3, 4) - 0.05, c = W(10, 3, 7) - 0.05, z = W(10, 6, 3) - 0.05, v = W(10, 6, 7) - 0.05; return (<>
  <Goster a={0} b={4.3} gir={0.8}><Foto s="toren" a={0} b={4.3} p={[0.55, 0.33, 1.2]} q={[0.56, 0.31, 1.36]} f={Isikli} vin={0.45} /><Bolum no="ON" ad="SON SÖZ" /></Goster>
  <Goster a={4.3} b={9.1}><Foto s="mucadele" a={4.3} b={9.1} p={[0.46, 0.33, 1.03]} q={[0.48, 0.3, 1.16]} d={0.04} f={Isikli} vin={0.4} /><AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 50%, rgba(2,4,9,.9) 84%)" }} /><Yaz a={W(10, 2, 3)} b={9.1} x={1330} y={800} boy={110} kalin={300} harf={4}>16</Yaz><Yaz a={W(10, 2, 7)} b={9.1} x={560} y={800} boy={110} kalin={300} harf={4}>11</Yaz></Goster>
  <Foto s="mbd" a={9.1} b={b} p={[0.52, 0.74, 1.12]} q={[0.52, 0.25, 1.06]} e={E.io} f={Isikli} vin={0.4} /><Foto s="rucl" a={b} b={c} p={[0.48, 0.34, 1.05]} q={[0.5, 0.33, 1.14]} f={Isikli} vin={0.4} /><Foto s="mkupa" a={c} b={14.85} p={[0.43, 0.36, 1.05]} q={[0.44, 0.35, 1.15]} f={Isikli} vin={0.35} />
  <Goster a={14.85} b={18.7} cik={0.5}><Yari a={14.85} b={18.7} ac={0.6} sol={<Foto s="rbd" a={14.85} b={18.7} p={[0.5, 0.33, 0.62]} q={[0.5, 0.32, 0.67]} px={490} f={Isikli} vin={0.35} />} sag={<Foto s="mbd" a={14.85} b={18.7} p={[0.5, 0.42, 0.62]} q={[0.5, 0.41, 0.67]} px={1430} f={Isikli} vin={0.35} />} /></Goster>
  <Goster a={18.7} b={22.05} gir={0.5}><Foto s="toren" a={18.7} b={22.05} p={[0.55, 0.34, 1.55]} q={[0.55, 0.36, 1.15]} f={Isikli} vin={0.45} /></Goster>
  <Foto s="euro" a={22.05} b={z} p={[0.6, 0.27, 1.25]} q={[0.6, 0.265, 1.34]} f={Isikli} vin={0.4} /><Foto s="mkupa2" a={z} b={v} p={[0.5, 0.24, 1.02]} q={[0.5, 0.282, 1.04]} f={Isikli} vin={0.35} />
  <Goster a={v} b={28.2} cik={0.6}><Foto s="tunel" a={v} b={28.2} p={[0.52, 0.52, 1.3]} q={[0.5, 0.505, 1.05]} e={E.sin} f={Isikli} vin={0.45} /></Goster>
  <Goster a={28.2} b={33.0} gir={0.4} cik={0.4}><Foto s="formag" a={28.2} b={33.0} p={[0.56, 0.24, 1.9]} q={[0.52, 0.42, 1.15]} e={E.sin} f={Isikli} vin={0.45} /></Goster>
  <Goster a={33.0} b={37.7} gir={0.4} cik={0.7}><Vid s="cl_calma.mp4" a={33.0} b={37.7} bas={0.15} k={[1, 1.02]} f="contrast(1.04) brightness(1.32)" /></Goster>
  <Goster a={37.7} b={45.5} gir={0.6} cik={1.0}><Foto s="monaco2" a={37.7} b={45.5} p={[0.5, 0.225, 1.16]} q={[0.5, 0.25, 1.02]} e={E.sin} f={Isikli} vin={0.5} /></Goster>
  <Goster a={45.5} b={50.86} gir={0.3} cik={1.3}><Cocuklar a={45.5} b={50.86} /><AbsoluteFill style={{ background: "linear-gradient(180deg, transparent 45%, rgba(2,4,9,.92) 80%)" }} /><Yaz a={46.0} b={50.8} y={800} boy={84} kalin={300} harf={12}>SENCE KİM KAZANDI?</Yaz></Goster></>); };
const B = [BosKoltuk, SonMac, Duvar, SonSoz], SU = [50.26, 54.698, 70.3, 50.86];
const Kabuk: React.FC<{ no: number }> = ({ no }) => { const f = useCurrentFrame(), C = B[no]; return (<AbsoluteFill style={{ background: "#000", overflow: "hidden" }}><C />
  <div style={{ position: "absolute", inset: -512, backgroundImage: `url(${D("gren.png")})`, backgroundPosition: `${Math.floor(rnd(f) * 512)}px ${Math.floor(rnd(f + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.1 }} />
  <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: BANT, background: "#000" }} /><div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: BANT, background: "#000" }} /></AbsoluteFill>); };
void ip; void useT;
export const Ilk7Compositions = () => <>{B.map((_, i) => <Composition key={i} id={`Ilk${8 + i}`} component={Kabuk} durationInFrames={Math.round(SU[i] * FPS)} fps={FPS} width={1920} height={1080} defaultProps={{ no: i }} />)}</>;
