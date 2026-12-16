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
        "Bir katip üç şey yazar"diyor."Para, toprak, korku.Gerisini süs sanırlar."
        Tomarı bana uzatıyor."Padişah bu satırlardan hangisini iki kere okur,söyle bakalım."
        """,
        "metin_berat":'''" Berat mühürden geçti" diyor."Demek ölülerin de timarı olabiliyor.Bunu unutma,divanda ölüler de konuşur."''',"metin_engel":'''"Rıza'nın kalemini bozdun " diyor."İyi yaptın.Ama kimseye söyleme, hele Rıza'ya hiç."''',
        "secenekler":[
            {
                "yazi":"Zahire satırını göster.Ordu aç kalırsa her şey durur.",
                "etki":{"nufuz":1},
                "iliskiler":{"sinan":1},
                "sonraki":"zahire_evrak",
            },
            {
                "yazi":"Timar satırını göster.Toprakkimin elindeyse söz onun.",
                "etki":{"sir":1},
                "iliskiler":{"sinan":1},
                "sonraki":"zahire_evrak",

            },
        ],



    },
    "zahire_evrak":{
        "bolum":1,
        "yer":"Katipler Odası,İkindi",
        "metin":"""Öğleden sonra defterhaneden bir kitap geliyor.Yüzü kül gibi.Elinde iki kağıt var, biri diğerinin kopyası.Sayılar aynı,toplamlar farklı.
        "Zahire defteri" diyor."On iki bin kile görünüyor.Ambarlarda dokuz bin var.Defterdar Efendi bunun kimsenin gözüne sokulmasını istemezdi."
        Kağıtları masama bırakıp gidiyor.Kapı kapanınca cezve bile susuyor.
        """,
        "secenekler":[
            {
            "yazi":"Doğruca Sinan Efendi'ye götür.",
            "etki":{"sir":1},
            "iliskiler":{"sinan":1},
            "bayraklar":{"sinan_sayilar":True},
            "sonraki":"ferman_1",
            },
            {
                "yazi":"Defterdara sor,belki bir izahı vardır.",
                "etki":{"nufuz":1},
                "iliskiler":{"hamza":1},
                "bayraklar":{"hamza_sayilar":True},
                "sonraki":"ferman_1",
            },
            {
                "yazi":"Kimseye gösterme.Kağıdı aklında tut.",
                "etki":{"sir":1,"tehlike":-1},
                "bayraklar":{"sessiz_sayilar":True},
                "sonraki":"ferman_1"
            },

        ],
    },
    "ferman_1":{
        "bolum":1,
        "yer":"Mühür Odası,akşam",
        "metin":"""Akşam mühür odasına ferman yazıyorum.Zahire için kaç haneden ne kadar yazılacak, belli olmalı.Defterdar Hamza Çelebi karşımda, kalemi elinde.
        "Ordu yola çıkmadan ambarlar dolmalı" diyor, "Sen yaz , ben mühüre götürürüm."
        """,
        "secenekler": [
            {
                "yazi":"Tam tahsilat yaz.Ordu aç kalmasın.",
                "etki":{"itibar": 2, "nufuz":1,"tehlike":1},
                "iliskiler":{"hamza":1},
                "bayraklar":{"zahire_sert":True},
                "sonraki":"balaban_arz",
            },
            {
                "yazi":"Yarım tahsilat yaz,tohumluk pay köyde kalsın.",
                "etki":{"itibar":1,"nufuz" : 1},
                "iliskiler":{"sinan":1},
                "bayraklar":{"zahire_dengeli" : True},
                "sonraki":"balaban_arz",
            
            },
            {
                "yazi":"Ertele.Menzil zaten dar.",
                "etki":{"itibar":-1,"tehlike":1},
                "iliskiler":{"hamza" : -1},
                "bayraklar": {"zahire_ertelendi":True},
                "sonraki":"balaban_arz",
            
            },
        ],
        "ek_secenekler":[
            {
                "yazi":"Sayıları düzelt, ambarlar dolu görünsün",
                "etki":{"nufuz":1,"sir":1,"tehlike":2},
                "bayraklar":{"zahire_yalan":True},
                "sonraki":"balaban_arz",

            },
        ],
    },
    "balaban_arz":{
        "bolum":2,
        "yer":"Divan Kapısı,öğle",
        "metin":"""Divan kasabasında bir köylü kalabalığı var.Yaşlı bir adam elinde arz tutuyor.Balaban'ın timarından şikayet ediyorlar.and"O beratı siz yazdınız"diyor en yaşlısı."Ama Balaban ölmedi.Öldü diye yazdılar, sonra oğlu adına yeniden aldılar."
        """,
        "metin_engel": '''"Beratı durdurduğun için köylüler sana güveniyor" diyor yaşlı adam ."Ama bu iş daha bitmedi."''',
        "secenekler":[
            {
                "yazi":"Arzı Sinan Efendi'ye götür.",
                "etki":{"sir":1},
                "iliskiler":{"sinan":1},
                "bayraklar":{"arz_sinanda":True},
                "sonraki":"hamza_teklif",
            
            },
            {
                "yazi":"Defterdara götür, timar hesapları onda.",
                "etki":{"nufuz":1},
                "iliskiler":{"hamza":1},
                "bayraklar":{"arz_hamzada":True},
                "sonraki":"hamza_teklif",
            },
            {
                "yazi":"Çekmeceye koy.Sırası gelince bakarım.",
                "etki":{"sir":1,"tehlike":-1},
                "bayraklar":{"arz_bekletildi":True},
                "sonraki":"hamza_teklif",

            },
        ],
    },
    "hamza_teklif" :{
        "bolum":2,
        "yer":"Defterdar Odası,akşamüstü",
        "metin":"""Defterdar Hamza Çelebi beni odasına çağırıyor.Masada sefer defteri var. Bazı satırlar silinmiş, bazıları fazla.
        "Bu defteri temiz bir kopya olarak çıkar" diyor. "Fazlalıkları işaretleme.Sadece temiz yaz."
        Kesesini masaya koyuyor."Bu iş bitince senin de payın olur."
        """,
        "metin_sayilar":'''"Zahire işini bana getirdiğin için sana güveniyorum" diyor."Bu defterde de bana yardım et."''',
        "secenekler":[
            {
                "yazi":"Kabul et.Temiz kopyayı çıkar.",
                "etki":{"nufuz":2,"sir":2,"tehlike":1},
                "iliskiler":{"hamza":2},
                "bayraklar":{"hamza_ortagi":True},
                "sonraki":"riza_kontrol",

            },
            {
                "yazi":"Reddet.Bu defteri temize çekmem.",
                "etki":{"itibar":1},
                "iliskiler":{"hamza_red":True},
                "bayraklar":{"hamza_reddetti":True},
                "sonraki":"riza_kontrol",
            },
            {
                "yazi":"Kabul et ama sessiz bir kopya sakla.",
                "etki":{"nufuz":1,"sir":2,"tehlike":2},
                "iliskiler":{"hamza":1},
                "bayraklar":{"hamza_ortagi":True,"defter_kopyasi":True},
                "sonraki":"riza_kontrol",
            },
            
        ],
    },
    "riza_kontrol":{
        "bolum":2,
        "yer":"Katipler Odası,gece yarısı",
        "metin":"""Gece yarısı katipler odasına dönüyorum.Rıza Efendi masamda oturuyor. Lmaba kısık,gölgesi duvarda iki katı.
        "Yaprak sayısı tutmuyor" diyor." Defterhaneden eksik çıkan bir şey var. Ya sen yazdın, ya sen sakladın."
        Elini uzatıyor. "Defteri ver."
        """,
        "metin_kopya":'''"Bu odada iki kişi gördüler" diyor."Biri sendin.Diğeri kimdi?"''',
        "secenekler": [
            {
                "yazi":"İnkar et.Hiçbir şey görmedin.",
                "etki":{"tehlike":1},
                "bayraklar":{"riza_suphe" : True},
                "sonraki":"ferman_2",
            },
            {
                "yazi":"Doğrudan Sinan Efendi'ye çık.",
                "etki":{"itibar":1,"tehlike":-1},
                "iliskiler":{"sinan":1},
                "bayraklar":{"sinan_sigin":True},
                "sonraki":"ferman_2",
            },

        ],
        "ek_secenekler":[
            {
                "yazi":"Onun kendi kaleminden çıka berata hatırlat.",
                "etki":{"sir":1,"tehlike":1},
                "bayraklar":{"riza_kusur":True},
                "sonraki":"ferman_2",
            },
        ],
    },
    "ferman_2":{
        "bolum":2,
        "yer":"Nişancı Kalemi,gece",
        "mwtin":"""Nişancı kaleminde Karaağaç arzı ferman olacak.Nişancı arzı okuyor, sonra bana uzatıyor.
        "Karaağaç arzı" diyor."Ferman olacak.Nasıl yazalım?
        Kağıtta Balaban'ın adı geçiyor.Bir timar sahibinin zulmü, bir köyün sessizliği, bir de defterin satırları var.Yazacağın kelime bu adamın beratını elinden alır ya da adını aklar.
        """,
        "secenekler":[
            {
                "yazi":"Açık yaz.Zulmü ve adını olduğu gibi koy.",
                "etki":{"itibar":2,"tehlike" :1 },
                "iliskiler":{"sinan":1},
                "sonraki":"mektup",
            },
            {
                "yazi":'Yumusat."Bazı suistimaller" de, geç.',
                "etki":{"nufuz":1},
                "iliskiler":{"hamza":1},
                "bayraklar":{"arz_yumusak":True},
                "sonraki":"mektup",
            },
            {
                "yazi":"Göm. Arz kayıpları karışsın.",
                "etki":{"itibar":-1,"sir":1,"tehlike":2},
                "bayraklar":{"arz_gomuldu" : True},
                "sonraki":"mektup",
            },
        ],
        "ek_secenekler":[
            {
                "yazi":"Köylüleri geri çevir.Bu arzı hiç yazma.",
                "etki":{"itibar":-1,"sir":1,"tehlike":1},
                "bayraklar":{"arz_yok":True},
                "sonraki":"mektup",
            },
        ],

    },
    "mektup":{
        "bolum":3,
        "yer":"Katipler Odası, sonbahar yağmuru",
        "metin":"""Sonbahar yağmuru pencerede. Masama mühürlü bir mektup bırakılıyor.Üstünde şehzadenin mührü var.Protokol der ki açılmaz, kayda geçer. Ama mektup ince,mühür de biraz kırılmış.Yusuf yan masadan bakıyor."Açacak mısın?" diyor.
        """,
        "secenekler":[
            {
                "yazi":"Kaydet, açma.Protokol protokoldür.",
                "etki":{"itibar":1,"tehlike":-1},
                "bayraklar":{"mektup_kayit ":True},
                "sonraki":"dilruba",
            },
            {
                "yazi":"Aç, oku , sonra yeniden mühürle",
                "etki":{"sir":1,"tehlike":1},
                "bayraklar":{"mektup_okundu":True},
                "sonraki":"dilruba",
                

            },
            {
                "yazi":"Aç, oku ve imzasız bir cevap yaz.",
                "etki":{"sir":1,"tehlike":1},
                "iliskiler":{"orhan":1},
                "bayraklar":{"orhan_cevap":True},
                "sonraki":"dilruba",
            },
        ],
    },
    "dilruba":{
        "bolum":3,
        "yer":"Harem Bahçesi, gece",
        "metin":"""Harem bahçesinde Haseki Dilruba beni bekliyor.Yanında kethüdası var.Elinde bir kağıt.
        "Vakıf satırım yanlış yazılmış"diyor."Düzeltirsen borçlu kalırım.Düzeltmezsen defterde böyle kalır."
        Kağıt ona ait bir satır. Silmek de defteri düzeltmek de benim elimde.
        """,
        "metin_ortak":'''"Defterdarın temiz kopyasını çıkardığını duydum" diyor. "Demek sen de o işin içindesin."''',
        "metin_red":'''"Defterdarı reddettiğini duydum"diyor. "İyi yapmışsın. Ama şimdi benim işimi de reddedecek misin?"''',
        "secenekler":[
            {
                "yazi":"Satırı sil.Haseki'ye bir borç ver.",
                "etki":{"sir":1,"tehlike":1},
                "iliskiler":{"dilruba":2},
                "bayraklar":{"dilruba_borclu":True},
                "sonraki":"orhan_ses",
            },
            {
                "yazi":"Yapma. Defter benim elimde kalacak.",
                "etki":{"itibar":1},
                "iliskiler":{"dilruba":-2},
                "bayraklar":{"dilruba_dusman":True},
                "sonraki":"orhan_ses",

            },
            {
                "yazi":"Satırı siil ama bir kopyasını sakla.",
                "etki":{"sir":2,"tehlike":1},
                "iliskiler":{"dilruba":1},
                "bayraklar":{"dilruba_borclu":True,"dilruba_kayit":True},
                "sonraki":"orhan_ses",
            },

        ],
    },
    "orhan_ses":{
        "bolum":3,
        "yer":"Han Kapısı ,gece yarısı",
        "metin":"""Han kapısında Şehzade Orhan'ın adamları beni durduruyor.İçerden bir ses geliyor.
        "Katip diyor. "Sana bir şey soracağım.Cevabıı kimse duymayacak."
        Şehzade Orhan karanlıkta duruyor. "Sefer listesinde adım görünsün istiyorum. Babam beni unutmasın. Unutulan şehzade, ölmüş şehzadedir."
        """,
        "metin_cevap":'''"Mektubuma cevap yazdın" diyor. "demek beni dinliyorsun."''',
        "secenekler":[
            {
                "yazi":"Söz ver. Adını listeye yazacağım.",
                "etki":{"tehlike":1},
                "iliskiler":{"orhan":2},
                "bayraklar":{"orhan_soz":True},
                "sonraki":"ferman_3",
            },
            {
                "yazi":"Tarafsız kal. Ne söz ne ret",
                "etki":{"itibar":1,"tehlike":-1},
                "sonraki":"ferman_3",
            },
            {
                "yazi":"Söz ver, karşılığında divanda bir haber iste.",
                "etki":{"nufuz":1,"sir":1},
                "iliskiler":{"orhan":1},
                "bayraklar":{"orhan_pazarlik":True},
                "sonraki":"ferman_3",
            },
        ],

    },
    "ferman_3":{
        "bolum":3,
        "yer":"Nişancı Kalemi,güz sonu",
        "metin":"""Menzil listesi tek yaprak. Üzerinde isimler, sancaklar, at sayıları var.Nişancı listedeki fazlalıkları işaretlemiş.
        "Bunlar yol parası verip adını sildirenler" diyor. Şehzadenin adı da listede yok.Ne yapacaksın? 
        Kalem elinde. Bir isim yazmak da silmek de benim kararım.
        """,
        "metin_söz":'''"Şrhzade sana güveniyor".diyor nişancı."Adını listeye yazacak mısın?"''',
        "secenekler":[
            {
                "yazi":"Şehzadenin adını listeye ekle.",
                "etki":{"tehlike":1},
                "iliskiler":{"orhan":2},
                "bayraklar":{"orhan_listede":True},
                "sonraki":"nisan_gece",

            },
            {
                "yazi":"Hiçbir isme dokunma.",
                "etki":{"itibar":1,"tehlike":-1},
                "iliskiler":{"sinan":1},
                "bayraklar":{"liste_tarafsiz":True},
                "sonraki":"nisan_gece",

            },
            {
                "yazi":"Listeyi olduğu gibi bırak, bir kopyasını al.",
                "etki":{"sir":1,"tehlike":1},
                "bayraklar":{"Liste_kopyasi":True},
                "sonraki":"nisan_gece",
            },

        ],
        "ek_secenekler":[
            {
                "yazi":"Haseki'nin borcunu kullan, şehzadeyi yaz ve ondan söz al.",
                "etki":{"nufuz":1,"tehlike":1},
                "iliskiler":{"orhan":1,"dilruba":1},
                "bayraklar":{"dilruba_pazarlik":True},
                "sonraki":"nisan_gece",
            },
        ],
    },
    "nisan_gece":{
        "bolum":4,
        "yer":"Katipler Odası, kış",
        "metin":"""Kış geldi,Katipler odasında soba yanıyor, camlar buzlu.Nişancı yarın için sefer fermanını hazırlıyor.
        Gece yarısı kimse yok.Önümde boş bir kağıt var. Sefer fermanının ilk satırı yarın yazılacak. O satır bütün kışın işini belirleyecek.
        """,
        "metin_kopya":""" Masanın altında defterin kopyası duruyor.Kağıt her seferinde elime batıyor.""",
        "metin_yalan":"""Zahire defterindeki yalan hala ortada.Bir gün patlayacak.""",
        "metin_ertele":"""Ertelediğin zahire işi hala kapanmadı.""",
        "secenekler":[
            {
                "yazi":"Sinan Efendi'nin evine git, ona danış.",
                "etki":{"sir":1},
                "iliskiler":{"sinan":2},
                "bayraklar": {"sinan_ziyaret":True},
                "sonraki":"gece_ziyaret",
            },
            {
                "yazi":"Hamza Çelebi'ye haber yolla.",
                "etki":{"nufuz":1},
                "iliskiler":{"hamza":1},
                "bayraklar":{"hamza_haber":True},
                "sonraki":"gece_ziyaret",

            },
            {
                "yazi":"Kendin yaz. Kimseye sorma.",
                "etki":{"itibar":1,"tehlike":1},
                "bayraklar":{"yanliz_yazdi":True},
                "sonraki":"gece_ziyaret",
            },
        ],
    },
    "gece_ziyaret":{
        "bolum":4,
        "yer":"Katipler Odası, gece yarısı",
        "metin":"""Gece nböbetinde Rıza Efendi masama oturuyor.Önünde benim müsveddelerim, bir de yarım kalmış ferman.
        "Yarın nişancıya ne yazacaksın? diyor. "Yoksa bu gece kendi fermanını mı yazıyorsun?"
        """,
        "secenekler":[
            {
                "yazi":"Konuş, uzlaş",
                "etki":{"sir":1,"tehlike":1},
                "sonraki":"ferman_4",

            },
            {
                "yazi":"Sinan Efendi'ye haber ver.",
                "etki":{"tehlike":-1},
                "iliskiler":{"sinan":1},
                "sonraki":"ferman_4",
            },
        ],
        "ek_secenekler":[
            {
            "yazi":"Onu kendi kusuruyla tehdit et.",
            "etki":{"itibar":1,"tehlike":1},
            "sonraki":"ferman_4",
            },

        ],
        "metin_sinan":"""Sinan'ın evi soğuk. Yatağın yanında bir mum, mumun yanında bir divit. Elini tutuyorum, parmakları mürekkep lekeli, ateşi var."Bu sefer"diyor," kazanılsa da kaybedilse de bir defter kapanacak.Padişah bir isim istiyor.Kimse kendi adını vermez."
        """,
        "secenekler_sinan":[
            {
                "yazi":'"Ne yapmalıyım?" diye sor.',
                "etki":{"sir":1},
                "iliskiler":{"sinan":1},
                "bayraklar":{"sinan_uyarici":True},
                "sonraki":"ferman_4",
            },
            {
                "yazi":'"Ben bir katibim.Yazdığımı yazarım."',
                "etki":{"itibar":1},
                "sonraki":"ferman_4",

            },
            {
                "yazi":'''"Bir isim lazımsa Rıza'nın defteri var."''',
                "etki":{"itibar":1},
                "bayraklar":{"riza_kurban":True},
                "sonraki":"ferman_4",
            },
        ],
        "metin_diruba":"""Katipler Odası'nın kapısı sessizce açılıyor.Haseki'nin kethüdası, elinde bir kese.Yüzünde gülümseme yok.
        "Hanım, sakladığınız kağıdı soruyor" diyor."Ya kağıt, ya kese. İkisi birden olmaz."
        """,
        "secenekler_dilruba":[
            {
                "yazi":'"Kağıt yok."',
                "etki":{"tehlike":1},
            },
            {
                "yazi":"Kağıdı ver, keseyi alma.",
                "etki":{"sir":-1},
                "sonraki":"ferman_4",  
            },
            {
                "yazi":"Kağıt bende kalacak.",
                "etki":{"tehlike":2},
                "iliskiler":{"diilruba":-1},
                "bayraklar":{"kagit_kaldi":True},
                "sonraki":"ferman_4",
            },

        
        
    ],
    "metin_hamza":"""Defterarın adamı beni koridorda çeviriyor.Elinde bir fener, yüzünde yağmur.
    "Kopya sende"diyor."Ver onu. Yoksa yarın divanda konuşulur."
    """,
    "secenekler_hamza":[
        {
            "yazi":'"Kopya bende, güvende."',
            "etki":{"sir":1},
            "iliskiler":{"hamza":1},
            "sonraki":"ferman_4",
        },
        {
            "yazi":'"Kopya yok."',
            "etki":{"sir":1,"tehlike":1},
            "sonraki":"ferman_4",

        },
        {
            "yazi":"Kapıyı göster.",
            "etki":{"itibar":1},
            "iliskiler":{"hamza":-1},
            "sonraki":"ferman_4",
        },
    ],
},
"ferman_4":{
    "bolum":4,
    "yer":"Müdür odası,gece",
    "metin":"""Müdür odasında sefer fermanının son hali duruyor.Nişancı bir kelime bekliyor."Derhal mı yazacağız, menzil tammalanınca mı?" diyor."Ordu yola çıkmadan önce bu kelime lazım."
    Kalem elimde. Bir kelime bütün seferi belirleycek.
    """,
    "secenekler":[
        {
            "yazi":'"Derhal" yaz.Ordu yola çıksın.',
            "etki":{"itibar":2,"nufuz":1,"tehlike":-1},
            "bayraklar":{"sefer_derhal":True},
            "sonraki":"haber",

        },
        {
            "yazi":'"Menzil tamamlanınca"yaz.',
            "etki":{"itibar":1,"nufuz":1,"tehlike":-1},
            "bayraklar":{"sefer_tedbirli":True},
            "sonraki":"haber",

        },
        {
            "yazi":'"Derhal"yaz ama menzil satırını değiştir.',
            "etki":{"sir":2,"tehlike":2},
            "bayraklar":{"sefer_değişti":True},
            "sonraki":"haber",

        },
    ],
    "ek_secenekler":[
        {
            "yazi":'''éDerhal" yaz, menzil sorumlusu olarak Rıza'nın adını ekle.''',
            "etki":{"itibar":1,"sir":1,"tehlike":2},
            "bayraklar":{"riza_kurban":True},
            "sonraki":"haber",

        },
    ],

},
"haber":{
    "bolum":4,
    "yer":"Divan Avlusu, kış sonu",
    "metin":"""Divan avlusunda bir haber dolaşıyor. Sefer fermanının ilk satırı okunmuş. Herkes bir şey söylüyor.
    Bir katip yanıma geliyor. "Sen yazdın, değil mi"? diyor. "Rıza Efendi de adını soruyor."
    """,
    "metin_derhal":'''"Ordu iki gün sonra yola çıkıyor"diyor."Menziller yetişmezse aç kalırız."''',
    "metin_tedbirli":'''"Ordu bekliyor" diyor."Menzil tamamlanmadan yola çıkmayacak."''',
    "metin_degisti":'''"Menzil satırı değişmiş" diyor. "Kimse ne olduğunu bilmiyor."''',
    "secenekler":[
        {
            "yazi":"Haberi Sinan Efendi'ye götür.",
            "etki":{"tehkile":-1},
            "iliskiler":{"sinan":1},
            "sonraki":"teftis",
        },
        {
            "yazi":"Sessizce kayda geçir.",
            "etki":{"sir":1},
            "sonraki":"teftis",

        },
        {
            "yazi":"Sessizce kayda geçir",
            "etki":{"sir":1},
            "sonraki":"teftis",
        },


    ],
},
"teftis":{
    "bolum":5,
    "yer":"Kubbealtı, ilkbahar",
    "metin":"""İlkbahar yağmuru kubbealtının taşlarını yıkıyor.Divanda bir tetfiş var.Rıza Efendi'nin getirdiği tomar ince, ama ince tomar bazen kalın tomardan çok soru sorar.
    "Katip" diyor reisülküttab. "Bu tomar senin hakkında. Ne diyeceksin?"
    """,
    "secenekler":[
        {
            "yazi":"Her şeyi inkar et.",
            "etki":{"tehlike":2},
            "sonraki":"sinan_masa",
        },
    ],
    "ek_secenekler":[
        {
            "yazi":"Rıza'nın kendi kusurunu göster.",
            "etki":{"itibar":1,"tehlike":-1},
            "sonraki":"sinan_masa",

        },
        {
            "yazi":"Sırlarından birini masaya koy.",
            "etki":{"nufuz":1,"sir":-2,"tehlike":-1},
            "sonraki":"sinan_masa",

        },
        {
            "yazi":"Sinan Efendi'ye sığın.",
            "etki":{"tehlike":-2},
            "iliskiler":{"sinan":-1},
            "sonraki":"sinan_masa",
        },
    ],
},
"sinan_masa":{
    "bolum":5,
    "yer":"Divan Koridoru,akşam",
    "metin":"""Sinan Efendi'nin masası boş.Divit yerinde, hokkanın kapağı açık, mürekkep kurumuş.Rıza Efendi koridorda dolaşıyor, masaya her geçişte bir göz atıyor.
    Sinan'a ne olduğunu kimse söylemiyor.Belki hasta, belki görevinden alındı, belki de sadece sustu.
    """,
    "secenekler":[
        {
            "yazi":"Sinan Efendi'yi evinde ziyaret et.",
            "etki":{"sir":1},
            "iliskiler":{"sinan":1},
            "sonraki":"son_gece",


        },
        {
            "yazi":"Boş masaya otur, kendi defterini aç",
            "etki":{"itibar":1,"nufuz":1,"tehlike":1},
            "bayraklar":{"masa_oturdu":True},
            "sonraki":"son_gece",
        },
        {
            "yazi":"Rıza'nın çekmecesine bak.",
            "etki":{"sir":1,"tehlike":1},
            "sonraki":"son_gece",
        },
    ],
},
"son_gece":{
    "bolum":5,
    "yer":"Katipler Odası, gece",
    "metin":"""Son gece.Katipler odasında kimse yok. Mangal sönmüş, lamba bitmek üzere. Önümde üç şey var: arşivin anahtarı, boş bir kağıt, bir de at eyeri.
    Yarın divan toplanacak. Yazdığım her satır ya beni koruyacak ya da boğacak.
    """,
    "secenekler":[
        {
            "yazi":"Arşivi yak. Kimse geçmişi okuyamasın.",
            "etki":{"itibar":-1,"sit":1,"tehlike":-3},
            "bayraklar":{"arsiv_yakildi":True},
            "sonraki":"SON",
            
        },
        {
            "yazi":"Gerçeği yaz altına imzanı at.",
            "etki":{"itibar":1},
            "bayraklar":{"masa_istedi":True},
            "sonraki":"SON"
        },
        {
            "yazi":"Kaçışı hazırla. Eyer hazır, yol açık.",
            "etki":{"itibar":-1,"nufuz":1,"tehlike":-1},
            "bayraklar": {"kacis_hazir":True},
            "sonraki":"SON",
        },
    
    ],
    "ek_secenekler":[
        {
            "yazi":"Divanda kendi masanı iste.",
            "etki":{"itibar":1,"nufuz":1},
            "bayraklar":{"masa_istedi":True},
            "sonraki":"SON",
        },
    ],
},
}
SONLAR ={
    "yukseliş":{
        "baslik":"Yükseliş - Kalemin Sultanı",
        "metin":"""Sabah divan toplanmadan önce reisülküttabın kapısı açılıyor.Boş masa, temiz divit, yeni mühür kesesi.Nişancı elini omzuna koyuyor. "Bundan sonra fermanların ilk satırını sen okuyacaksın." Ben artık adını duyan katip değilim. Adı duyulan katibim. Bir kelimemi değiştirmek için vezirler kapımı çalacak. Ama ben artık her kelimenin altına imzamı atıyorum. Divan imzasız kelimelere hiç güvenmedi.""",

    },
    "sessiz":{
        "baslik":"Sessiz Güç - Görünmeyen El",
        "metin" :"""Adım hiçbir fermana yazılmadı.Ama son on yılda çıkan fermanların yarısının müsveddesinde benim kalemim var. Bir vezir karar vermeden önce bir katibe danışıyor.Bir şehzade sancağa gitmeden önce bir mektup alıyor. Kimse beni divanda görmüyor, herkes beni hesaba katıyor. Sırrım makamım oldu. Mühür kimde bilmiyorlar. Kalem kimde bilmiyorlar.""",

    },
    "golgede" :{
        "baslik":"Gölgede Kalan - aynı masa",
        "metin":"""Teftiş kapandı. Ne aklandım ne asıldım.Bir ceza, bir ödül, bir ferman: "Görevi devam edecektir."
        Yıllar geçti. Aynı masa, aynı divit, aynı mürekkep. Başka insanların fermanlarını temize çektim. Altlarında başkalarının tuğrası var. Bir gün Yusuf'un oğlu yan masaya oturdu. Ben ona beratların nasıl kopyalanacağını öğrettim.
        
         Kimse adımı bilmiyor. Ama bir köyde bir defter satırı hala benim elimden çıkmış gibi duruyor.""",
        

    },
    "dusus":{
        "baslik":"Düşüş - Zindan",
        "metin": """Kapıcılar beni divan avlusunda durdurdu. Mührümü, divitimi, defterimi aldılar.Zincir bileğime geçtiğinde hava soğuktu. Şehrin üstünde martılar dönüyordu. Hücrede bir çivi, bir hasır , bir de pencere var. Pencereden deniz görünüyor. Her sabah ezanı duyuyorum, her akşam bir geminin yelkenini sayıyorum. Yazdığım fermanlar hala yürürlükte. Ama artık hiçbirini ben okumuyorum.""",

    },
    "muhur":{
        "baslik":"Mührün Kırılması - Kapı Dışarı",
        "metin":"""Divan bana bir kese akçe ve bir yol verdi. "Kayıtlar karıştı" dediler. "Sen yoruldun, biraz dinlen."
        Katipler odasından çıkarken kimse başını kaldırmadı. Yusuf kapıya kadar geldi, sonra geri döndü. Divitim masada kaldı. Ucundaki mürekkep hala ıslak. 
        Bir katip için görevden alınmak ölmek değildir. Ama yazmayı bıraktığın gün adın da yavaşça silinir.""",

    },
    "kul":{
        "baslik":"Kül ve Mürekkep - Arşiv",
        "metin":"""Ogece arşivde yalnız bir mum vardı. Alev kağıdın kenarından içeri girdi, sonra raf raf büyüdü. Divan kayıtları, arzlar, ferman müsveddeleri, hepsi duman oldu. 
        Sabah kimse ne yaptığını bilmiyordu. Soruşturma kapandı, kanıt yoktu. Ben şehirden çıktım, sahil kasabasında katip oldum. Bir çocuğa okuma yazma öğrettim.
        Yaktığım her satırı hala ezbere biliyorum. Ve biliyorum. ki bir gün birisi o satırlardan birini benden isteyecek.""",
    },


}