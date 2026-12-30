import sys,json;sys.path.insert(0,'/home/claude/w');from ses_uret import ses
t=json.load(open('/home/claude/w/otuz_t.json'))
muz="parca(0,75.2,0,1.05,.02,.8)"
ef=f'''t={t!r}
def sil(x,p=.6):ekle(whoosh(.7,200,3600,.62,p*1.5,-p*1.5),x-.05,.26);ekle(metal(1560,.8),x+.35,.03,-p)
def yum(x,g=.3):ekle(boom(1.5,44,.35),x,g)
def raylar(x,n):
    for i in range(min(n,12)):ekle(tik(1500+i*70),x+.8*(i/12)**.8,.06)
yum(0,.4);yum(3.68,.4);yaz(4.03,700)
for i,k in enumerate(('ilk','roma','yaz','c12','nis','y20','tal','sen')):sil(t[k]-.35,.6 if i%2 else -.6)
for k,n in(('ilk',1),('sl',2),('bukez',6),('hafta',1),('ikis',10),('son17',12),('ay',1),('y20',3)):raylar(t[k],n)
yum(t['pen']+1.05,.35);yum(t['kac'],.4);yaz(t['mac0']+.2,520)
yum(t['kafa']+.1,.45);yaz(t['kupa'],640);yaz(t['artik'],560)
yum(t['r11'],.45);yum(t['iki'],.4);yaz(t['m22']+.1,600);yum(t['m22']+.1,.3)
yaz(t['son17'],560);yum(t['frm'],.45);yum(t['ayn'],.45)
yum(t['atti'],.5);yum(t['hem'],.4)
for k in('m16','r11k'):yaz(t[k]+.2,620)
yaz(t['gol']+.45,620);yaz(t['gol']+1.05,720);yum(t['bir']+.45,.5)
yaz(t['ben'],520);yaz(t['kaz'],600);yum(t['kaz']+.1,.35);ekle(whoosh(.4,400,3500,.5,0,0),t['yz']-.1,.2)
for i in range(7):ekle(tik(2300+(i%3)*140),t['yz']+.36+i*.08,.1)'''
trb=f"((0,.4),({t['kafa']},.4),({t['r11']},.45),({t['iki']},.45),({t['frm']},.5),({t['ayn']},.45))"
ses('ronaldo-messi-36','otuz',t['SURE'],muz,ef,trb)
