import json
import os
from hikaye import BOLUMLER, HIKAYE, KISILER, NOTLAR, SONLAR
kayit_yeri = "kayitlar/otomatik.json"

def yeni_durum(isim) :
    d={}
    d["isim"]=isim
    d["bolum"]=1
    d["sahne"]="kopya"
    d["degerler"]={"itibar" : 3, "nufuz" : 2, "sir" : 0, "tehlike":1}
    d["iliskiler"]={"sinan":5, "dilruba" : 2, "hamza" : 3, "orhan" : 2}
    d["bayraklar"]={}
    d["gecmis"]=[]
    d["bitti"] = False
    return d
def kaydet(durum):
    # kayit dosyasi yoksa olustur
    if os.path.exists("kayitlar")==False:
        os.mkdir("kayitlar")
    f = open(kayit_yeri,"w", encoding="utf-8")
    json.dump(durum,f,ensure_ascii=False, indent=2)
    f.close()

def yukle(): 
    f= open(kayit_yeri,"r",encoding="utf-8")
    veri = json.load(f)
    f.close()
    return veri
def kayit_var():
    if os.path.exists(kayit_yeri)== True:
        return True
    else: 
        return False

def temizle():
    print("\n"* 20)

def defter(durum):
    print()
    print("DEFTER")
    print("Isim:",durum["isim"])
    print("Bolum : " , durum["bolum"])
    print("Itibar:", durum["degerler"]["itibar"])
    print("Nufuz:" , durum["degerler"]["nufuz"])
    print("Sir:", durum["degerler"]["sir"])
    print("Tehlike:", durum["degerler"]["tehlike"])
    print()
    print("Yakinliklar:")
    for k in durum["iliskiler"]:
        if k in KISILER:
            print("",KISILER[k], durum["iliskiler"][k])
        else:
            print(" ",k,durum["iliskiler"][k])
    print()
    print("Bildiklerin:")
    sayac=0
    for b in durum["bayraklar"]:
        if durum["bayraklar"][b] == True:
            if b in NOTLAR:
                print(" ",NOTLAR[b])
                sayac = sayac+1
    if sayac==0:
        print("  henuz bir sey yok")
    print()
def secim_uygula(durum,secim):
    if "etki" in secim:
        for ad in secim["etki"]:
            durum["degerler"][ad]=durum["degerler"][ad]+ secim["etki"][ad]
            if durum["degerler"][ad] > 10:
                durum["degerler"]=10
            if durum["iliskiler"][ad] < 0 :
                durum["iliskiler"][ad]=0
    if "bayraklar" in secim:
        for ad in secim["bayraklar"]:
            durum["bayraklar"][ad]=secim["bayraklar"][ad]
    durum["gecmis"].append({"sahne" : durum["sahne"], "secim":secim["yazi"]})
    durum["sahne"]=secim["sonraki"]

def sonu_bul(durum):
    d=durum["degerler"]
    b = durum["bayraklar"]
    if "arsiv_yakildi" in b:
        if b["arsiv_yakildi"] == True:
            if d["sir"] >= 7:
                return "kul"
    if d["itibar"]>=8:
        if d["nufuz"] >= 7:
            if d["tehlike"]<= 3:
                return "yukselis"
    if d["sir"] >= 7:
        if d["itibar"] <= 6:
            return "sessiz"
    return "golgede"
