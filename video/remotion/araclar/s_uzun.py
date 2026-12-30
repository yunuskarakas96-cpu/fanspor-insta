import json,re
R='/home/claude/fanspor-insta/video/remotion/';K=json.load(open('/home/claude/w/uzun_k.json'));Z=json.load(open('/home/claude/w/uzun_t.json'));D=Z['D'];bB=Z['bB'];SON=Z['SON']
v=[re.sub(r"[.,?!:]","",x['w'].replace('İ','i')).lower() for x in K]
def W(p,n=1,b=0,son=False):
    q=p.replace('İ','i').lower().split();k=0
    for i in range(len(v)):
        if K[i]['s']>=b and v[i:i+len(q)]==q:
            k+=1
            if k==n:return K[i+len(q)-1]['e'] if son else K[i]['s']
    raise SystemExit('yok '+p)
B=bB
# (baş, ad, tür, odak x, odak y, zoom0, zoom1, kayma px, geçiş sn, klip: ilk kare, hız)
F=lambda t,ad,ox=.5,oy=.3,z0=1.0,z1=1.07,dx=0,g=.8:dict(a=t,ad=ad,tur='foto',ox=ox,oy=oy,z0=z0,z1=z1,dx=dx,g=g)
C=lambda t,ad,ilk=0,hiz=1.,g=.35:dict(a=t,ad=ad,tur='klip',ilk=ilk,hiz=hiz,g=g,z0=1.0,z1=1.03)
def gercek(t0,ad,kare,anh,g=.35,h=1.0):return C(t0,ad,round(kare-(anh-t0)*30*h),h,g) # hızlandırma yok, klip ortasından başlar
def vur(t0,ad,kare,anh,g=.35): # 'kare' numaralı kare tam 'anh' anına denk gelsin
    return C(t0,ad,0,round(kare/30/(anh-t0),3),g)
