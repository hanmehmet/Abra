import sys
import json
import zmq
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
    QMessageBox, QLabel
)

class KutuphaneIstemci(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kutuphane Yonetim Sistemi")
        self.resize(650, 600)

        self.context = zmq.Context()
        self.socket = self.context.socket(zmq.REQ)
        self.socket.connect("tcp://localhost:5555")

        self.arayuzu_kur()
        self.tumunu_listele()

    def arayuzu_kur(self):
        ana_duzen = QVBoxLayout()

        # Arama ve Listeleme
        arama_duzen = QHBoxLayout()
        self.arama_input = QLineEdit()
        self.arama_input.setPlaceholderText("Kitap adi veya yazar...")
        ara_btn = QPushButton("Ara")
        listele_btn = QPushButton("Tumunu Listele")
        ara_btn.clicked.connect(self.kitap_ara)
        listele_btn.clicked.connect(self.tumunu_listele)
        arama_duzen.addWidget(self.arama_input)
        arama_duzen.addWidget(ara_btn)
        arama_duzen.addWidget(listele_btn)
        ana_duzen.addLayout(arama_duzen)

        # Kitap Tablosu
        ana_duzen.addWidget(QLabel("Kitap Listesi"))
        self.tablo = QTableWidget(0, 4)
        self.tablo.setHorizontalHeaderLabels(["ISBN", "Kitap Adi", "Yazar", "Adet"])
        ana_duzen.addWidget(self.tablo)

        # Odunc Kayitlari Tablosu
        ana_duzen.addWidget(QLabel("Odunc Alinan Kitaplar"))
        self.odunc_tablo = QTableWidget(0, 2)
        self.odunc_tablo.setHorizontalHeaderLabels(["ISBN", "Kullanici"])
        ana_duzen.addWidget(self.odunc_tablo)

        # Kitap Ekleme
        ana_duzen.addWidget(QLabel("Kitap Ekle"))
        ekle_duzen = QHBoxLayout()
        self.ekle_ad = QLineEdit()
        self.ekle_ad.setPlaceholderText("Kitap Adi")
        self.ekle_yazar = QLineEdit()
        self.ekle_yazar.setPlaceholderText("Yazar")
        self.ekle_isbn = QLineEdit()
        self.ekle_isbn.setPlaceholderText("ISBN")
        self.ekle_adet = QLineEdit()
        self.ekle_adet.setPlaceholderText("Adet")
        ekle_btn = QPushButton("Ekle")
        ekle_btn.clicked.connect(self.kitap_ekle)

        ekle_duzen.addWidget(self.ekle_ad)
        ekle_duzen.addWidget(self.ekle_yazar)
        ekle_duzen.addWidget(self.ekle_isbn)
        ekle_duzen.addWidget(self.ekle_adet)
        ekle_duzen.addWidget(ekle_btn)
        ana_duzen.addLayout(ekle_duzen)

        # Odunc Alma ve Iade
        ana_duzen.addWidget(QLabel("Odunc Alma / Iade Etme"))
        islem_duzen = QHBoxLayout()
        self.islem_isbn = QLineEdit()
        self.islem_isbn.setPlaceholderText("ISBN")
        self.islem_kullanici = QLineEdit()
        self.islem_kullanici.setPlaceholderText("Kullanici Adi")
        odunc_btn = QPushButton("Odunc Al")
        iade_btn = QPushButton("Iade Et")
        odunc_btn.clicked.connect(self.odunc_al)
        iade_btn.clicked.connect(self.iade_et)

        islem_duzen.addWidget(self.islem_isbn)
        islem_duzen.addWidget(self.islem_kullanici)
        islem_duzen.addWidget(odunc_btn)
        islem_duzen.addWidget(iade_btn)
        ana_duzen.addLayout(islem_duzen)

        self.setLayout(ana_duzen)

    def istek_gonder(self, veri):
        self.socket.send_string(json.dumps(veri, ensure_ascii=False))
        return json.loads(self.socket.recv_string())

    def tabloyu_doldur(self, kitaplar):
        self.tablo.setRowCount(len(kitaplar))
        for satir, k in enumerate(kitaplar):
            self.tablo.setItem(satir, 0, QTableWidgetItem(str(k["isbn"])))
            self.tablo.setItem(satir, 1, QTableWidgetItem(k["ad"]))
            self.tablo.setItem(satir, 2, QTableWidgetItem(k["yazar"]))
            self.tablo.setItem(satir, 3, QTableWidgetItem(str(k["adet"])))

    def odunc_tablosunu_doldur(self, oduncler):
        self.odunc_tablo.setRowCount(len(oduncler))
        for satir, o in enumerate(oduncler):
            self.odunc_tablo.setItem(satir, 0, QTableWidgetItem(str(o["isbn"])))
            self.odunc_tablo.setItem(satir, 1, QTableWidgetItem(o["kullanici"]))

    def tumunu_listele(self):
        yanit = self.istek_gonder({"islem": "listele"})
        if yanit.get("basarili"):
            self.tabloyu_doldur(yanit.get("kitaplar", []))
            self.odunc_tablosunu_doldur(yanit.get("oduncler", []))

    def kitap_ara(self):
        yanit = self.istek_gonder({
            "islem": "ara",
            "aranan": self.arama_input.text()
        })
        if yanit.get("basarili"):
            self.tabloyu_doldur(yanit.get("kitaplar", []))

    def kitap_ekle(self):
        adet_metin = self.ekle_adet.text().strip()
        adet = int(adet_metin) if adet_metin.isdigit() else 0

        yanit = self.istek_gonder({
            "islem": "ekle",
            "ad": self.ekle_ad.text(),
            "yazar": self.ekle_yazar.text(),
            "isbn": self.ekle_isbn.text(),
            "adet": adet
        })
        self.sonuc_goster(yanit)
        if yanit.get("basarili"):
            self.ekle_ad.clear()
            self.ekle_yazar.clear()
            self.ekle_isbn.clear()
            self.ekle_adet.clear()
            self.tumunu_listele()

    def odunc_al(self):
        yanit = self.istek_gonder({
            "islem": "odunc_al",
            "isbn": self.islem_isbn.text(),
            "kullanici": self.islem_kullanici.text()
        })
        self.sonuc_goster(yanit)
        if yanit.get("basarili"):
            self.tumunu_listele()

    def iade_et(self):
        yanit = self.istek_gonder({
            "islem": "iade_et",
            "isbn": self.islem_isbn.text(),
            "kullanici": self.islem_kullanici.text()
        })
        self.sonuc_goster(yanit)
        if yanit.get("basarili"):
            self.tumunu_listele()

    def sonuc_goster(self, yanit):
        if yanit.get("basarili"):
            QMessageBox.information(self, "Bilgi", yanit.get("mesaj", ""))
        else:
            QMessageBox.warning(self, "Hata", yanit.get("mesaj", ""))

    def closeEvent(self, event):
        try:
            self.socket.setsockopt(zmq.RCVTIMEO, 500)
            self.istek_gonder({"islem": "kapat"})
        except Exception:
            pass
        self.socket.close(linger=0)
        self.context.term()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = KutuphaneIstemci()
    pencere.show()
    sys.exit(app.exec_())