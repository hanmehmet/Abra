import os
import re
import time
from collections import Counter

def main():
    print("1 - Metni dogrudan gir")
    print("2 - .txt dosyasindan oku")
    secim = input("Seciminiz (1/2): ").strip()

    if secim == "1":
        dosya_adi = "metin.txt"
        metin = input("Metni girin: ")
    elif secim == "2":
        dosya_adi = input("Dosya adini girin: ").strip()
        if not os.path.exists(dosya_adi):
            print("Dosya bulunamadi.")
            return
        with open(dosya_adi, "r", encoding="utf-8") as f:
            metin = f.read()
    else:
        print("Gecersiz secim.")
        return

    # Metin Analizi
    t0 = time.perf_counter()
    kelimeler = re.findall(r"\b\w+\b", metin.lower())
    toplam_kelime = len(kelimeler)
    en_sik_kelime = Counter(kelimeler).most_common(1)[0][0] if kelimeler else "-"
    ortalama_uzunluk = sum(len(k) for k in kelimeler) / toplam_kelime if toplam_kelime > 0 else 0.0
    cumleler = [c.strip() for c in re.split(r"[.!?]+", metin) if c.strip()]
    cumle_sayisi = len(cumleler)
    analiz_suresi = time.perf_counter() - t0

    print("\n--- Analiz Sonuclari ---")
    print(f"Toplam Kelime Sayisi: {toplam_kelime}")
    print(f"En Sik Kullanilan Kelime: {en_sik_kelime}")
    print(f"Cumle Sayisi: {cumle_sayisi}")
    print(f"Ortalama Kelime Uzunlugu: {ortalama_uzunluk:.2f}")

    # Kelime Arama
    aranan_kelime = input("\nAranacak kelime: ").strip()
    t0 = time.perf_counter()
    if aranan_kelime:
        desen = re.compile(rf"\b{re.escape(aranan_kelime)}\b", re.IGNORECASE)
        eslesme_sayisi = len(desen.findall(metin))
    else:
        desen = None
        eslesme_sayisi = 0
    arama_suresi = time.perf_counter() - t0

    print(f"{aranan_kelime} kelimesi {eslesme_sayisi} kez bulundu.")

    # Kelime Degistirme
    degistirilen_sayisi = 0
    degistirme_suresi = 0.0

    if eslesme_sayisi > 0 and desen is not None:
        onay = input("Bulunan kelimeleri degistirmek istiyor musunuz  ").strip().lower()
        if onay == "e":
            yeni_kelime = input("Yeni kelime ").strip()
            t0 = time.perf_counter()
            metin, degistirilen_sayisi = desen.subn(yeni_kelime, metin)
            with open(dosya_adi, "w", encoding="utf-8") as f:
                f.write(metin)
            degistirme_suresi = time.perf_counter() - t0
            print(f"{degistirilen_sayisi} kelime degistirildi {dosya_adi} kaydedildi.")

    # Rapor Olusturma
    rapor = (
        "Metin Analizi\n"
        f"Toplam Kelime Sayisi: {toplam_kelime}\n"
        f"En Sik Kullanilan Kelime: {en_sik_kelime}\n"
        f"Cumle Sayisi: {cumle_sayisi}\n"
        f"Ortalama Kelime Uzunlugu: {ortalama_uzunluk:.2f}\n"
        f"Aranan Kelime: {aranan_kelime}\n"
        f"Eslesme Sayisi: {eslesme_sayisi}\n"
        f"Degistirilen Kelime Sayisi: {degistirilen_sayisi}\n"
        f"Metin Analizi Suresi: {analiz_suresi:.6f} saniye\n"
        f"Kelime Arama Suresi: {arama_suresi:.6f} saniye\n"
        f"Kelime Degistirme Suresi: {degistirme_suresi:.6f} saniye\n"
    )
    with open("operation_report.txt", "w", encoding="utf-8") as f:
        f.write(rapor)

    print("Rapor kaydedildi.")

if __name__ == "__main__":
    main()