S=[F(0,'port_r',.5,.1,1.08,1.14,-10,0),F(W('lionel messi')-.35,'port_m',.5,.1,1.06,1.12,10,.9),F(W('kariyerleri')-.45,'walk',.5,.35,1.0,1.08,-14,1.),
F(W('ilki')-.35,'gencr',.5,.2,1.02,1.09,10),F(W("messi 21'ine")-.35,'gencm',.5,.3,1.02,1.09,-10),
vur(W('ronaldo maçın')-.3,'pen08',48,W('kaçırdı')+.1),C(W('kaçırdı')+.75,'yuz08',10,.8,.4),F(W('maç sıfır')+.35,'pen',.5,.3,1.0,1.06,-8),
F(W('bir yıl sonra')-.35,'roma',.4,.35,1.0,1.08,8),F(W("kupa barcelona'nın")-.3,'romab',.5,.2,1.0,1.08,-8),
F(W('o yaz')-.35,'tanitim',.5,.3,1.0,1.1,14),
C(W('iki bin on bir')-.35,'gol11',0,.9,.6),F(W('bu kez kafayla')-.3,'kafa',.4,.2,1.0,1.08,6,.5),C(W("ronaldo'ydu")+.05,'kosu11',0,.75),
F(W('bir hafta')-.4,'bern',.5,.2,1.0,1.08,-8,.5),gercek(W('messi',4)-.2,'messi11',106,W('cevap verdi')+.75,.4),
F(W('iki bin on ikide')-.08,'m91',.5,.0,1.0,1.06,10),C(W('ikisi de ikişer')-.1,'sakin',0,.8,.5),
vur(W('nisan',2)-.4,'gol17',72,W('golü attı')+.2,.6),C(W('ve formasını')-.05,'forma17',12,.8),F(W('tribününe')+.15,'formam',.5,.5,1.0,1.09,-10,.6),
F(W('dört ay')-.35,'formar',.5,.1,1.0,1.08,8),F(W("barselona'da yaptı")-.1,'formarb',.5,.1,1.0,1.06,-6,.6),
F(W('son maç')-.4,'camp',.45,.1,1.0,1.08,-10,.9),vur(W('ronaldo vardı')-.4,'pen20',62,W('attı',4)+.15,.6),C(W('hem de')-.05,'gol20',0,.6),
F(W('otuz altı maçın')-.4,'m26',.5,.1,1.0,1.07,-10,.9),F(W('ronaldo on bir')-.25,'formar',.35,.1,1.08,1.14,10,.6),F(W('goller ise')-.35,'ikili',.5,.2,1.0,1.08,-8),
F(W('2019\'da bir')-.4,'monaco',.45,.3,1.0,1.08,-10,.9),F(W('ronaldo gülerek')-.3,'monaco',.62,.3,1.4,1.48,8,.7),F(W('düşünsene')-.35,'camp',.45,.05,1.22,1.3,8,.9),
F(B-.9,'mia',.5,.12,1.0,1.08,-10,1.1),F(W('hatta',1,B)-.3,'k22',.5,.3,1.0,1.08,8),F(W('biri sekiz',1,B)-.3,'bdm',.5,.2,1.0,1.06,-8),F(W('öteki beş',1,B)-.25,'bdr',.5,.2,1.0,1.06,8,.6),F(W('biri şampiyonlar',1,B)-.3,'kupa08',.5,.3,1.0,1.06,-8),F(W('öteki dört',1,B)-.25,'romab',.5,.15,1.05,1.12,6,.6),F(W('liste uzar',1,B)-.35,'formay',.5,.3,1.0,1.08,-10),
F(W('ama ondan',1,B)-.5,'tanitim',.5,.3,1.12,1.2,-12,1.1),C(W('bu iki adam',1,B)-.3,'messi11',0,.85,.6),F(W('futbola gönül',1,B)-.4,'formarb',.5,.1,1.0,1.07,8),
C(W('el clásico olduğu',1,B)-.5,'gol17',60,.8,.9),F(W('maç 90',1,B)-.35,'formam',.35,.4,1.1,1.18,-10,.7),F(W('muhabbeti',1,B)-.3,'walk',.55,.35,1.12,1.18,-10,.7),F(W('ertesi gün',1,B)-.4,'ikili',.5,.2,1.1,1.17,8),F(W('messi mi',1,B)-.3,'port_m',.5,.08,1.1,1.14,-6,.45),F(W('ronaldo mu',1,B)-.2,'port_r',.5,.08,1.1,1.14,6,.4),
F(W('bu yüzden tartışmayan',1,B)-.35,'monaco',.35,.25,1.15,1.23,-8),
gercek(W('bir gece messi',1,B)-.45,'solo11',172,W('golü attı',1,B)+.35,.8),C(W('bir gece ronaldo',1,B)-.35,'rovw',45,1.0,.6),C(W('sırtını',1,B)-.25,'rovy',0,1.34,.3),C(W('juventus tribünü',1,B)+.1,'rovt',40,1.0,.4),C(W('kendilerine',1,B)-.15,'rovh',0,1.12,.45),
F(W('messi bir yılda',1,B)-.45,'m91',.5,.0,1.03,1.1,-8,.9),F(W('ronaldo şampiyonlar',1,B)-.35,'ucl_r',.5,.2,1.0,1.08,8),F(W('bu rakamlara',1,B)-.4,'gencm',.5,.2,1.05,1.12,-8),
F(W('kaybettikleri',1,B)-.5,'k14',.5,.4,1.0,1.1,-8,1.1),F(W('sekiz yıl',1,B)-.35,'k22',.5,.25,1.05,1.12,8),F(W("ronaldo katar'da",1,B)-.4,'tunel',.5,.3,1.0,1.08,-8,.9),F(W('bugün',1,B)-.35,'nassr',.45,.4,1.08,1.16,8),
F(W('yani bir gün',1,B)-.5,'veda',.5,.3,1.0,1.07,-6,1.1),C(W('bırakacak',1,B)-.1,'ron26',0,.7,.8),F(W('yerlerine',1,B)-.4,'arda',.5,.2,1.0,1.06,8),
F(W('ama böyle iki',1,B)-.4,'ikili',.5,.2,1.05,1.14,-8,.8),F(W('ben bir daha',1,B)-.4,'camp',.45,.05,1.25,1.33,10,.9),
F(W('hangisi daha',1,B)-.5,'m26',.5,.15,1.05,1.12,8,.9),C(W('çünkü bilmiyorum',1,B)-.5,'ron26b',0,.7,.7),C(W('bildiğim tek',1,B)-.35,'gol17',60,.75,.8),F(W('biz de denk',1,B)-.4,'formam',.3,.4,1.0,1.08,-10,.8),
F(W('sizin aklınızda',1,B)-.6,'monaco',.35,.25,1.12,1.24,-6,1.3)]
S.sort(key=lambda x:x['a'])
for i,s in enumerate(S):s['b']=round((S[i+1]['a']+S[i+1]['g']) if i+1<len(S) else D+1,3);s['a']=round(s['a'],3)
import glob
print([(x['ad'],round(x['a'],1),x['hiz']) for x in S if x['tur']=='klip'])
for s in S:
    if s['tur']=='klip':
        n=len(glob.glob(R+f"public/uzun/{s['ad']}_*.jpg"));s['n']=n;ih=s['ilk']+(s['b']-s['a'])*30*s['hiz']
        if ih>n+2:print('klip bitiyor',s['ad'],round(s['a'],1),round(ih),n)
    if s['b']-s['a']>6.4:print('uzun plan',s['ad'],round(s['a'],1),round(s['b']-s['a'],1))
