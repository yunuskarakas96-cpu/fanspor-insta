"""Ali Dia anlatım kesimi v2: yalnızca gerçek sessizlikten keser; bas/son kelimeye dokunmaz, her kesimin çevresini yazdırır."""
import wave,numpy as np,json,sys
sr=44100;KAY=sys.argv[1] if len(sys.argv)>1 else '/tmp/k2/b.wav'
def oku(p):
    w=wave.open(p);return np.frombuffer(w.readframes(10**9),np.int16)/32768.
ham=oku('/tmp/k2/b.wav');x=oku(KAY)
def L(t):return 10*np.log10((ham[int(t*sr):int((t+.01)*sr)]**2).mean()+1e-12)
# (sessizlik icindeki yaklasik bas, son, sonraki bosluk, metin)  sinirlar asagida gercek ses basina/sonuna cekilir
S=[(8.30,11.90,.12,"CIK"),(5.75,8.05,.34,"Premier Lig'le uzaktan yakından ilgisi yok."),(12.2,13.85,.16,"Sene 1996."),
(14.0,15.95,.10,"Southampton'ın başında Graeme Souness var."),(15.95,20.75,.30,"Hani şu Galatasaray'dayken Kadıköy'de sahanın ortasına bayrak diken adam var ya, bu."),
(30.2,31.93,.12,"Bir gün kulübün telefonu çalıyor."),(31.93,33.6,.14,"Arayan diyor ki, ben George Weah."),(33.6,35.9,.16,"Weah da o dönem dünyanın en iyi futbolcusu."),
(35.9,39.75,.22,"Diyor ki, benim bir kuzenim var, Ali Dia. Bir bakın bu çocuğa."),(43.38,46.38,.22,"Dünyanın en iyi futbolcusu arıyor. Yok diyecek haliniz yok."),
(46.38,48.1,.12,"Adama bir aylık sözleşme veriyorlar."),(48.1,51.92,.14,"Önce yedeklerde bir maçta deneyecekler. O da yağmur yüzünden iptal oluyor."),(51.92,53.6,.34,"Yani adamı daha maçta gören yok."),
(60.0,62.52,.14,"Sonra Leeds maçı geliyor."),(62.52,65.53,.18,"Daha 32. dakikada takımın bir tane yıldızı var, Le Tissier."),(65.53,66.55,.30,"Sakatlanıyor."),
(66.6,69.1,.80,"Souness kulübeye bakıyor. Bakıyor."),(69.1,70.8,.30,"Ve Ali Dia'yı oyuna alıyor."),(70.8,76.2,.30,"Le Tissier sonradan ne diyor biliyor musunuz? Ben onu ödül kazanmış da bizimle antrenmana çıkmış biri sandım."),
(82.5,86.2,.30,"Oyuna sonradan giren adam 85. dakikada geri çıkarılıyor."),(89.85,92.1,.18,"Telefondaki adam mı? Weah değilmiş."),(96.96,99.2,.30,"Kim olduğunu hala bugün bile bilen yok."),(104.25,106.5,.0,"Adam Premier Lig'de sahaya çıkmış yani.")]
def sinir(a,b,e=-60):
    t=np.arange(a,b,.01);d=np.array([L(q) for q in t]);k=np.flatnonzero(d>e)
    # tek tuk tiklama/nefes degil: 3+ kare suren ses
    g=[];s=p=k[0]
    for q in k[1:]:
        if q-p>6:g.append((s,p));s=q
        p=q
    g.append((s,p));return [(round(t[i],2),round(t[j]+.01,2),round(d[i:j+1].max())) for i,j in g]
if __name__=='__main__':
    for a,b,g,t in S:print(t[:26].ljust(27),sinir(a,b))
