import subprocess,sys
EXE='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'
F=''.join(f"@font-face{{font-family:Ar;src:url(node_modules/@fontsource-variable/archivo/files/archivo-{s}-standard-normal.woff2);font-weight:100 900;font-stretch:62% 125%;unicode-range:{u}}}" for s,u in(('latin','U+0000-00FF,U+2000-206F,U+20AC'),('latin-ext','U+0100-02BA')))
LIME='#C8FF00'
CSS=F+'''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Ar;background:#07090b}
.a{position:absolute}.f{position:absolute;inset:0}.t{position:absolute;white-space:nowrap;text-transform:none;line-height:.86;font-weight:900;font-stretch:62%;letter-spacing:-.008em;word-spacing:.1em}
.gren{position:absolute;inset:0;opacity:.10;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2'/><feColorMatrix type='saturate' values='0'/></filter><rect width='400' height='400' filter='url(%23n)'/></svg>")}'''
# oyuncu: dosya, genişlik, sol, üst
O={'icardi':('icardi.png',1960,-440,250),'arda':('arda.png',1000,-30,225),'tahmin':('tahmin_sil.png',1240,-5,225)}
FIT='<script>document.fonts.ready.then(()=>{document.querySelectorAll("[data-w]").forEach(e=>{e.style.fontSize="100px";let k=+e.dataset.w/e.getBoundingClientRect().width*100;e.style.fontSize=Math.min(k,+(e.dataset.m||999))+"px"})})</script>'
def pl(o,extra='',dy=0,k=1.0,style=''):
    f,w,x,y=O[o];cx=540;w2=w*k;x2=cx+(x-cx)*k
    return f'<img src="{f}" class="a" style="width:{w2}px;left:{x2}px;top:{y+dy}px;{style}filter:{extra or "contrast(1.06) saturate(1.04)"}">'
def soru(o,renk,dy=0,k=1.0,koyu='#050708',rim=LIME):
    """siluet + içinde oyuncunun buzlu görüntüsü olan soru işareti"""
    f,w,x,y=O[o];w2=w*k;x2=540+(x-540)*k;top=y+dy
    m=f"url(&quot;data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920'><path d='M370 560C370 440 450 372 560 372C680 372 758 442 758 548C758 632 710 676 658 718C612 755 598 780 598 846L598 872L486 872L486 834C486 748 520 706 574 662C616 628 638 602 638 556C638 510 608 482 562 482C514 482 484 512 482 572Z' fill='black'/><circle cx='542' cy='962' r='68'/></svg>&quot;)"
    P='M370 560C370 440 450 372 560 372C680 372 758 442 758 548C758 632 710 676 658 718C612 755 598 780 598 846L598 872L486 872L486 834C486 748 520 706 574 662C616 628 638 602 638 556C638 510 608 482 562 482C514 482 484 512 482 572Z'
    sil=f'<img src="{f}" class="a" style="width:{w2}px;left:{x2}px;top:{top}px;filter:drop-shadow(0 0 1.5px {rim}) drop-shadow(0 0 22px {rim}55)">'
    ic=f'<div class="f" style="-webkit-mask-image:{m};-webkit-mask-size:1080px 1920px"><div class="f" style="background:{renk}"></div><img src="tahmin_moz.png" class="a" style="width:{w2}px;left:{x2}px;top:{top}px;filter:brightness(1.12) contrast(1.12) saturate(1.25)"></div>'
    ln=f'<svg class="f" width="1080" height="1920"><g fill="none" stroke="{rim}" stroke-width="9"><path d="{P}"/><circle cx="542" cy="962" r="68"/></g></svg>'
    return sil+ic+ln
