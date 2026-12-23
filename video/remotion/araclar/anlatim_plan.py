import sys,re,json;sys.path.insert(0,'/tmp/claude-0/duello');from metin import B
P='/home/claude/fanspor-insta/video/projeler/duello-uzun/anlatim/';import os;os.makedirs(P,exist_ok=True)
B={k:list(v) for k,v in B.items()}
B[0]=[(x,0) for x in ["23 Nisan 2008. Barcelona.","Nou Camp'ta iki genç adam ilk kez karşı karşıya geliyor.","Biri yirmi üç yaşında.","Öteki yirmi.","Maçın hemen başında, penaltı. Topun başında Ronaldo var...","Kaçırıyor.","Maç sıfır sıfır bitiyor.","O geceden geriye bir gol bile kalmıyor.","Dokuz yıl sonra.","Yine 23 Nisan.","Bu kez Madrid.","İlk yarıda bir dirsek.","{Marselo'nun|Marcelo'nun} dirseği, Messi'nin ağzını kan içinde bırakıyor.","Oyundan çıkmıyor...","Dişlerinin arasına bir parça peçete sıkıştırıyor.","Ve oynamaya devam ediyor.","Uzatma dakikaları.","Messi, Ronaldo'nun evinde golü atıyor.","Formasını çıkarıyor.","Ve bütün stada adını gösteriyor.","Bu iki gecenin arasında, bir düello var.","Sonunda ikisini de aynı ülke durduracak.","Her şeyin başladığı ülke.","Bu, Ronaldo ile Messi'nin hikâyesi."]]
B[2]=[("Kafa ve gol." if x=="Kafa. Ve gol." else x,g) for x,g in B[2]]
B[8]=[("On iki yıl önce başladıkları yerdeler. O dönemde {korona|corona} salgınından ötürü tribünler kapalıydı. Onların resmî maçta yan yana geldiği son sahneyi, canlı canlı hiçbir taraftar görmedi." if x.startswith("On iki yıl önce başlad") else x,g) for x,g in B[8]]
for _b in B:B[_b]=[(x.replace("Altın Top'u","Ballon d'Or'u").replace("Altın Top'ta","Ballon d'Or'da").replace("Altın Top","Ballon d'Or"),g) for x,g in B[_b]]
for _b in B:B[_b]=[(re.sub(r'(Messi)(\|?[^ ,]*),(\})?',r'\1\2\3',x) if x.count('Messi,') else x,g) for x,g in B[_b]]
T=re.compile(r"\{([^|}]*)\|([^}]*)\}")
def ekran(x):
    x=re.sub(r"\{([^|}]*)\|([^}]*)\}",r"\2",x);return x.replace("Barselona","Barcelona")
def oku(x):
    x=ekran(x)
    for a,b in [("Ballon d'Or","Balon dor"),("Messi","Messi"),("Nou Camp","No-u Kamp"),("Barcelona","Barselona"),("Manchester United","Mençıstır Yunaytıd"),("Madeira","Madeyra"),("Rosario","Rosaryo"),("Rexach","Reşak"),("Bernabéu","Bernabeu"),("Marcelo","Marselo"),("Copa América","Kopa Amerika"),("corona","korona")]:x=x.replace(a,b)
    return x
if __name__=='__main__':
    json.dump({"ses_ayar":{"stability":.55,"speed":.9},"parcalar":[{"id":f"b{b:02d}"+("y" if b in(2,4,10) else ""),"metin":"\n\n".join(oku(x) for x,_ in B[b]),"adet":2,"satirlar":[ekran(x) for x,_ in B[b]],**({"ses_ayar":{"speed":.88}} if b==0 else {})} for b in range(11)]},open(P+'plan.json','w'),ensure_ascii=False,indent=1)
    print(sum(len(oku(x)) for l in B.values() for x,_ in l))
