import json
import os
import zmq

DOSYA_ADI = "ornek.json"

def veriyi_oku():
    if not os.path.exists(DOSYA_ADI):
        return {"kitaplar": [], "oduncler": []}
    with open(DOSYA_ADI, "r", encoding="utf-8") as f:
        return json.load(f)

def veriyi_yaz(veri):
    with open(DOSYA_ADI, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=2)

def istegi_isle(istek):
    islem = istek.get("islem")
    veri = veriyi_oku()

    if islem == "listele":
        return {
            "basarili": True,
            "kitaplar": veri["kitaplar"],
            "oduncler": veri["oduncler"]
        }

    if islem == "ara":
        aranan = istek.get("aranan", "").strip().lower()
        sonuc = [
            k for k in veri["kitaplar"]
            if aranan in k["ad"].lower() or aranan in k["yazar"].lower()
        ]
        return {"basarili": True, "kitaplar": sonuc}

    if islem == "ekle":
        ad = istek.get("ad", "").strip()
        yazar = istek.get("yazar", "").strip()
        isbn = istek.get("isbn", "").strip()
        adet = istek.get("adet", 0)

        if not ad or not yazar or not isbn or not isinstance(adet, int) or adet <= 0 or any(k["isbn"] == isbn for k in veri["kitaplar"]):
            return {"basarili": False, "mesaj": "Kitap bilgileri gecersiz."}

        veri["kitaplar"].append({
            "isbn": isbn,
            "ad": ad,
            "yazar": yazar,
            "adet": adet
        })
        veriyi_yaz(veri)
        return {"basarili": True, "mesaj": "Kitap eklendi."}

    if islem == "odunc_al":
        isbn = istek.get("isbn", "").strip()
        kullanici = istek.get("kullanici", "").strip()
        kitap = next((k for k in veri["kitaplar"] if k["isbn"] == isbn), None)
        zaten_odunc = any(o["isbn"] == isbn and o["kullanici"] == kullanici for o in veri["oduncler"])

        if not isbn or not kullanici or kitap is None or kitap["adet"] <= 0 or zaten_odunc:
            return {"basarili": False, "mesaj": "Odunc alma islemi basarisiz."}

        kitap["adet"] -= 1
        veri["oduncler"].append({"isbn": isbn, "kullanici": kullanici})
        veriyi_yaz(veri)
        return {"basarili": True, "mesaj": "Kitap odunc alindi."}

    if islem == "iade_et":
        isbn = istek.get("isbn", "").strip()
        kullanici = istek.get("kullanici", "").strip()
        kayit = next((o for o in veri["oduncler"] if o["isbn"] == isbn and o["kullanici"] == kullanici), None)
        kitap = next((k for k in veri["kitaplar"] if k["isbn"] == isbn), None)

        if kayit is None or kitap is None:
            return {"basarili": False, "mesaj": "Iade islemi basarisiz."}

        veri["oduncler"].remove(kayit)
        kitap["adet"] += 1
        veriyi_yaz(veri)
        return {"basarili": True, "mesaj": "Kitap iade edildi."}

    return {"basarili": False, "mesaj": "Gecersiz islem."}

def main():
    context = zmq.Context()
    socket = context.socket(zmq.REP)
    socket.bind("tcp://*:5555")
    print("Sunucu 5555 portunda dinliyor...")

    while True:
        mesaj = socket.recv_string()
        istek = json.loads(mesaj)

        if istek.get("islem") == "kapat":
            socket.send_string(json.dumps({"basarili": True}))
            break

        yanit = istegi_isle(istek)
        socket.send_string(json.dumps(yanit, ensure_ascii=False))

    socket.close()
    context.term()
    print("Sunucu kapatildi.")

if __name__ == "__main__":
    main()