def son_goster(durum,anahtar):
    son = SONLAR[anahtar]
    print()
    print("=" * 40)
    print(son["baslik"])
    print("=" *40)
    print()
    metin=son["metin"]
    print(metin)
    print()
    b = durum["bayraklar"]
    if anahtar =="yukseliş":
        if "masa_istedi" in b:
            if b["masa_istedi"]==True:
                print("Masanın üstüne eski bi divit duruyor.Sinan Efendi'nin diviti.Onu cebime koyuyorum.")
                print()

    if anahtar =="sessiz":
        if "defter_kopyasi" in b:
            if b["defter_kopyasi"] ==True:
                print("Kopyalardan biri hala bende.Yıllar geçti ,kağıt sarardı ,mürekkep soldu.Ama o kağıdı masaya koyduğum gün divan susacak.")
                print()
    if anahtar == "golgede":
        if "balaban_ifsa" in b:
            if b["balaban_ifsa"]==True:
                print("Karaağaç'ta bir çeşme hala akıyor.Köylüler adımı bilmiyor.Sadece o yıl bir satırın değiştiğini hatırlıyor. ")
                print()
        if "gercek_yazildi" in b:
            if b["gercek_yazildi"]==True:
                print("Yazdığım gerçek divan arşivinde ince bir dosyada duruyor.Kimse okumadı.Ama orada ve bir gün biri okayacak.")
                print()
    if anahtar=="dusus":
        if "riza_kurban" in b:
            if b["riza_kurban"] == True:
                print("Bir gün gardiyan kapıya bir kağıt bıraktı.Üsütnde tek satır vardı : Rıza'nın adı menzil defterinde kaldı.")
                print()
    print("Itibar:" , durum["degerler"]["itibar"])
    print("Nufuz:", durum["degerler"]["nufuz"])
    print("Sir:",durum["degerler"]["sir"])
    print("Tehlike:", durum["degerler"]["tehlike"])
    print()
    input("Devam etmek için Enter a bas")
