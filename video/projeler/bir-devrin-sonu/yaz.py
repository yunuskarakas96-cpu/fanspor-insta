import json,os
D='duello-uzun/foto/';B='bir-devrin-sonu/foto/';C='ronaldo-messi-ucl/foto/'
sol='polygon(0 0,100% 0,86% 100%,0 100%)';sag='polygon(14% 0,100% 0,100% 100%,0 100%)'
def iki(a,b,ao,bo): # çapraz bölünmüş iki panel
    return [[a,0,0,582,1350,*ao,sol],[b,498,0,582,1350,*bo,sag]]
Z=[[581,0,499,1350]]
S=[
{"foto":iki(B+'ronaldo_2026.jpg',B+'messi_2026.jpg',(50,0,1.0),(50,0,1.0)),"cizgi":Z,"etiket":"RONALDO · MESSI","ust":"BİR DEVRİN","buyuk":"SONU","m":235,"kara":46},
{"foto":iki(D+'04-ronaldo-cocuk.jpg',D+'05b-messi-cocuk-top.jpg',(48,20,1.0),(42,10,1.0)),"cizgi":Z,"etiket":"HER ŞEY BÖYLE BAŞLADI","ust":"İKİ KÜÇÜK","buyuk":"ÇOCUK","alt":"Biri Madeira'dan, biri Rosario'dan. İkisi de evinden çok uzaklara gitti."},
{"foto":iki(D+'01-ronaldo-united-2008.jpg',D+'02-messi-2008.jpg',(45,0,1.0),(59,0,1.0)),"cizgi":Z,"etiket":"23 NİSAN 2008","ust":"İLK KEZ","buyuk":"KARŞI KARŞIYA","alt":"Ronaldo 23 yaşındaydı, Messi 20. Maç 0-0 bitti."},
{"foto":[[D+'10-ikili-mucadele-elclasico.jpg',0,0,1080,905,50,0,1.0,'','-webkit-mask-image:linear-gradient(#000 62%,transparent 98%);']],"etiket":"2008 - 2020","ust":"12 YIL","buyuk":"36 MAÇ","kara":36,"alt":"Messi 22 gol attı, Ronaldo 21."},
{"foto":[[D+'21-messi-forma-2017.jpg',0,0,1080,590,40,30,1.0,'polygon(0 0,100% 0,100% 86%,0 100%)'],[D+'22-ronaldo-forma-2017.jpg',0,500,1080,850,50,0,1.0,'polygon(0 10.6%,100% 0,100% 100%,0 100%)']],"cizgi":[[0,592,1080,506]],"etiket":"2017","ust":"AYNI YIL","buyuk":"AYNI HAREKET","kara":56,"alt":"Nisan'da Messi, Ağustos'ta Ronaldo. İkisi de rakibin stadında."},
{"foto":iki(C+'ronaldo-ucl-kupa.jpg',D+'29b-messi-kupa-dikey-2022.jpg',(50,20,1.0),(50,10,1.0)),"cizgi":Z,"etiket":"İKİSİ DE ZİRVEYİ GÖRDÜ","ust":"KUPALARA","buyuk":"DOYDULAR","alt":"Ronaldo 5 kez Şampiyonlar Ligi'ni, Messi 2022'de Dünya Kupası'nı kaldırdı."},
{"foto":iki(D+'30-ronaldo-2026-veda.jpg',D+'31c-messi-2026-kupa-arkadan.jpg',(82,10,1.0),(50,40,1.0)),"cizgi":Z,"etiket":"DÜNYA KUPASI 2026","ust":"İKİSİNİ DE AYNI","buyuk":"RAKİP DURDURDU","alt":"Ronaldo son 16'da, Messi finalde İspanya'ya 1-0 kaybetti."},
{"foto":[[C+'clasico-ikili.jpg',0,0,1080,1350,50,100,1.0]],"etiket":"NE ŞANSLIYIZ Kİ","ust":"BİZ CANLI","buyuk":"İZLEDİK","kara":47,"alt":"Sen en çok hangisini özleyeceksin? Yorumlara yaz, takipte kal: @fanspor.tr"}]
json.dump(S,open(os.path.dirname(os.path.abspath(__file__))+'/kaydirmali.json','w'),ensure_ascii=False,indent=1)
