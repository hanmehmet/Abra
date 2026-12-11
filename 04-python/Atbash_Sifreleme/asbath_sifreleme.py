import os
import time

BUYUK_ALFABE = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
KUCUK_ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"

ATBASH_TABLOSU = str.maketrans(  # unicode tablo oluşturuyor
    BUYUK_ALFABE + KUCUK_ALFABE,
    BUYUK_ALFABE[::-1] + KUCUK_ALFABE[::-1],
)
def atbash_donustur(metin: str):
    """Metni Türk alfabesine göre Atbash ile şifreler veya çözer (simetriktir)."""
    baslangic = time.perf_counter()
    sonuc = metin.translate(ATBASH_TABLOSU) # asıl değişimi yapıyor
    sure = time.perf_counter() - baslangic
    return sonuc, sure

def metin_al():
    print("\nMetin kaynağını seçin:")
    print("1 - Metni elle gir \n2 - Bir .txt dosyasından oku")
    secim = input("Seçiminiz 1/2 ? ").strip()

    if secim == "1":
        print("Metin girin:")
        satirlar = []
        while True:
            satir = input()
            if satir == "":
                break
            satirlar.append(satir)
        return "\n".join(satirlar)

    elif secim == "2":
        dosya_yolu = input("Dosya adını veya yolunu girin: ").strip()
        if not os.path.exists(dosya_yolu):
            print(f"Hata: '{dosya_yolu}' dosyası bulunamadı.")
            return None
        with open(dosya_yolu, "r", encoding="utf-8") as f:
            return f.read()

    else:
        print("ya bire ya ikiye basacan")
        return None

def dosyaya_kaydet(metin: str, varsayilan_ad: str):
    dosya_adi = input(f"Kaydedilecek Dosyanın adı : ").strip()
    hedef = dosya_adi if dosya_adi else varsayilan_ad
    with open(hedef, "w", encoding="utf-8") as f:
        f.write(metin)
    print(f"{hedef} dosyasına kaydedildi")

def main2():
    while True:
        print("\nTÜRKÇE ATBASH ŞİFRELEME SİSTEMİ")
        print("1 - Metin Şifrele")
        print("2 - Şifre Çöz")
        print("3 - Çıkış")  

        secim = input("İşlem seçiniz : ").strip()

        if secim in ("1", "2"):
            islem_adi = "Şifreleme" if secim == "1" else "Şifre Çözme"
            varsayilan_dosya = "sifreli_metin.txt" if secim == "1" else "cozulmus_metin.txt"

            metin = metin_al()
            if not metin:
                print("İşlenecek metin bulunamadı")
                continue

            sonuc, sure = atbash_donustur(metin)

            print(f"\n{islem_adi} Sonucu")
            print(sonuc)
            print(f"\nİşlem süresi :  {sure:.6f} saniye")
            dosyaya_kaydet(sonuc, varsayilan_dosya)

        elif secim == "3":
            print("Programdan çıkıldı")
            break

        else:
            print("Geçersiz seçim 1-3 arasında bir değer girin")

if __name__ == "__main__": #Burası hep aynı main kalır pythonun kendi kodu.
    main2() #Bu yukarıda tanımladığın main amacıyla kullanacağın fonksiyon