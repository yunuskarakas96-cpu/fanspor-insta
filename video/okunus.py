"""Seslendirmeye giden metni Türkçe okunuşa göre düzeltir (altyazı ve ekran yazısı değişmez).
1) Kesme işareti kalkar, ek kelimeye bağlanır: New York'un -> New Yorkun, Messi'nin -> Messinin
2) Ünsüz yumuşaması: Aralık'ında / aralıkında -> Aralığında, Burak'ın -> Burağın, Mehmet'in -> Mehmedin
3) Yabancı adların okunuşu. Rakam kalırsa uyarır (sayılar yazıyla yazılmalı)."""
import re
KES = "['’ʼ‘]"
AD = {"Camp Nou'da": "Nou Kampta", "Nou Camp'ta": "Nou Kampta", "Maracanã": "Marakana", "Mbappé": "Embape", "Mbappe": "Embape", "Haaland": "Haland", "Gonçalo": "Gonsalo", "Ancelotti": "Ançelotti",
      "Jorge Jesus": "Jorj Jezus", "Camp Nou": "Nou Kamp", "Nou Camp": "Nou Kamp", "Barcelona": "Barselona", "Copa America": "Kopa Amerika",
      "hat-trick": "hetrik", "UNICEF": "Yunisef", "FIFA": "Fifa", "Manchester United": "Mençıstır Yunaytıd"}
YUM = {"k": "ğ", "t": "d", "p": "b", "ç": "c"}
# özel adlar: yazıda değişmez, konuşmada yumuşar
OZEL = "Aralık Ocak Burak Tarık Işık Barış_ Zonguldak Karabük Uşak  Çanak Gökçek Şimşek Yıldırak Mehmet Ahmet Murat_ Recep Galip Yakup Turgut Halit Tokat_ Çelik Bıçak Toprak Kabak Örnek Sarıyek Kuyucuk Çubuk Yazık Karalük".split()
OZEL = [o for o in OZEL if not o.endswith("_")]
# cins adlar: kesme olmadan yanlış yazılırsa da düzelt (aralıkında, ocakında)
CINS = "aralık ocak çocuk ayak top_ kulak konuk ortaklık başarısızlık şampiyonluk hakemlik kaptanlık futbolculuk gençlik yıllık maçlık sıcak bıçak uzak küçük büyük yemek kitap sonuç kazanç".split()
CINS = [c for c in CINS if not c.endswith("_")]
UN = "aeıioöuüAEIİOÖUÜ"

def duzelt(m):
    for a, b in sorted(AD.items(), key=lambda x: -len(x[0])): m = m.replace(a, b)
    for o in OZEL: m = re.sub(rf"\b{o}{KES}(?=[{UN}])", o[:-1] + YUM[o[-1]], m)
    for c in CINS:
        for w in (c, c[0].replace("i", "İ").upper() + c[1:]): m = re.sub(rf"\b{w}{KES}?(?=[{UN}])", w[:-1] + YUM[w[-1]], m)
    return re.sub(rf"(?<=\w){KES}(?=\w)", "", m)

def denetle(m):
    s = [f"rakam: {x}" for x in re.findall(r"\S*\d\S*", re.sub(r"\[[^\]]*\]", "", m))]
    return s + [f"kesme: {x}" for x in re.findall(rf"\S*\w{KES}\w\S*", m)]

if __name__ == "__main__":
    for a, b in {"New York'un": "New Yorkun", "Aralık'ında": "Aralığında", "iki bin on beş yılının aralıkında": "iki bin on beş yılının aralığında", "Ocak'ın": "Ocağın",
                 "Burak'ı": "Burağı", "Messi'nin": "Messinin", "Aralık'ta": "Aralıkta", "Mehmet'in": "Mehmedin", "Mbappé'ye": "Embapeye", "Atletico'nun": "Atleticonun", "çocuka": "çocuğa", "Ocaklı": "Ocaklı", "Kazakistan'a": "Kazakistana", "Çelikel": "Çelikel", "Toprakaya": "Toprakaya"}.items():
        assert duzelt(a) == b, (a, duzelt(a))
    print("tamam")
