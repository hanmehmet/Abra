import json
import time
import os

print("Programın baktığı klasör : ",os.getcwd())

def kume_islemleri():
    girdi_dosyasi = input("Dosya adını giriniz \n").strip()

    try:
        with open(girdi_dosyasi,"r",encoding="utf-8") as f:
            veri = json.load(f)
    except FileNotFoundError:
        print(f"{girdi_dosyasi}dosya bulunamadı")
        return
    except json.JSONDecodeError:
        print(f"{girdi_dosyasi}geçerli formatta değil")
        return

    if isinstance(veri,dict):
        listeler = [deger for deger in veri.values() if isinstance(deger,list)]
        if len(listeler) < 2:
            print("dosyada iki tane sayı listesi bulunacak")
            return
        liste_a,liste_b = listeler[0],listeler[1]
    elif isinstance(veri,list) and len(veri) >= 2 and all(isinstance(x,list) for x in veri[:2]):
        liste_a,liste_b = veri[0],veri[1]
    else:
        return

    kume_a = set(liste_a)
    kume_b = set(liste_b)

    baslangic = time.perf_counter()
    birlesim = kume_a | kume_b
    sure_birlesim = time.perf_counter() - baslangic

    baslangic = time.perf_counter()
    kesisim = kume_a & kume_b 
    sure_kesisim = time.perf_counter() - baslangic

    baslangic = time.perf_counter()
    fark_a_b = kume_a - kume_b
    sure_farki_a_b = time.perf_counter() - baslangic

    baslangic = time.perf_counter()
    fark_b_a = kume_b - kume_a
    sure_farki_b_a = time.perf_counter() - baslangic

    sonuclar = {
        "kumeler": {
            "A": sorted(list(kume_a)),
            "B": sorted(list(kume_b))
        },
        "sonuclar": {
            "birlesim": {
                "kume": sorted(list(birlesim)),
                "sure_saniye": sure_birlesim
            },
            "kesisim": {
                "kume": sorted(list(kesisim)),
                "sure_saniye": sure_kesisim
            },
            "fark_A_B": {
                "kume": sorted(list(fark_a_b)),
                "sure_saniye": sure_farki_a_b
            },
            "fark_B_A": {
                "kume": sorted(list(fark_b_a)),
                "sure_saniye": sure_farki_b_a
            }
        }
    }

    cikti_dosyasi = "sonuclar.json"
    with open(cikti_dosyasi,"w",encoding="utf-8") as f:
        json.dump(sonuclar,f,ensure_ascii=False,indent=1)

    print(f"{cikti_dosyasi} dosyasına kaydedildi.")

if __name__ == "__main__":
    kume_islemleri()