def oyna(durum):
    while True:
        sahne_no =durum["sahne"]
        if sahne_no == "SON":
            anahtar = sonu_bul(durum)
            durum["bitti"] = True
            kaydet(durum)
            return
        if sahne_no not in HIKAYE:
            print("Sahne bulunamadi:",sahne_no)
            return
        sahne =HIKAYE[sahne_no]
        if len(durum["gecmis"])==0:
            durum["bolum"]=sahne["bolum"]
            temizle()
            print("="* 40)
            print(str(durum["bolum"])+ ". BOLUM")
            print(BOLUMLER[durum["bolum"]][0]+ " - " + BOLUMLER[durum["bolum"]][1])
            print("="*40)
            input("Devam etmek için Enter a bas.")
        elif sahne["bolum"] != durum["bolum"]:
            durum["bolum"]=sahne["bolum"]
            temizle()
            print("=" * 40)
            print(str(durum["bolum"])+ ". BOLUM")
            print(BOLUMLER[durum["bolum"]][0]+ " - " + BOLUMLER[durum["bolum"]][1])
            print("=" * 40)
            input("Devam etmek için enter a bas")
        temizle()
        print("-"*40)
        print(BOLUMLER[sahne["bolum"]][0]+ " - " + BOLUMLER[sahne["bolum"]][1])
        print(sahne["yer"])
        print("-" * 40)
        print()

        b=durum["bayraklar"]
        d=durum["degerler"]

        #gece ziyarteinde kim geldiyse ona göre
        ozel=""
        if sahne_no == "gece_ziyaret":
            if "sinan_ziyaret" in b:
                if b["sinan_ziyaret"] == True:
                    ozel="sinan"
            if ozel == "":
                if "dilruba_kayit" in b:
                    if b["dilruba_kayit"]==True:
                        ozel="dilruba"
            if ozel == "":
                if "defter_kopyasi" in b:
                    if b["defter_kopyasi"]==True:
                        ozel = "hamza"
        if ozel == "sinan":
            metin=sahne["metin_sinan"]
        elif ozel=="dilruba":
            metin=sahne["metin_dilruba"]
        elif ozel== "hamza":
            metin=sahne["metin_hamza"]
        else:
            metin=sahne["metin"]
            if sahne_no =="sinan_sinav":
                if "balaban_berat" in b:
                    if b["balaban_berat"]==True:
                        metin=metin+"\n\n" + sahne["metin_berat"]
                if "balaban_engellendi" in b:
                    if b["balaban_engellendi"]==True:
                        metin=metin+"\n\n" + sahne["metin_engel"]
            if sahne_no == "balaban_arz":
                if "balaban_engellendi" in b:
                    if b["balaban_engellendi"]==True:
                        metin=metin+"\n\n"+sahne["metin_engel"]
            if sahne_no == "hamza_teklif":
                if "hamza_sayilar"in b:
                    if b["hamza_sayilar"]==True:
                        metin=metin+"\n\n"+sahne["metin_sayilar"]
            if sahne_no == "riza_kontrol":
                if "defter_kopyasi" in b:
                    if b["defter_kopyasi"] == True:
                        metin=metin+"\n\n"+sahne["metin_kopya"]
            if sahne_no=="dilruba":
                if "hamza_ortagi" in b:
                    if b["hamza_ortagi"] ==True:
                        metin=metin+"\n\n"+sahne["metin_ortak"]
                if "hamza_red" in b:
                    if b["hamza_red"]==True:
                        metin=metin + "\n\n" + sahne["metin_red"]
            if sahne_no == "orhan_ses":
                if "orhan_cevap "in b:
                    if b["orhan_cevap"]==True:
                        metin=metin+"\n\n"+sahne["metin_cevap"]
            if sahne_no == "ferman_3":
                if "orhan_soz" in b:
                    if b["orhan_soz"]==True:
                        metin=metin +"\n\n"+sahne["metin_soz"]
            if sahne_no == "nisan_gece":
                if "defter_kopyasi" in b:
                    if b["defter_kopyasi"]==True:
                        metin=metin+"\n\n"+sahne["metin_kopya"]
                if "zahire_yalan" in b:
                    if b["zahire_yalan"]==True:
                        metin=metin+"\n\n"+sahne["metin_yalan"]
                if "zahire_ertelendi" in b:
                    if b["zahire_ertelendi"]==True:
                        metin=metin+"\n\n"+sahne["metin_ertelendi"]
            if sahne_no== "haber":
                if "sefer_derhal" in b:
                    if b["sefer_derhal"]==True:
                        metin=metin+"\n\n" + sahne["metin_derhal"]
                if "sefer_tedbirli" in b:
                    if b["sefer_tedbirli"] == True:
                        metin=metin+"\n\n"+sahne["metin_tedbirli"]
                if "sefer_degisti" in b:
                    if b["sefer_degisti"] == True:
                        metin=metin + "\n\n" + sahne["metin_degisti"]
            if sahne_no == "teftis":
                if d["tehlike"] >= 6:
                    metin=metin+"\n\nKapıcılar koridorda seni süzüyor."
        print(metin)
        print()

        secenekler=[]
        if ozel=="sinan":
            for s in sahne["secenekler_sinan"]:
                secenekler.append(s)
        elif ozel == "dilruba":
            for s  in sahne["secenekler_dilruba"]:
                secenekler.append(s)
        elif ozel == "hamza":
            for s in sahne["secenekler_hamza"]:
                secenekler.append(s)

            if sahne_no =="gece_ziyaret":
                if "riza_kusur" in b:
                    if b["riza_kusur"] == True:
                        secenekler.append(sahne["ek_secenekler"][0])
            if sahne_no == "ferman_1":
                kontrol=False
                if "sessiz_sayilar" in b:
                    if b["sessiz_sayilar"] == True:
                        kontrol=True
                if "hamza_sayilar" in b:
                    if b["hamza_sayilar"] == True:
                        kontrol=True
                if kontrol==True:
                    secenekler.append(sahne["ek_secenekler"][0]) 
            if sahne_no == "riza_kontrol":
                kontrol=False
                if "balaban_berat" in b:
                    if b["balaban_berat"] == True:
                        kontrol =True
                if "balaban_engellendi" in b:
                    if b["balaban_engellendi"] == True:
                        kontrol =True
                if kontrol == True:
                    secenekler.append(sahne["ek_secenekler"][0])
            if sahne_no == "ferman_2":
                if "arz_bekletildi" in b:
                    if b["arz_bekletildi"] == True:
                        secenekler.append(sahne["ek_secenekler"][0])
            if sahne_no == "ferman_3":
                if "dilruba_borclu" in b:
                    if b["diruba_borclu"] == True:
                        secenekler.append(sahne["ek_secenekler"][0])
            if sahne_no == "ferman_4":
                if "sinan_uyari" in b:
                    if b["sinan_uyari"] == True:
                        secenekler.append(sahne["ek_secenekler"][0])
            if sahne_no == "teftis":
                if "riza_kusur" in b:
                    secenekler.append(sahne["ek_secenekler"][0])
                if d["sir"] >= 5:
                    secenekler.append(sahne["ek_secenekler"][1])
                if durum["iliskiler"]["sinan"] >= 7:
                    secenekler.append(sahne["ek_secenekler"][2])
            if sahne_no == "son_gece":
                if d["itibar"]>=8:
                    if d["nufuz"] >=6:
                        secenekler.append(sahne["ek_secenekler"][0])
        print("Itibar:", d["itibar"],"Nufuz:", d["nufuz"],"Sir:", d["sir"], "Tehlike:", d["tehlike"])
        print()
        i=0
        while i< len(secenekler):
            print(str(i+1)+ ")" , secenekler[i]["yazi"])
            i=i+1
        print()
        print("d = defter , k = kaydet , q = cik")
        print()

        secim=None
        while secim== None:
            cevap=input("Secim : ")
            cevap=cevap.lower()
            if cevap == "q":
                kaydet (durum)
                print("Oyun kaydedildi")
                return
            if cevap=="k":
                kaydet(durum)
                print("Kaydedildi")
                continue
            if cevap == "d":
                defter(durum)
                continue
            if cevap.isdigit():
                sira= int(cevap)
                if sira>=1:
                    if sira<= len(secenekler):
                        secim=secenekler[sira - 1]
                        continue
            print("1 ile", len("secenekler"),"arasinda bir sayi yaz")
        secim_uygula(durum,secim)
        kaydet(durum)

        if durum["degerler"]["tehlike"]>= 10:
            son_goster(durum,"dusus")
            durum["bitti"]= True
            kaydet(durum)
            return
        if durum["degerler"]["itibar"] <=0:
            son_goster(durum,"muhur")
            durum["bitti"]=True
            kaydet(durum)
            return
