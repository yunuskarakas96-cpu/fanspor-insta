import sys;sys.path.insert(0,'/home/claude/w');from uret import uret
S='''
// gün sayacı: karanlıkta bekleyen adam, saat gibi dönen halka
const Sayac: React.FC = () => {
  const t = useT(), p = ip(t, 0, 1.25, 0.12, 1, E.yum), v = Math.round(756 * p), i = ip(t, 1.95, 2.3, 0, 1), c = ip(t, 7.1, 7.42, 0, 1, E.in);
  return (<AbsoluteFill style={{ background: "#020308" }}><div style={{ position: "absolute", inset: 0, transform: `scale(${1 + c * 1.4})`, transformOrigin: "50% 40%" }}>
    <Fon s="bg_gece" k={1.15 + t * 0.012} f="brightness(.8)" /><Duman y={300} o={0.28} renk="#B9C6E8" hiz={70} />
    <svg width={1000} height={1000} viewBox="0 0 100 100" style={{ position: "absolute", left: 40, top: 130, transform: `rotate(${-90}deg)`, opacity: 0.95 }}>{Array.from({ length: 60 }, (_, k) => <line key={k} x1={88} y1={50} x2={k % 5 ? 92 : 95} y2={50} stroke={k / 60 < (t < 1.4 ? (p * 4) % 1 : 1) ? KIRMIZI : "rgba(255,255,255,.22)"} strokeWidth={k % 5 ? 0.8 : 1.4} strokeLinecap="round" transform={`rotate(${k * 6} 50 50)`} />)}</svg>
    <Kat s="sevinc" ax={560} ay={0} x={540} y={840 - t * 5} k={0.84 + t * 0.006} f={`brightness(${0.02 + 0.62 * i}) saturate(${0.25 + 0.3 * i}) drop-shadow(0 0 3px rgba(255,90,90,.8)) drop-shadow(0 0 30px rgba(227,10,23,.55))`} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.5) 0%, rgba(5,7,13,0) 30%, rgba(5,7,13,.1) 50%, rgba(5,7,13,.9) 78%, rgba(5,7,13,1) 90%)" />
    <Yaz x={540} y={455} b={410} style={{ textShadow: "0 0 80px rgba(227,10,23,.75), 0 14px 50px #000", transform: `translate(-50%,-50%) scale(${1 + 0.1 * Math.exp(-Math.max(0, t - 1.25) * 7) * (t > 1.25 ? 1 : 0)})` }}>{v}</Yaz>
    {t > 1.26 && <Cak t={t} a={1.28} x={540} y={735} b={150} renk={KIRMIZI}>GÜN</Cak>}
    {t > 1.98 && <Cak t={t} a={2.02} x={540} y={1290} b={220}>RASHFORD</Cak>}
    <Yuksel t={t} a={4.95} x={540} y={1475} b={128} renk={ALTIN}>GOL İÇİN BEKLEDİ</Yuksel>
  </div></AbsoluteFill>);
};
const Son: React.FC = () => {
  const t = useT(), u = t - 7.4, sb = ip(t, 9.0, 11.2, 0, 1, E.lin), y = yay(t, 9.05, 14, 0.65), c = ip(t, 11.3, 11.6, 0, 1, E.in);
  return (<AbsoluteFill style={{ filter: `saturate(${1 - sb * 0.9})` }}><div style={{ position: "absolute", inset: 0, overflow: "hidden", background: ZEMIN, transform: `translateY(${c * 1920}px)` }}>
    <Fon s="bg_ot" k={1.15 + u * 0.015} f="brightness(1.2)" /><Duman y={400} o={0.2} renk="#FF9A9A" hiz={90} />
    <Kat s="everton" ax={420} ay={0} x={600} y={330 - u * 7} k={0.92 + u * 0.01} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.6) 0%, rgba(5,7,13,0) 24%, rgba(5,7,13,0) 50%, rgba(5,7,13,.6) 70%, rgba(5,7,13,1) 88%)" />
    <Yuksel t={t} a={7.5} x={585} y={180} b={160}>SON GOLÜ</Yuksel>
    {y > 0 && <div style={{ position: "absolute", left: 90, top: 1010, width: 460, height: 500, transform: `translateY(${(1 - Math.min(1, y)) * 900}px) rotate(-5deg)`, background: "#F7F3EA", borderRadius: 34, overflow: "hidden", boxShadow: "0 40px 90px rgba(0,0,0,.65)" }}><div style={{ height: 120, background: KIRMIZI, fontFamily: "Anton", fontSize: 82, lineHeight: "116px", textAlign: "center", color: "white" }}>ARALIK</div><Yaz x={230} y={265} b={290} renk="#14161D">1</Yaz><Yaz x={230} y={445} b={86} renk="#8A8577">2024</Yaz></div>}
  </div></AbsoluteFill>);
};
// kapının önü: iki kiralık durak
const Kira: React.FC = () => {
  const t = useT(), g = ip(t, 13.3, 13.65, 0, 1, E.io), b = ip(t, 14.7, 15.05, 0, 1, E.io), kp = ip(t, 12.1, 12.75, 0, 1, E.io), l1 = yay(t, 13.75, 15, 0.6), l2 = yay(t, 15.1, 15, 0.6);
  return (<AbsoluteFill style={{ background: ZEMIN }}>
    <div style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg,#2A0A0E,#0A0406)" }}>
      <div style={{ position: "absolute", left: 260, top: 350, width: 560, height: 1060, background: "#1A0507", border: "18px solid #6E1019", boxSizing: "border-box" }}><div style={{ position: "absolute", inset: 0, background: "radial-gradient(ellipse at 50% 60%, rgba(255,210,150,.75), rgba(255,150,80,.12) 70%)" }} /></div>
      <div style={{ position: "absolute", left: 278, top: 368, width: 524, height: 1024, perspective: 1800 }}><div style={{ position: "absolute", inset: 0, background: "linear-gradient(120deg,#B3141F,#7C0B14)", transformOrigin: "0 50%", transform: `rotateY(${-(1 - kp) * 105}deg)`, boxShadow: "inset 0 0 0 14px #8F0E19" }}><Logo ad="manchester-united" x={262} y={360} h={300} /><div style={{ position: "absolute", right: 44, top: 540, width: 34, height: 110, borderRadius: 20, background: "#E7C56A" }} /></div></div>
      <Yuksel t={t} a={11.95} x={615} y={190} b={128}>KAPI KAPANDI</Yuksel><Golge g="linear-gradient(180deg, transparent 74%, rgba(5,7,13,.96) 90%)" /></div>
    {g > 0 && <div style={{ position: "absolute", inset: 0, clipPath: `polygon(${100 - g * 135}% 0, 100% 0, 100% 100%, ${135 - g * 135}% 100%)`, background: ZEMIN }}><div style={{ position: "absolute", inset: 0, background: "linear-gradient(160deg,#7A1236,#2A0714 65%)" }} /><Duman y={400} o={0.25} renk="#95BFE5" hiz={100} />{l1 > 0 && <Logo ad="aston-villa" x={820} y={430} h={430 * l1} />}<Kat s="villa" ax={600} ay={0} x={470} y={440} k={0.9 + (t - 13.3) * 0.02} /><Golge /><Cak t={t} a={13.5} x={540} y={1360} b={188}>ASTON VILLA</Cak><Yuksel t={t} a={13.7} x={585} y={165} b={92} aile="Barlow">1. KİRALIK</Yuksel></div>}
    {b > 0 && <div style={{ position: "absolute", inset: 0, clipPath: `polygon(${100 - b * 135}% 0, 100% 0, 100% 100%, ${135 - b * 135}% 100%)`, background: ZEMIN }}><div style={{ position: "absolute", inset: 0, background: "linear-gradient(160deg,#0B2C6E 45%,#8A0F3C)" }} /><Duman y={400} o={0.25} renk="#FFB37A" hiz={100} />{l2 > 0 && <Logo ad="barcelona" x={800} y={420} h={420 * l2} />}<Kat s="barca" ax={560} ay={0} x={570} y={490} k={0.9 + (t - 14.7) * 0.02} /><Golge /><Cak t={t} a={14.96} x={540} y={1360} b={206}>BARCELONA</Cak><Yuksel t={t} a={15.1} x={585} y={165} b={92} aile="Barlow">2. KİRALIK</Yuksel></div>}
  </AbsoluteFill>);
};
// defter kapanır, sonra ışıklar yanar
const ISIK = 18.6;
const Donus: React.FC = () => {
  const t = useT(), u = t - 16.4, kap = ip(t, 17.1, 17.75, 0, 1, E.io), i = ip(t, ISIK, ISIK + 0.09, 0, 1, E.lin) * (t > ISIK + 0.13 && t < ISIK + 0.19 ? 0.35 : 1), p = ip(t, ISIK, 21.2, 0, 1, E.lin), g = t > 20.24;
  return (<AbsoluteFill style={{ background: "#020308" }}>
    {t < ISIK ? <><AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, #2A2F3D, #05070D 70%)" }} /><Yuksel t={t} a={16.5} x={612} y={200} b={118}>HERKES DEDİ Kİ</Yuksel>
      <div style={{ position: "absolute", left: 540, top: 470, width: 440, height: 640, background: "#EFE8D8", borderRadius: "0 20px 20px 0", boxShadow: "0 40px 90px rgba(0,0,0,.6)", transform: `translateX(${-kap * 220}px)` }}>{Array.from({ length: 9 }, (_, k) => <div key={k} style={{ position: "absolute", left: 50, right: 40, top: 70 + k * 60, height: 5, background: "#CFC6B2" }} />)}</div>
      <div style={{ position: "absolute", left: 540, top: 470, width: 440, height: 640, perspective: 1900, transform: `translateX(${-kap * 220}px)` }}><div style={{ position: "absolute", inset: 0, transformOrigin: "0 50%", transform: `rotateY(${-(1 - kap) * 180}deg)`, background: kap > 0.5 ? "linear-gradient(135deg,#B3141F,#6B0A12)" : "#E4DCC9", borderRadius: "0 20px 20px 0" }}>{kap > 0.5 && <><Yaz x={220} y={250} b={92}>RASHFORD</Yaz><Yaz x={220} y={360} b={62} aile="Barlow" renk={ALTIN}>DOSYASI</Yaz></>}</div></div>
      <Damga t={t} a={17.6} x={540} y={1300} b={190}>KAPANDI</Damga>
      <AbsoluteFill style={{ background: "#020308", opacity: ip(t, 18.35, 18.56, 0, 1, E.lin) }} /></>
      : <><Fon s="bg_gece" k={1.12 + u * 0.012} f={`brightness(${0.3 + 1.2 * i})`} /><Duman y={300} o={0.3} renk="#FF8A8A" hiz={100} />
      <Kat s="sevinc" ax={560} ay={0} x={540} y={(g ? 330 : 420) - p * 26} k={(g ? 1.02 : 0.96) + p * 0.05} f={`brightness(${1.12 * i})`} />
      <Golge g="linear-gradient(180deg, rgba(5,7,13,.6) 0%, rgba(5,7,13,0) 24%, rgba(5,7,13,0) 50%, rgba(5,7,13,.8) 74%, rgba(5,7,13,1) 90%)" />
      {t < 20.24 && <Cak t={t} a={18.66} x={540} y={1330} b={216}>GERİ DÖNDÜ</Cak>}<Yuksel t={t} a={19.6} x={585} y={165} b={110} aile="Barlow">27 ARALIK 2026</Yuksel>
      {g && <Cak t={t} a={20.28} x={540} y={1330} b={360} renk={ALTIN} r={-3} golge="0 0 90px rgba(255,170,40,.6), 0 16px 50px rgba(0,0,0,.9)">GOOOL</Cak>}</>}
  </AbsoluteFill>);
};
// puan tablosu: son sıradan 17.'liğe, kırmızı çizginin üstüne
const Tablo: React.FC = () => {
  const t = useT(), u = t - 21.15, c = ip(t, 23.0, 23.95, 0, 1, E.io), RH = 200, Y = (r: number) => 420 + (r - 16) * RH, r = 20 - 3 * c, dn = ip(t, 27.3, 27.6, 0, 1);
  return (<AbsoluteFill style={{ background: ZEMIN }}><Fon s="bg_ot" k={1.2 + u * 0.01} f="brightness(.45)" /><Duman y={400} o={0.18} renk="#FF8A8A" hiz={80} />
    <Yuksel t={t} a={21.3} x={612} y={150} b={106}>PREMIER LEAGUE</Yuksel><Yuksel t={t} a={21.45} x={540} y={270} b={72} aile="Barlow" renk={ALTIN}>27 ARALIK</Yuksel>
    <div style={{ position: "absolute", left: 0, top: Y(17) + 104, width: W, height: 1500 - Y(17) - 104, background: `rgba(227,10,23,${0.16 + dn * 0.16})` }} />
    {[16, 17, 18, 19, 20].map((k) => { const kay = k >= 17 ? Math.min(1, Math.max(0, k - r + (k === 20 ? 0 : 1))) : 0, yy = k === 16 ? Y(16) : k === 20 ? -999 : Y(k) + kay * RH; return yy < 0 ? null : <div key={k} style={{ position: "absolute", left: 220, top: yy - 82, width: 790, height: 164, borderRadius: 26, background: "rgba(255,255,255,.08)" }}><div style={{ position: "absolute", left: 40, top: 42, width: 80, height: 80, borderRadius: 99, background: "rgba(255,255,255,.14)" }} /><div style={{ position: "absolute", left: 160, top: 64, width: 380, height: 34, borderRadius: 20, background: "rgba(255,255,255,.12)" }} /></div>; })}
    {[16, 17, 18, 19, 20].map((k) => <Yaz key={k} x={125} y={Y(k)} b={92} renk={k > 17 ? "#FF6A74" : "white"}>{k}</Yaz>)}
    <div style={{ position: "absolute", left: 40, right: 40, top: Y(17) + 96, height: 9, borderRadius: 9, background: KIRMIZI, boxShadow: "0 0 30px rgba(227,10,23,.9)" }} /><Yaz x={860} y={Y(20) + 145} b={64} aile="Barlow" renk="#FF6A74">DÜŞME HATTI</Yaz>
    <div style={{ position: "absolute", left: 200, top: Y(r) - 96, width: 830, height: 192, borderRadius: 30, background: "linear-gradient(90deg,#C8101E,#7A0912)", boxShadow: "0 30px 70px rgba(0,0,0,.7), 0 0 50px rgba(227,10,23,.5)", transform: `scale(${1 + 0.06 * Math.sin(Math.PI * c)})` }}><Logo ad="manchester-united" x={105} y={96} h={158} /><Yaz x={510} y={98} b={92}>MANCHESTER UTD</Yaz></div>
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.2) 0%, rgba(5,7,13,0) 14%, rgba(5,7,13,0) 76%, rgba(5,7,13,.95) 88%)" />
    {t > 25.1 && t < 28.95 && <Damga t={t} a={25.44} x={560} y={Y(18) + 100} b={122} r={-5}>YANLIŞ DUYMADIN</Damga>}
  </AbsoluteFill>);
};
const Final: React.FC = () => {
  const t = useT(), u = t - 28.85, g = ip(t, 28.85, 29.2, 0, 1), son = ip(t, 30.75, 31.07, 0, 1, E.io), metin = "Bence ", tus = Math.floor(Math.max(0, (t - 31.15) / 0.06)), imlec = Math.floor(t * 2.6) % 2 === 0;
  return (<><AbsoluteFill style={{ background: ZEMIN, overflow: "hidden", clipPath: `polygon(0 0, ${g * 135}% 0, ${g * 135 - 35}% 100%, 0 100%)` }}><Fon s="bg_ot" k={1.2 + u * 0.015} f="brightness(1.1)" /><Duman y={400} o={0.25} renk="#FF8A8A" hiz={70} />
    <Logo ad="manchester-united" x={540} y={1000} h={880} o={0.5} f="brightness(.6)" />
    <Kat s="sevinc" ax={560} ay={0} x={540} y={600 - u * 8} k={0.92 + u * 0.014} />
    <Golge g="linear-gradient(180deg, rgba(5,7,13,.82) 0%, rgba(5,7,13,.4) 26%, rgba(5,7,13,0) 40%, rgba(5,7,13,0) 58%, rgba(5,7,13,1) 88%)" />
    <Yuksel t={t} a={29.28} x={590} y={160} b={134}>RASHFORD</Yuksel><Yuksel t={t} a={29.68} x={540} y={325} b={148} renk={ALTIN}>UNITED'DA</Yuksel>{t > 30.0 && <Cak t={t} a={30.04} x={540} y={510} b={196}>KALMALI MI?</Cak>}
  </AbsoluteFill>
%%KUTU%%  </>);
};

'''
B='''      <Cevir a={0} b={7.42}><Sayac /></Cevir><Cevir a={11.3} b={16.42}><Kira /></Cevir><Cevir a={7.4} b={11.62}><Son /></Cevir>
      <Cevir a={16.4} b={21.17}><Donus /></Cevir><Cevir a={21.15} b={29.25}><Tablo /></Cevir><Cevir a={28.85} b={99}><Final /></Cevir>
'''
uret('Rashford','rashford','rashford-756',32.0,30.78,'[[1.28, 15], [18.6, 14], [20.3, 22]]',S,B,'.replace("ASTON VİLLA\'YA", "ASTON VILLA\'YA").replace("VİLLA", "VILLA").replace("UNİTED", "UNITED")')