E=[(W('ilki')+.3,'23 Nisan 2008','Camp Nou'),(W("roma'da"),'27 Mayıs 2009','Roma'),(W('o yaz')+.2,'2009','Madrid'),(W('iki bin on bir'),'20 Nisan 2011','Valencia'),(W('bir hafta'),'27 Nisan 2011','Madrid'),(W('iki bin on ikide'),'2012','Camp Nou'),(W('nisan',2),'23 Nisan 2017','Madrid'),(W('dört ay'),'13 Ağustos 2017','Camp Nou'),(W('son maç'),'8 Aralık 2020','Camp Nou'),(W('messi on altı'),'Messi 16, Ronaldo 11','9 beraberlik'),(W('goller ise')+.4,'22 - 21','Goller'),(W('2019\'da bir')+.3,'Ağustos 2019','Monaco')]
X=r'''// Ronaldo-Messi uzun video (16:9): tam ekran görüntü, az yazı
import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";
import OLCU from "./uzun_olcu.json";
const EXT = "U+0100-02BA", LAT = "U+0000-00FF,U+2000-206F,U+20AC";
loadFont({ family: "Genis", url: staticFile("uzun/genis-latin.ttf"), unicodeRange: LAT }); loadFont({ family: "Genis", url: staticFile("uzun/genis-latin-ext.ttf"), unicodeRange: EXT });
const FPS = 30, SURE = @@D@@, SON = @@SON@@, W = 1920, H = 1080, LIME = "#C8FF00";
type P = { a: number; b: number; ad: string; tur: string; g: number; z0: number; z1: number; ox?: number; oy?: number; dx?: number; ilk?: number; hiz?: number; n?: number };
const S: P[] = @@S@@;
const E: [number, string, string][] = @@E@@;
const KAT = new Set(@@KAT@@);
const u01 = (t: number, a: number, b: number, e: (n: number) => number = (x) => x) => interpolate(t, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const yum = Easing.bezier(0.45, 0, 0.55, 1), rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const Foto: React.FC<{ p: P; t: number }> = ({ p, t }) => {
  const [w, h] = (OLCU as unknown as Record<string, [number, number]>)[p.ad], u = u01(t, p.a, p.b), k = Math.max(W / w, H / h) * 1.03, kat = KAT.has(p.ad);
  const st = (m: number, d: number): React.CSSProperties => { const s = k * m, bw = w * s, bh = h * s; return { position: "absolute", left: 0, top: 0, width: w, height: h, maxWidth: "none", transformOrigin: "0 0", transform: `translate(${-(bw - W) * (p.ox ?? 0.5) + d * (u - 0.5)}px, ${-(bh - H) * (p.oy ?? 0.3)}px) scale(${s})` }; };
  const z = p.z0 + (p.z1 - p.z0) * u, dx = p.dx ?? 0;
  return <><Img src={staticFile(`uzun/${p.ad}.jpg`)} style={{ ...st(kat ? p.z0 + (p.z1 - p.z0) * u * 0.45 : z, dx * (kat ? 0.4 : 1)), filter: kat ? "brightness(.84) blur(2.5px)" : undefined }} />{kat && <Img src={staticFile(`uzun/${p.ad}_k.png`)} style={st(z, dx * 1.6)} />}</>;
};
const Klip: React.FC<{ p: P; t: number }> = ({ p, t }) => { const i = Math.max(0, Math.min((p.n ?? 1) - 1, Math.floor((p.ilk ?? 0) + (t - p.a) * 30 * (p.hiz ?? 1) + 1e-3))); return <Img src={staticFile(`uzun/${p.ad}_${String(i).padStart(3, "0")}.jpg`)} style={{ width: W, height: H, transform: `scale(${1.005 + 0.03 * u01(t, p.a, p.b)})` }} />; };
export const Uzun: React.FC<{ ses?: boolean }> = ({ ses = false }) => {
  const f = useCurrentFrame(), t = f / FPS, kara = Math.max(1 - u01(t, 0, 1.3, yum), u01(t, SON + 1.6, SON + 4.2, yum));
  return <AbsoluteFill style={{ background: "#040906", overflow: "hidden" }}>
    {S.filter((p) => t >= p.a && t < p.b).map((p, i) => <AbsoluteFill key={p.a} style={{ opacity: p.g ? u01(t, p.a, p.a + p.g, yum) : 1, overflow: "hidden" }}>{p.tur === "foto" ? <Foto p={p} t={t} /> : <Klip p={p} t={t} />}</AbsoluteFill>)}
    <AbsoluteFill style={{ background: "#0e6a34", mixBlendMode: "soft-light", opacity: 0.3 }} /><AbsoluteFill style={{ background: "radial-gradient(ellipse 85% 85% at 50% 46%, transparent 52%, rgba(2,8,4,.55) 100%)" }} />
    <div style={{ position: "absolute", inset: -256, backgroundImage: `url(${staticFile("uzun/gren.png")})`, backgroundPosition: `${Math.floor(rnd(f) * 512)}px ${Math.floor(rnd(f + 99) * 512)}px`, mixBlendMode: "overlay", opacity: 0.12 }} />
    {E.map(([a, x, y]) => { const p = u01(t, a, a + 0.7, Easing.bezier(0.16, 1, 0.3, 1)), q = 1 - u01(t, a + 2.9, a + 3.4); if (t < a || q <= 0) return null; return <React.Fragment key={a}><div style={{ position: "absolute", left: 0, bottom: 0, width: 900, height: 320, background: "radial-gradient(ellipse 90% 90% at 12% 100%, rgba(2,8,4,.6), transparent 72%)", opacity: p * q }} /><div style={{ position: "absolute", left: 96, bottom: 92, opacity: q, fontFamily: "Genis", color: "white" }}><div style={{ width: 56 * p, height: 4, background: LIME, marginBottom: 18 }} /><div style={{ fontSize: 32, letterSpacing: ".02em", opacity: p, transform: `translateY(${(1 - p) * 10}px)` }}>{x}</div><div style={{ fontSize: 22, letterSpacing: ".03em", marginTop: 8, color: "rgba(255,255,255,.72)", opacity: p }}>{y}</div></div></React.Fragment>; })}
    <AbsoluteFill style={{ background: "black", opacity: kara }} />
    <Img src={staticFile("logo.png")} style={{ position: "absolute", top: 56, right: 72, width: 62, opacity: 0.8 * (1 - kara) }} />
    {ses && <Audio src={staticFile("uzun/miks.wav")} />}
  </AbsoluteFill>;
};
export const UzunComposition = () => <Composition id="Uzun" component={Uzun} durationInFrames={Math.round(SURE * FPS)} fps={FPS} width={W} height={H} defaultProps={{ ses: false }} />;
'''
kat=[a for a in json.load(open(R+'src/uzun_olcu.json')) if glob.glob(R+f'public/uzun/{a}_k.png')]
for k,x in dict(D=round(D,2),SON=round(SON,2),S=json.dumps(S,ensure_ascii=False),E=json.dumps([[round(a,2),b,c] for a,b,c in E],ensure_ascii=False),KAT=json.dumps(kat)).items():X=X.replace('@@'+k+'@@',str(x))
open(R+'src/Uzun.tsx','w').write(X)
rd=lambda p:open(R+p).read()
open(R+'src/uzun_index.ts','w').write(rd('src/otuz_index.ts').replace('Otuz','Uzun'))
for n in('onizle','render'):open(R+f'araclar/uzun_{n}.mjs','w').write(rd(f'araclar/otuz_{n}.mjs').replace('otuz_index','uzun_index').replace("'Otuz'","'Uzun'").replace('otuz_goruntu','uzun_goruntu').replace('t*60','t*30').replace('scale:.3','scale:.21').replace('-tile 8x','-tile 6x'))
print(len(S),'plan',D);json.dump([[s['a'],s['b'],s['ad']] for s in S],open('/home/claude/w/uzun_plan.json','w'))