def menu():
    while True:
        temizle()
        print("-"*40)
        print("FERMANIN GÖLGESİ")
        print("bir divan katibinin defteri")
        print()

        if kayit_var()==True:
            veri=yukle()

        else:
            veri=None
        print("1) Yeni oyun")
        if veri!= None:
            if veri["bitti"]==True:
                yazi="tamamlandı"
            else:
                yazi=str(veri["bolum"])+". bolum "
            print("2) Devam et (" + veri["isim"]+ ","+yazi + ")")
        else:
            print("2) Devam et (kayit yok)")
        print("3) Cikis")
        print()

        cevap=input("Secim: ")
        if cevap=="1":
            if veri != None:
                if veri["bitti"]==False:
                    onay = onay_input("Mevcut kayit silinecek .Emin misin? (e/h)")
                    onay=onay.lower()
                    if onay != "e":
                        if onay != "evet":
                            continue
            isim =input("Adin ne katip?")
            isim=isim.strip()
            if isim=="":
                isim ="Katip"
            if len(isim)>24:
                isim=isim[:24]
            durum=yeni_durum(isim)
            kaydet(durum)
            oyna(durum)
        elif cevap=="2":
            if veri==None:
                print("Kayit bulunamadi")
                input("Enter a bas.")
                continue
            if veri["bitti"]==True:
                print("Bu kayit bitmis.Yeni oyun baslat")
                input("Enter a bas")
                continue
            durum=yukle()
            oyna(durum)
        elif cevap=="3" or cevap =="q":
            print("Kalem masada kaldi.")
            return
        else:
            print("1,2 ya da 3 yaz.")
menu()


        


                        
            