def fs(x=64,y=150,h=118,fl=''):return f'<img src="fs.png" class="a" style="height:{h}px;left:{x}px;top:{y}px;{fl}">'
def bg(st,b,flt,pos='50% 40%'):return f'<div class="a" style="inset:-80px;background:url({st}) {pos}/cover;filter:blur({b}px) {flt}"></div>'
def logo(l,w,x,y,b,o,r=0,fl=''):return f'<img src="{l}.png" class="a" style="width:{w}px;left:{x}px;top:{y}px;opacity:{o};transform:rotate({r}deg);filter:blur({b}px) {fl}">' if l else ''
D={'icardi':('st3.jpg','galatasaray','GALATASARAY\'A','RAKİP OLUYOR?','ICARDI'),'arda':('st1.jpg','real-madrid','TÜRK FUTBOLUNDA İLK','100 MİLYON €','ARDA'),'tahmin':('st2.jpg','','3 İPUCU, 1 İSİM','TAHMİN ET','BU KİM?')}
def A(o):
    st,l,u,b,n=D[o]
    h=bg(st,13,'brightness(.62) contrast(1.15) saturate(.9)','50% 30%')+logo(l,760,470,150,9,.55,-7)
    h+='<div class="f" style="background:radial-gradient(90% 55% at 50% 42%,transparent 40%,rgba(4,7,8,.75) 100%)"></div>'
    h+=soru(o,'#1d2b12') if o=='tahmin' else pl(o)
    h+='<div class="f" style="background:linear-gradient(180deg,rgba(5,7,8,.45) 0%,transparent 16%,transparent 48%,rgba(5,7,8,.72) 66%,#050708 84%)"></div><div class="gren"></div>'
    h+=f'<div class="a" style="left:64px;right:64px;top:1150px;display:flex;flex-direction:column;gap:20px"><div style="height:62px;display:flex;align-items:center;gap:20px"><div style="width:74px;height:12px;background:{LIME}"></div><span style="font-weight:800;font-stretch:100%;font-size:42px;letter-spacing:.06em;color:#fff">{u if o!="arda" else "TÜRK FUTBOLUNDA BİR İLK"}</span></div></div>'
    h+=f'<div class="t" data-w="952" data-m="330" style="left:60px;top:1240px;color:#fff">{n if o!="arda" else "ARDA GÜLER"}</div>'
    return h,b
