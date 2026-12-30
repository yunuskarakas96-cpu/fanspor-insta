import json,os,re
R='/home/claude/fanspor-insta/video/';P=R+'projeler/ronaldo-messi-36/';O=R+'remotion/public/otuz/';o=[]
for x in json.load(open(P+'zamanlama.json'))['kelimeler']:
    if x['w'].strip() in ',.!?:' and o:o[-1]['w']+=x['w'].strip()
    else:o.append(dict(x,w=x['w'].strip()))
json.dump(o,open(R+'remotion/src/otuz_kelimeler.json','w'),ensure_ascii=False)
def T(ifade,n=1): # n. geçişin başlangıç saniyesi
    q=ifade.replace('İ','i').lower().split();k=0;v=[re.sub(r"[.,?!:]","",x['w'].replace('İ','i')).lower() for x in o]
    for i in range(len(v)):
        if v[i:i+len(q)]==q:
            k+=1
            if k==n:return round(o[i]['s'],2)
    raise SystemExit('yok: '+ifade)
SON=o[-1]['e'];SURE=round(SON+1.5,1)
a=open(R+'remotion/src/Baris.tsx').read()
bas=a[:a.index('/* 1. kanca')].replace('./baris_','./otuz_').replace('baris/','otuz/').replace('SURE = 38.4',f'SURE = {SURE}').replace('// Barış Alper:','// Ronaldo-Messi 36 maç:').replace('"./otuz_harf','"./ornek_harf')
kutu=a[a.index('    {son > 0 && <div style'):a.index('  </>);\n};',a.index('    {son > 0 && <div style'))]
Yz=T('yorumlara yaz')
alt=a[a.index('/* ---------- altyazı'):a.index('/* ---------- birleştirme')].replace('SON_YAZI = 36.45',f'SON_YAZI = {Yz-.05}').replace('.replace("LİGA", "LIGA")','.replace("LİONEL", "LIONEL").replace("MESSİ", "MESSI").replace("MADRİD", "MADRID")')
son=a[a.index('/* ---------- birleştirme'):].replace('Baris','Otuz')
t=dict(ilk=T('ilki'),ron=T('ronaldo yirmi'),mes=T('messi yirmi'),pen=T('ronaldo maçın'),kac=T('kaçırdı'),mac0=T('maç sıfır'),roma=T('bir yıl sonra'),sl=T("şampiyonlar ligi"),kafa=T('messi kafayla'),kupa=T("kupa barcelona'nın"),yaz=T('o yaz'),artik=T('artık aynı'),c11=T('iki bin on bir'),bukez=T('bu kez kafayla'),r11=T("ronaldo'ydu"),hafta=T('bir hafta'),iki=T('iki golle'),c12=T('iki bin on ikide'),ikis=T('ikisi de ikişer'),m22=T('maç iki iki'),nis=T('nisan',2),son17=T('son anlarda'),frm=T('ve formasını'),ay=T('dört ay'),ayn=T('aynısını'),y20=T('son maç'),bos=T('ama tribünler'),top=T('topun başında'),yine=T('yine penaltı'),atti=T('bu kez attı'),hem=T('hem de'),tal=T('otuz altı maçın'),m16=T('messi on altı'),r11k=T('ronaldo on bir'),gol=T('goller ise'),yil=T('on iki yıl'),bir=T('arada sadece'),mon=T('ronaldo yıllar'),soz=T('o beni'),ben=T('ben de onu'),bel=T('belki de'),buy=T('bu kadar büyüdü'),sen=T('sence bu'),kaz=T('kazananı'),yz=Yz)
print(t,SURE);json.dump(dict(t,SURE=SURE),open('/home/claude/w/otuz_t.json','w'))
S=r'''/* ---------- sinema: derinlikli fotoğraf ve klip ---------- */
const MASK = "linear-gradient(#000 66%, rgba(0,0,0,.55) 82%, transparent 99%)";
const Derin: React.FC<{ s: string; kat?: boolean; fx: number; fy: number; x: number; y: number; k: number; a: number; z?: number; pan?: number; h?: number; f?: string }> = ({ s: ad, kat, fx, fy: fy0, x, y, k, a, z = 0.018, pan = 0, h = 1360, f = "" }) => {
  const t = useT(), u = Math.max(0, t - a), [w, H0] = OLCU[ad as keyof typeof OLCU], fy = (fy0 * (H0 - 400) + 400) / H0, st = (m: number, p: number): React.CSSProperties => ({ position: "absolute", left: x - fx * w, top: y - fy * H0, width: w, height: H0, maxWidth: "none", transformOrigin: `${fx * 100}% ${fy * 100}%`, transform: `translate(${pan * u * p}px, 0) scale(${k * m})` });
  return <div style={{ position: "absolute", left: 0, top: 0, width: W, height: h, overflow: "hidden", WebkitMaskImage: MASK }}><Img src={s(`${ad}.jpg`)} style={{ ...st(1 + z * u * (kat ? 0.45 : 1), kat ? 0.3 : 1), filter: `contrast(1.05) saturate(.94) ${kat ? "brightness(.86) blur(2px)" : ""} ${f}` }} />{kat && <Img src={s(`${ad}_k.png`)} style={{ ...st(1.006 + z * u, 1), filter: `contrast(1.06) saturate(.97) ${f}` }} />}
    <AbsoluteFill style={{ background: "#0e8a3c", mixBlendMode: "soft-light", opacity: 0.4 }} /></div>;
};
const Klip: React.FC<{ ad: string; n: number; a: number; hiz?: number }> = ({ ad, n, a, hiz = 0.85 }) => {
  const t = useT(), i = Math.max(0, Math.min(n - 1, Math.floor((t - a) * 30 * hiz + 1e-4)));
  return <div style={{ position: "absolute", left: 0, top: 0, width: W, height: 1360, overflow: "hidden", WebkitMaskImage: MASK }}><Img src={s(`${ad}_${String(i).padStart(3, "0")}.jpg`)} style={{ position: "absolute", left: 0, top: 0, width: 1224, height: 1360, marginLeft: -72, transform: `scale(${1 + (t - a) * 0.012})`, filter: "contrast(1.06) saturate(.92)" }} /><AbsoluteFill style={{ background: "#0e8a3c", mixBlendMode: "soft-light", opacity: 0.2 }} /></div>;
};
const Yum: React.FC<{ a: number; b?: number; d?: number; children: React.ReactNode }> = ({ a, b = 999, d = 0.45, children }) => { const t = useT(); if (t < a || t >= b) return null; const p = ip(t, a, a + d, 0, 1, E.lin); return <AbsoluteFill style={{ opacity: p, background: ZEMIN }}>{children}</AbsoluteFill>; };
const Zem: React.FC<{ children: React.ReactNode }> = ({ children }) => <AbsoluteFill style={{ background: ZEMIN }}>{children}<Duman y={760} o={0.09} renk="#8CFFA0" hiz={45} /><AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(4,9,6,.62) 0%, rgba(4,9,6,0) 15%, rgba(4,9,6,0) 48%, rgba(4,9,6,.55) 62%, rgba(4,9,6,.86) 74%, #040906 88%)" }} /></AbsoluteFill>;
const Iki: React.FC<{ a: number; sol: React.ReactNode; sag: React.ReactNode }> = ({ a, sol, sag }) => { const t = useT(), p = ip(t, a, a + 0.7, 0, 1, E.io), k = (1 - p) * 90; return <><div style={{ position: "absolute", inset: 0, clipPath: "polygon(0 0, 55% 0, 46% 72%, 0 72%)", transform: `translateX(${-k}px)` }}>{sol}</div><div style={{ position: "absolute", inset: 0, clipPath: "polygon(55% 0, 100% 0, 100% 72%, 46% 72%)", transform: `translateX(${k}px)` }}>{sag}</div>
  <svg width={W} height={H} style={{ position: "absolute", filter: `drop-shadow(0 0 16px ${LIME})`, WebkitMaskImage: "linear-gradient(#000 45%, transparent 68%)" }}><line x1={594} y1={0} x2={594 - 97.2 * p} y2={1382 * p} stroke={LIME} strokeWidth={7} /></svg></>; };
// 36 maçlık çizgi: hikâye ilerledikçe dolar
const RAY: [number, number][] = [[@@ilk@@, 1], [@@sl@@, 3], [@@bukez@@, 9], [@@hafta@@, 10], [@@ikis@@, 20], [@@son17@@, 32], [@@ay@@, 33], [@@y20@@, 36]];
const Ray: React.FC = () => {
  const t = useT(), g = ip(t, @@ilk@@ - 0.2, @@ilk@@ + 0.5, 0, 1) * ip(t, @@mon@@ - 0.2, @@mon@@ + 0.3, 1, 0); if (g <= 0) return null;
  let v = 0, n = 0, son = 0; for (const [a, k] of RAY) if (t >= a) { v = n + (k - n) * ip(t, a, a + 0.8, 0, 1, E.yum); n = k; son = a; } const no = Math.max(1, Math.round(v)), h = Math.exp(-Math.max(0, t - son - 0.6) * 3);
  return <div style={{ position: "absolute", left: 0, top: 0, opacity: g }}><div style={{ position: "absolute", left: 660, width: 360, top: 82, textAlign: "right", fontFamily: "Genis", fontSize: 34, letterSpacing: ".04em", color: "white", textShadow: "0 2px 14px rgba(0,0,0,.9)", whiteSpace: "nowrap" }}>MAÇ <span style={{ color: LIME, display: "inline-block", minWidth: 50 }}>{no}</span> / 36</div>
    {Array.from({ length: 36 }, (_, i) => <div key={i} style={{ position: "absolute", left: 196 + i * 23, top: 146, width: 15, height: i === no - 1 ? 26 : 16, marginTop: i === no - 1 ? -5 : 0, borderRadius: 4, background: i < no ? LIME : "rgba(255,255,255,.28)", boxShadow: i === no - 1 ? `0 0 ${14 + 16 * h}px ${LIME}` : undefined }} />)}</div>;
};
/* 1 */
const Kanca: React.FC = () => <Zem><Derin s="walk" kat fx={0.52} fy={0.46} x={560} y={600} k={0.74} a={0} z={0.02} pan={-3} /></Zem>;
const KancaY: React.FC = () => <><Et a={-1} c={@@otuz@@ - 0.1} y={1015}>36 MAÇ, SADECE 1 GOL FARK</Et><Satir a={-1} c={@@otuz@@ - 0.15} y={1290} m={236}>RONALDO</Satir><Satir a={-1} c={@@otuz@@ - 0.1} y={1510} renk={LIME} m={236}>MESSI</Satir><Satir a={@@otuz@@} y={1290} m={250}>36 KEZ</Satir><Satir a={@@otuz@@ + 0.35} y={1510} renk={LIME}>KARŞI KARŞIYA</Satir></>;
/* 2: 23 Nisan 2008 */
const Ilk: React.FC = () => { const A = @@ilk@@ - 0.35; return <><Zem><Iki a={A} sol={<Derin s="gencr" fx={0.45} fy={0.2} x={285} y={430} k={0.62} a={A} />} sag={<Derin s="gencm" fx={0.45} fy={0.42} x={800} y={600} k={0.62} a={A} />} /></Zem>
  <Et a={@@ilk@@} c={@@ron@@ - 0.1} y={1015}>23 NİSAN 2008 · CAMP NOU</Et><Satir a={@@ilk@@ + 0.1} c={@@ron@@ - 0.15} y={1290} m={230}>İLK</Satir><Satir a={@@ilk@@ + 0.4} c={@@ron@@ - 0.1} y={1510} renk={LIME} m={215}>KARŞILAŞMA</Satir>
  <Satir a={@@ron@@} y={1300} g={440} m={170}>RONALDO</Satir><Satir a={@@ron@@ + 0.3} y={1500} g={440} m={185} renk={LIME}>23 YAŞ</Satir><Satir a={@@mes@@} x={590} y={1300} g={430} m={170}>MESSI</Satir><Satir a={@@mes@@ + 0.25} x={590} y={1500} g={430} m={185} renk={LIME}>20 YAŞ</Satir></>; };
const Pen08: React.FC = () => <><Zem><Klip ad="pen08" n={81} a={@@pen@@ - 0.35} hiz={@@h08@@} /><Yum a={@@kac@@ + 0.35} d={0.35}><Klip ad="yuz08" n={56} a={@@kac@@ - 0.05} hiz={0.75} /></Yum></Zem>
  <Et a={@@pen@@ + 0.2} c={@@mac0@@ - 0.1} y={1070}>MAÇIN BAŞI</Et><Satir a={@@pen@@ + 0.9} c={@@mac0@@ - 0.1} y={1290} m={215}>PENALTI</Satir><Satir a={@@kac@@} c={@@mac0@@ - 0.05} y={1510} renk={LIME} m={236}>KAÇTI</Satir>
  <Et a={@@mac0@@ + 0.1} y={1130}>BARCELONA · MANCHESTER UNITED</Et><Satir a={@@mac0@@ + 0.2} y={1490} renk={LIME} m={330}>0 - 0</Satir></>;
/* 3: Roma */
const Roma: React.FC = () => <><Zem><Derin s="roma" fx={0.32} fy={0.4} x={450} y={560} k={0.8} a={@@roma@@ - 0.4} z={0.03} /><Yum a={@@kupa@@ - 0.25}><Derin s="romab" kat fx={0.5} fy={0.25} x={540} y={450} k={0.72} a={@@kupa@@ - 0.25} z={0.03} /></Yum></Zem>
  <Et a={@@roma@@} c={@@kafa@@ - 0.1} y={1070}>27 MAYIS 2009 · ROMA</Et><Satir a={@@sl@@} c={@@kafa@@ - 0.15} y={1290} m={200}>ŞAMPİYONLAR LİGİ</Satir><Satir a={@@sl@@ + 0.6} c={@@kafa@@ - 0.1} y={1510} renk={LIME} m={215}>FİNALİ</Satir>
  <Et a={@@kafa@@} y={1050}>BARCELONA 2 - 0 MAN UNITED</Et><Satir a={@@kafa@@ + 0.1} y={1290} m={215}>GOL</Satir><Satir a={@@kafa@@ + 0.35} y={1510} renk={LIME} m={225}>MESSI</Satir></>;
/* 4: Madrid */
const Tanitim: React.FC = () => <><Zem><Derin s="tanitim" kat fx={0.53} fy={0.3} x={560} y={430} k={0.94} a={@@yaz@@ - 0.35} z={0.022} pan={4} /></Zem>
  <Et a={@@yaz@@} y={1070}>2009 YAZI</Et><Satir a={@@yaz@@ + 0.3} c={@@artik@@ - 0.15} y={1290} m={215}>RONALDO</Satir><Satir a={@@yaz@@ + 0.8} c={@@artik@@ - 0.1} y={1510} renk={LIME} m={215}>REAL MADRID'DE</Satir><Satir a={@@artik@@} y={1290} m={215}>ARTIK</Satir><Satir a={@@artik@@ + 0.3} y={1510} renk={LIME} m={225}>AYNI LİGDE</Satir></>;
/* 5-6: 2011 */
const Kral: React.FC = () => <><Zem><Derin s="kafa" fx={0.45} fy={0.14} x={500} y={420} k={0.85} a={@@c11@@ - 0.35} z={0.028} /><Yum a={@@r11@@ + 0.1} d={0.3}><Klip ad="kosu11" n={49} a={@@r11@@ + 0.1} hiz={0.8} /></Yum></Zem>
  <Et a={@@c11@@} y={1040}>20 NİSAN 2011 · KRAL KUPASI</Et><Satir a={@@c11@@ + 0.5} c={@@bukez@@ - 0.1} y={1290} m={230}>FİNAL</Satir><Satir a={@@bukez@@} y={1290} m={205}>BU KEZ KAFAYLA</Satir><Satir a={@@r11@@ - 0.05} y={1510} renk={LIME} m={225}>RONALDO</Satir></>;
const Cevap: React.FC = () => <><Zem><Derin s="bern" kat fx={0.4} fy={0.16} x={530} y={440} k={0.8} a={@@hafta@@ - 0.35} z={0.03} /><Yum a={@@iki@@ - 0.35} d={0.3}><Klip ad="messi11" n={102} a={@@iki@@ - 1.2} hiz={1.25} /></Yum></Zem>
  <Et a={@@hafta@@} y={1050}>BİR HAFTA SONRA · MADRID</Et><Satir a={@@hafta@@ + 0.3} y={1290} m={215}>MESSI'DEN</Satir><Satir a={@@iki@@ - 0.1} y={1510} renk={LIME} m={215}>2 GOLLÜ CEVAP</Satir></>;
/* 7 */
const Esit: React.FC = () => <><Zem><Derin s="ikili" fx={0.575} fy={0.3} x={540} y={500} k={0.9} a={@@c12@@ - 0.35} z={0.024} /></Zem>
  <Et a={@@c12@@} c={@@m22@@ - 0.1} y={1015}>7 EKİM 2012 · CAMP NOU</Et><Satir a={@@ikis@@} c={@@m22@@ - 0.15} y={1290} m={215}>İKİSİ DE</Satir><Satir a={@@ikis@@ + 0.4} c={@@m22@@ - 0.1} y={1510} renk={LIME} m={215}>2 GOL ATTI</Satir>
  <Et a={@@m22@@} y={1130}>BARCELONA · REAL MADRID</Et><Satir a={@@m22@@ + 0.1} y={1490} renk={LIME} m={330}>2 - 2</Satir></>;
/* 8 */
const Forma: React.FC = () => <><Zem><Klip ad="forma17" n={96} a={@@nis@@ - 0.35} hiz={@@h17@@} /><Yum a={@@frm@@ + 0.25} d={0.4}><Derin s="formam" fx={0.42} fy={0.42} x={500} y={590} k={1.0} a={@@frm@@} z={0.02} pan={-5} /></Yum></Zem>
  <Et a={@@nis@@} y={1060}>23 NİSAN 2017 · MADRID</Et><Satir a={@@son17@@ - 0.2} c={@@frm@@ - 0.1} y={1290} m={215}>SON ANDA</Satir><Satir a={@@son17@@ + 0.25} c={@@frm@@ - 0.05} y={1510} renk={LIME} m={225}>MESSI</Satir><Satir a={@@frm@@} y={1290} m={215}>FORMASINI</Satir><Satir a={@@frm@@ + 0.5} y={1510} renk={LIME} m={225}>GÖSTERDİ</Satir></>;
const Forma2: React.FC = () => <><Zem><Derin s="formar" kat fx={0.5} fy={0.25} x={540} y={560} k={0.66} a={@@ay@@ - 0.35} z={0.03} /></Zem>
  <Et a={@@ay@@} y={1070}>13 AĞUSTOS 2017 · BARSELONA</Et><Satir a={@@ay@@ + 0.5} y={1290} m={215}>RONALDO DA</Satir><Satir a={@@ayn@@} y={1510} renk={LIME} m={225}>AYNISINI YAPTI</Satir></>;
/* 9: son maç */
const SonMac: React.FC = () => <><Zem><Derin s="camp" kat fx={0.5} fy={0.22} x={540} y={520} k={0.66} a={@@y20@@ - 0.4} z={0.02} /><Yum a={@@top@@ - 0.3}><Klip ad="pen20" n={100} a={@@top@@ - 0.3} hiz={@@h20@@} /></Yum><Yum a={@@hem@@ - 0.15} d={0.25}><Klip ad="gol20" n={46} a={@@hem@@ - 0.15} hiz={0.75} /></Yum></Zem>
  <Et a={@@y20@@} c={@@top@@ - 0.1} y={1070}>8 ARALIK 2020 · CAMP NOU</Et><Satir a={@@y20@@ + 0.2} c={@@top@@ - 0.15} y={1290} m={225}>SON</Satir><Satir a={@@y20@@ + 0.55} c={@@top@@ - 0.1} y={1510} renk={LIME} m={215}>KARŞILAŞMA</Satir>
  <Et a={@@top@@} y={1070}>12 YIL SONRA</Et><Satir a={@@top@@ + 0.4} c={@@atti@@ - 0.12} y={1290} m={215}>YİNE RONALDO</Satir><Satir a={@@yine@@} c={@@atti@@ - 0.08} y={1510} renk={LIME} m={215}>YİNE PENALTI</Satir><Satir a={@@atti@@} y={1290} m={225}>BU KEZ ATTI</Satir><Satir a={@@hem@@} y={1510} renk={LIME} m={225}>HEM DE 2 KEZ</Satir></>;
/* 10: bilanço */
const Bilanco: React.FC = () => {
  const t = useT(), A = @@tal@@ - 0.35, g = ip(t, @@gol@@ - 0.1, @@gol@@ + 0.4, 0, 1), q = ip(t, @@bir@@ - 0.35, @@bir@@, 0, 1), S = (x: number, y: number, a: number, v: number, r: string, b = 200) => t < a ? null : <Orta x={x} y={y} b={b} renk={r} k={0.9 + 0.1 * Math.min(1.08, yay(t, a, 14, 0.7))} o={ip(t, a, a + 0.25, 0, 1)}>{Math.round(ip(t, a, a + 0.6, 0, v, E.yum))}</Orta>;
  return <><Zem><Iki a={A} sol={<Derin s="port_m" fx={0.5} fy={0.23} x={290} y={500} k={0.62} a={A} />} sag={<Derin s="port_r" fx={0.5} fy={0.22} x={810} y={500} k={0.62} a={A} />} /></Zem>
    <div style={{ opacity: 1 - q }}><Orta x={230} y={1010} b={78}>MESSI</Orta><Orta x={850} y={1010} b={78}>RONALDO</Orta>
      <Cam x={60} y={1075} w={960} h={220} p={ip(t, @@m16@@ - 0.4, @@m16@@ + 0.2, 0, 1)}>{null}</Cam>{S(230, 1190, @@m16@@ + 0.2, 16, LIME)}{t > @@m16@@ - 0.2 && <><Orta x={540} y={1160} b={44} aile="Genis">GALİBİYET</Orta><Orta x={540} y={1222} b={30} aile="Genis" renk="rgba(255,255,255,.75)">9 BERABERLİK</Orta></>}{S(850, 1190, @@r11k@@ + 0.2, 11, "white")}
      <Cam x={60} y={1320} w={960} h={220} p={g}>{null}</Cam>{g > 0 && <Orta x={540} y={1430} b={44} aile="Genis" o={g}>GOL</Orta>}{S(230, 1435, @@gol@@ + 0.45, 22, LIME)}{S(850, 1435, @@gol@@ + 1.05, 21, "white")}</div>
    <Et a={@@bir@@ - 0.1} y={1050}>12 YIL, 36 MAÇ</Et><Satir a={@@bir@@} y={1290} m={215}>FARK SADECE</Satir><Satir a={@@bir@@ + 0.45} y={1510} renk={LIME} m={250}>1 GOL</Satir></>;
};
/* 11: Monaco */
const Monaco: React.FC = () => <><Zem><Derin s="monaco" fx={0.485} fy={0.34} x={540} y={560} k={0.83} a={@@mon@@ - 0.4} z={0.018} pan={-3} /></Zem>
  <Et a={@@mon@@ + 0.1} y={1060}>MONACO, 2019 · RONALDO</Et><Satir a={@@soz@@} y={1290} m={200}>"O BENİ İLERİ İTTİ</Satir><Satir a={@@ben@@} y={1510} renk={LIME} m={215}>BEN DE ONU"</Satir></>;
/* 12 */
const Birlikte: React.FC = () => <><Zem><Derin s="camp" kat fx={0.52} fy={0.16} x={540} y={470} k={0.86} a={@@bel@@ - 0.4} z={0.022} /></Zem>
  <Satir a={@@bel@@ + 0.4} y={1290} m={215}>BİRBİRLERİNİ</Satir><Satir a={@@buy@@ - 0.1} y={1510} renk={LIME} m={225}>BÜYÜTTÜLER</Satir></>;
const Final: React.FC = () => {
  const t = useT(), A = @@sen@@ - 0.35, son = ip(t, @@yz@@ - 0.1, @@yz@@ + 0.3, 0, 1, E.io), metin = "Bence ", tus = Math.floor(Math.max(0, (t - @@yz@@ - 0.35) / 0.08)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><Zem><Iki a={A} sol={<Derin s="port_r" kat fx={0.5} fy={0.22} x={285} y={470} k={0.66} a={A} />} sag={<Derin s="port_m" kat fx={0.5} fy={0.23} x={815} y={470} k={0.66} a={A} />} /></Zem>
    <Et a={@@sen@@} y={950}>36 MAÇLIK DÜELLO</Et><Satir a={@@kaz@@ - 0.35} y={1175} m={215}>KAZANANI</Satir><Satir a={@@kaz@@ + 0.1} y={1380} renk={LIME} m={215}>SENCE KİM?</Satir>
'''+kutu+'''  </>);
};

'''
t['otuz']=T('otuz altı kez');t['h08']=round(81/30/max(.6,t['kac']+.7-(t['pen']-.35)),3);t['h17']=round(92/30/(t['frm']+.7-(t['nis']-.35)),3)
t['h20']=round(66/30/max(.6,t['atti']+.15-(t['top']-.3)),3) # top bu ana ağlara gider
S=re.sub(r'@@(\w+)@@',lambda m:str(t[m[1]]),S);S=re.sub(r'\{(\d+\.?\d*) ([+-]) (\d+\.?\d*)\}',lambda m:'{'+str(round(float(m[1])+(1 if m[2]=='+' else -1)*float(m[3]),2))+'}',S)
i=son.index('    <Gec a={0}');j=son.index('    <AbsoluteFill style={{ background: "radial-gradient(ellipse 90%')
B=[('Kanca',0),('Ilk','ilk'),('Pen08','pen'),('Roma','roma'),('Tanitim','yaz'),('Kral','c11'),('Cevap','hafta'),('Esit','c12'),('Forma','nis'),('Forma2','ay'),('SonMac','y20'),('Bilanco','tal'),('Monaco','mon'),('Birlikte','bel'),('Final','sen')]
sil={'Ilk','Roma','Tanitim','Esit','Forma','SonMac','Bilanco','Final'};g=''
for n,(ad,k) in enumerate(B):
    a0=0 if k==0 else round(t[k]-.35,2);b0=99 if n+1==len(B) else round(t[B[n+1][1]]-.35+.62,2);ic=f'<{ad} />'+('<KancaY />' if n==0 else '')
    g+=f'    <Gec a={{{a0}}} b={{{b0}}} d={{0.6}} yon={{{1 if n%2 else -1}}}>{ic}</Gec>\n' if ad in sil or n==0 else f'    <Yum a={{{a0}}} b={{{b0}}} d={{0.5}}>{ic}</Yum>\n'
son=son[:i]+g+son[j:].replace('    <Altyazi />','    <Ray /><Altyazi />')
open(R+'remotion/src/Otuz.tsx','w').write(bas+S+alt+son)
rd=lambda p:open(R+'remotion/'+p).read()
open(R+'remotion/src/otuz_index.ts','w').write(rd('src/baris_index.ts').replace('Baris','Otuz'))
for n in('onizle','render'):open(R+f'remotion/araclar/otuz_{n}.mjs','w').write(rd(f'araclar/baris_{n}.mjs').replace('baris_index','otuz_index').replace("'Baris'","'Otuz'").replace('baris_goruntu','otuz_goruntu'))
