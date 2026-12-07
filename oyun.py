import json
import os
from hikaye import BOLUMLER, HIKAYE, KISILER, NOTLAR, SONLAR
kayit_yeri = "kayitlar/otomatik.json"

def yeni_durum(isim) :
    d={}
    d["isim"]=isim
    s["bolum"]=1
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
    print("Itibar:", durum)