def html(o,s):
    st,l,u,b,n=D[o]
    if s=='A':
        n2={'arda':'ARDA GÜLER','icardi':'ICARDI','tahmin':'FUTBOLCUYU'}[o];u2={'arda':'TÜRK FUTBOLUNDA BİR İLK','icardi':"TÜRKİYE'YE DÖNÜŞ İDDİASI",'tahmin':'3 KARİYER, 3 İSİM'}[o]
        h=bg(st,12,'grayscale(1) brightness(.95) contrast(1.35)','50% 30%')+'<div class="f" style="background:#0e8a3c;mix-blend-mode:multiply"></div><div class="f" style="background:radial-gradient(60% 34% at 50% 30%,rgba(120,255,120,.28),transparent)"></div>'+logo(l,800,430,120,8,.6,-7)
        h+='<div class="f" style="background:radial-gradient(90% 55% at 50% 42%,transparent 40%,rgba(4,7,8,.7) 100%)"></div>'
        h+=soru(o,'#1d2b12') if o=='tahmin' else pl(o)
        h+='<div class="f" style="background:linear-gradient(180deg,rgba(4,9,6,.45) 0%,transparent 16%,transparent 52%,rgba(4,9,6,.72) 68%,#040906 86%)"></div><div class="gren"></div>'
        h+=f'<div class="a" style="left:60px;bottom:250px;width:960px;display:flex;flex-direction:column;align-items:flex-start;gap:40px"><div style="display:flex;align-items:center;gap:22px"><div style="width:80px;height:12px;background:{LIME}"></div><span style="font-weight:800;font-stretch:100%;font-size:44px;letter-spacing:.05em;color:#fff">{u2}</span></div><div class="t" style="position:static;color:#fff" data-w="960" data-m="270">{n2}</div><div class="t" style="position:static;color:{LIME}" data-w="960" data-m="270">{b}</div></div>'+fs()
    if s=='B':
        n2={'arda':'ARDA','icardi':'ICARDI','tahmin':'BU KİM'}[o]
        h='<div class="f" style="background:linear-gradient(180deg,#0d7a33 0%,#16a045 45%,#0a5a27 100%)"></div>'
        h+=bg(st,16,'saturate(0) contrast(1.2) brightness(1.1)','50% 30%').replace('filter:','mix-blend-mode:soft-light;opacity:.9;filter:')
        h+='<div class="f" style="background:repeating-linear-gradient(90deg,rgba(255,255,255,.055) 0 135px,rgba(0,0,0,.07) 135px 270px)"></div>'
        h+=logo(l,820,130,560,10,.32,0,'')
        h+='<div class="f" style="background:radial-gradient(70% 45% at 50% 38%,rgba(200,255,0,.38),transparent 75%)"></div>'
        h+=f'<div class="t" data-w="1010" data-m="560" style="left:35px;top:{300 if o!="tahmin" else 285}px;color:#fff;text-shadow:0 20px 60px rgba(0,50,20,.35)">{n2}</div>'
        h+=soru(o,'#0c3a1a',330,.92,rim='#ffffff') if False else (pl(o,dy=330,k=.9,extra='contrast(1.06) saturate(1.04) drop-shadow(0 30px 50px rgba(0,30,10,.55))') if o!='tahmin' else '<div class="f" style="top:215px">'+soru(o,'#123d1c',rim='#ffffff')+'</div>')
        h+='<div class="f" style="background:linear-gradient(180deg,transparent 60%,rgba(3,28,12,.85) 88%)"></div><div class="gren"></div>'
        b2={'arda':'100 MİLYON €','icardi':'RAKİP OLUYOR?','tahmin':'TAHMİN ET'}[o]
        h+=f'<div class="a" style="left:0;right:0;top:1395px;display:flex;justify-content:center"><div style="background:{LIME};padding:48px 40px 24px;transform:rotate(-3deg);box-shadow:0 24px 60px rgba(0,25,8,.5)"><div class="t" data-w="860" data-m="215" style="position:static;color:#06120a">{b2}</div></div></div>'+fs(64,140)
    if s=='C':
        n2={'arda':'ARDA GÜLER','icardi':'ICARDI','tahmin':'FUTBOLCUYU'}[o];u2={'arda':'TÜRK FUTBOLUNDA BİR İLK','icardi':"TÜRKİYE'YE DÖNÜŞ İDDİASI",'tahmin':'3 KARİYER, 3 İSİM'}[o]
        h='<div class="f" style="background:#e9ece6"></div>'+bg(st,15,'grayscale(1) brightness(1.5) contrast(.85)','50% 30%').replace('filter:','opacity:.75;filter:')
        h+='<div class="f" style="background:linear-gradient(180deg,rgba(244,246,241,.55),rgba(244,246,241,.1) 45%,rgba(244,246,241,.9) 100%)"></div>'+logo(l,840,120,170,7,.5)
        h+=(soru(o,'#dfe8d0',rim=LIME) if o=='tahmin' else pl(o,extra='contrast(1.07) saturate(1.05) drop-shadow(0 30px 45px rgba(20,30,20,.35))'))
        h+='<div class="gren"></div>'
        h+=f'<div class="a" style="left:0;right:0;top:1190px;bottom:0;background:#f5f7f2;clip-path:polygon(0 74px,100% 0,100% 100%,0 100%)"></div><div class="a" style="left:0;right:0;top:1172px;height:92px;background:{LIME};clip-path:polygon(0 74px,100% 0,100% 18px,0 92px)"></div>'
        h+=f'<div class="a" style="left:60px;top:1300px;width:960px;display:flex;flex-direction:column;align-items:flex-start;gap:34px"><span style="font-weight:800;font-stretch:100%;font-size:42px;letter-spacing:.05em;color:#0b0f0c">{u2}</span><div class="t" style="position:static;color:#0b0f0c" data-w="960" data-m="230">{n2}</div><div style="background:#0b0f0c;padding:46px 28px 18px;margin-left:-6px"><div class="t" style="position:static;color:{LIME}" data-w="905" data-m="200">{b}</div></div></div>'+fs()
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{h}{FIT}</body>'
for s in (sys.argv[1] if len(sys.argv)>1 else 'ABC'):
    for o in D:
        open(f'{s}_{o}.html','w').write(html(o,s))
        subprocess.run([EXE,'--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--force-device-scale-factor=2','--window-size=1080,1920','--virtual-time-budget=4000',f'--screenshot=/home/claude/w/kp/{s}_{o}.png',f'file:///home/claude/w/kp/{s}_{o}.html'],capture_output=True)
