BOLUMLER = {
    1: ("Bahar","Mürekkep ve Mühür"),
    2: ("Yaz", "Arz ve Hesap"),
    3: ("Güz","Kafesin Ardından"),
    4: ("Kış", "Tek Kelime"),
    5: ("İlkbahar","Hesap Günü"),


}
KISILER = {
    "sinan":"Sinan Efendi",
    "diruba":"Dilruba",
    "hamza":"Hamza Çelebi",
    "orhan":"Orhan",
}
NOTLAR = {
    "balaban_berat":"Balaban'ın beratını temize çektin.",
    "balaban_engellendi":"Bir beratın mühürlenmesini durdurdun.",
    "yusuf_ortak":"Yusuf'la ortak bir sırrın var.",
    "sinan_sayilar":"Zahire açığıını Sinan Efendi'ye gösterdin.",
    "hamza_sayilar":"Zahire açığını defterdara sordun.",
    "sessiz_sayilar":"Zahire açığını kimseye söylemedin.",
    "defter_kopyasi":"Sefer defterinin bir kopyasını çıkardın.",
    "hamza_ortaği":"Defterdarın temiz kopyasını çıkardın.",
    "riza_kusur":"Rıza'nın kendi kaleminden çıkan bir kusuru biliyorsun.",
    "mektup_okundu":"Şehzadenin mektubunu okudun",
    "orhan_cevap":"Şehzadeye imasız bir cevap yazdın.",
    "dilruba_borclu":"Haseki'nin satırını deftere işledin.",
    "dilruba_kayit":"Haseki'nin satırının bir kopyasını sakladın.",
    "liste_kopyasi":"Menzil listesinin bir kopyası sende.",
    "sinan_uyari":"Sinan Efendi sana bir isimden bahsetti.",
    "sefer_degisti":"Sefer fermanındaki menzil satırını değiştirdin.",
    "arsiv_yakildi":"Arşivi yaktın.",
    "riza_kurban":"Bir ismi menzil defterine yazdın.",

}
HIKAYE = {
    "kopya":{
        "bolum":1,
        "yer":"Katipler Odası,sabah",
        "metin":"""Sabah erken.Mangal yanıyor,cezve kaynıyor.Rıza Efendi beni çağırıyor.
        "Katip, bunu temize çek.Öğleye kadar mühür kesesinde olsun."
        Önüme bir berat koyuyor.Berat Balaban adlı bir sipahiye timar veriyor.Kağıt nemli, mühür hala sıcak.Yusuf yan masadan fısıldıyor.
        "Balaban geçen ay öldü .Beratı oğluna değil kendisine yazmışlar.Rıza Efendi yazmış."
        Rıza başını kaldırmıyor."Ne fısıldaşıyorsunuz orada?"
        """,
        "secenekler": [
            {
                "yazi":"Bir şey yok efendim. Beratı olduğu gibi temize çek.",
                "etki":{"itibar":1,"tehlike":-1},
                "bayraklar":{"balaban_berat":True},
                "sonraki":"sinan_sinav",

            },
            {
                "yazi":'Tarihi işaretle. "Ölü bir adamın adına berat yazmam."',
                "etki":{"itibar":1},
                "bayraklar":{"balaban_engellendi":True},
                "sonraki":"sinan_sinav",        
            },
            {
                "yazi":"Yusuf'la birlikte sessizce düzelt, kimseye söyleme.",
                "etki":{"sir":1,"tehlike":1},
                "bayraklar":{"yusuf_ortak":True,"balaban_engellendi":True},
                "sonraki":"sinan_sinav",
            },
        ],
    },
    "sinan_sinav":{
        "bolum":1,
        "yer":"Divan avlusu, öğle öncesi",
        "metin":"""Divan açılmadan önce avlu sessiz.Reisülküttab Sinan Efendi beni stunun yanında durduruyor.Elinde arz tomarı var,gözleri uykusuz.
        """

    },
}