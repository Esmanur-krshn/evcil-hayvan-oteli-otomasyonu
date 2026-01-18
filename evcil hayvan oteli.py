# ----------------- Otel -----------------
class Otel:
    def __init__(self, ad, toplam_oda=30):
        self.ad = ad
        self.__rezervasyonlar = []
        self.musteriler = []
        self.personeller = []
        self.__stok = YiyecekStok()
        self.bakimlar = []
        self.__odalar = []

        for i in range(toplam_oda):
            yeni_oda = Oda(i + 1)
            self.__odalar.append(yeni_oda)

        self.__odalar_musaitlik = OdaMusaitlik(toplam_oda)

    def musteri_ekle(self, musteri):
        self.musteriler.append(musteri)

    def personel_ekle(self, personel):
        self.personeller.append(personel)

    def oda_bul(self, oda_no):
        for oda in self.__odalar:
            if oda.oda_no == oda_no:
                return oda
        return None


    def rezervasyon_ekle(self, rezervasyon):
        if self.__odalar_musaitlik.oda_musait_mi(
            rezervasyon.oda_no, rezervasyon.baslangic, rezervasyon.bitis):

            self.__rezervasyonlar.append(rezervasyon)

            self.__odalar_musaitlik.rezervasyon_ekle(
                rezervasyon.oda_no, rezervasyon.baslangic, rezervasyon.bitis)

            oda = self.oda_bul(rezervasyon.oda_no)
            if oda:
                oda.oda_doldur(rezervasyon.hayvan)

            print(f"Rezervasyon başarılı: Oda {rezervasyon.oda_no}")
            return True
        return False


    def rezervasyon_sil(self, rezervasyon_id, hayvanlar):
        for r in self.__rezervasyonlar:
            if r.id == rezervasyon_id:

                oda = self.oda_bul(r.oda_no)
                if oda:
                    oda.oda_bosalt()

                if r.hayvan.id in hayvanlar:
                    del hayvanlar[r.hayvan.id]

                self.__rezervasyonlar.remove(r)

                self.__odalar_musaitlik.rezervasyon_sil(
                    r.oda_no, r.baslangic, r.bitis
                )

                print("Rezervasyon, oda ve hayvan silindi.")
                return True

        print("Hata: Rezervasyon bulunamadı.")
        return False

#**********************************************************************************

class Musteri:
    def __init__(self, id, ad, soyad, telefon, email, adres):
        self.id = id
        self.ad = ad
        self.soyad = soyad
        self.telefon = telefon
        self.email = email
        self.adres = adres
        self.__hayvanlar = []
        self.__rezervasyonlar = []

    def hayvan_ekle(self, hayvan):
        self.__hayvanlar.append(hayvan)

    def rezervasyon_yap(self, otel, rezervasyon):
        if otel.rezervasyon_ekle(rezervasyon):
            self.__rezervasyonlar.append(rezervasyon)
            return True
        return False

    def odeme_yap(self, rezervasyon, odeme):
        rezervasyon.odeme_yap(odeme)

#**********************************************************************************
class EvcilHayvan:
    def __init__(self, id, isim, tur, cins, irk, yas, saglikDurumu, oda_no):
        self.id = id
        self.isim = isim
        self.tur = tur
        self.cins = cins
        self.irk = irk
        self.yas = yas
        self.__saglikDurumu = saglikDurumu
        self.__oda_no = oda_no
        self.__hastaliklar = []

    def hastalik_ekle(self, hastalik_adi, belirtiler=None):
        yeni_hastalik = Hastalik(hastalik_adi, belirtiler)
        self.__hastaliklar.append(yeni_hastalik)
        self.__saglikDurumu = "Hasta"

    def yiyecek_ver(self, yiyecek_stok, yiyecek_adi):
        if yiyecek_stok.stokKontrol(yiyecek_adi):
            yiyecek_stok._YiyecekStok__stok[yiyecek_adi] -= 1
            print(f"{self.isim} isimli hayvana {yiyecek_adi} verildi.")
        else:
            print(f"{yiyecek_adi} stokta yok!")



class Kedi(EvcilHayvan):
    def __init__(self, id, isim, tur, cins, irk, yas, saglik, oda_no, tuy_uzunlugu):
        super().__init__(id, isim, tur, cins, irk, yas, saglik, oda_no)
        self.tuy_uzunlugu = tuy_uzunlugu

class Kopek(EvcilHayvan):
    def __init__(self, id, isim, tur, cins, irk, yas, saglik, oda_no):
        super().__init__(id, isim, tur, cins, irk, yas, saglik, oda_no)

class Balik(EvcilHayvan):
    def __init__(self, id, isim, tur, cins, irk, yas, saglik, oda_no, su_turu):
        super().__init__(id, isim, tur, cins, irk, yas, saglik, oda_no)
        self.su_turu = su_turu

class Kus(EvcilHayvan):
    def __init__(self, id, isim, tur, cins, irk, yas, saglik, oda_no, kanat_genisligi):
        super().__init__(id, isim, tur, cins, irk, yas, saglik, oda_no)
        self.kanat_genisligi = kanat_genisligi

class Hamster(EvcilHayvan):
    def __init__(self, id, isim, tur, cins, irk, yas, saglik, oda_no, renk):
        super().__init__(id, isim, tur, cins, irk, yas, saglik, oda_no)
        self.renk = renk

#**********************************************************************************

class Yiyecek:
    def __init__(self, marka , tur ) :
        self.marka=marka
        self.tur=tur

class KuruMama(Yiyecek):
    def __init__(self, marka, tur, gram):
        super().__init__(marka, tur)
        self.gram = gram


class KonserveMama(Yiyecek):
    def __init__(self,marka, tur, paket_turu):
        super().__init__(marka, tur)
        self.paket_turu = paket_turu


class BalikYemi(Yiyecek) :
    def __init__(self,marka, tur, boyut):
       super().__init__(marka, tur)
       self.boyut=boyut

class KusYemi(Yiyecek):
    def __init__(self , marka , tur , icerik):
        super().__init__(marka,tur)
        self.icerik=icerik

class hamsterYemi(Yiyecek):
    def __init__(self , marka , tur , tazelik ):
        super().__init__(marka,tur)
        self.tazelik = tazelik

#**********************************************************************************

class YiyecekStok:
    def __init__(self, stok=None):
        self.__stok = stok or {}

    def yiyecekStokEkle(self, yiyecek_adi, miktar):
        if yiyecek_adi in self.__stok:
            self.__stok[yiyecek_adi] += miktar
        else:
            self.__stok[yiyecek_adi] = miktar
        print(f"{yiyecek_adi} stoklara {miktar} adet eklendi.")

    def stokKontrol(self, yiyecek_adi):
        return self.__stok.get(yiyecek_adi, 0) > 0



#**********************************************************************************

class Hastalik :
    def __init__(self, ad, belirtiler=None, tedavi_durum="Tedavi Başlamadı"):
        self.ad = ad
        self.belirtiler = belirtiler
        self.tedavi_durum = tedavi_durum

    def tedavi_baslat(self):
        self.tedavi_durum = "Tedavi Devam Ediyor"

    def durumu_guncelle(self, yeni_durum):
        self.tedavi_durum = yeni_durum

#**********************************************************************************

class Rutin:
    def __init__(self, hayvan, yuruyus, banyo, bakim):
        self.hayvan = hayvan
        self.yuruyus = yuruyus
        self.banyo = banyo
        self.bakim = bakim

    def yuruyuseCikar(self):
        print(f"{self.hayvan.isim} adlı hayvana {self.yuruyus} rutin yaptırıldı.")

    def banyoYaptir(self):
        print(f"{self.hayvan.isim} adlı hayvana {self.banyo} rutin yaptırıldı.")

    def bakimYap(self):
        print(f"{self.hayvan.isim} adlı hayvana {self.bakim} rutin yaptırıldı.")


#**********************************************************************************


class Oda:
    def __init__(self, oda_no, kapasite=1):
        self.oda_no = oda_no
        self.kapasite = kapasite
        self.__dolu = False
        self.__hayvan = None

    def oda_doldur(self, hayvan):
        if not self.__dolu:
            self.__hayvan = hayvan
            self.__dolu = True
            return True
        return False

    def oda_bosalt(self):
        self.__hayvan = None
        self.__dolu = False

#**********************************************************************************

class OdaMusaitlik:
    def __init__(self, toplam_odalar=30):
        self.musaitlik = {}

        for i in range(toplam_odalar):                          
            self.musaitlik[i + 1] = []

    def rezervasyon_ekle(self, oda_no, baslangic, bitis):
        self.musaitlik[oda_no].append((baslangic, bitis))

    def rezervasyon_sil(self, oda_no, baslangic, bitis):
        for r in self.musaitlik[oda_no]:
            if r == (baslangic, bitis):
                self.musaitlik[oda_no].remove(r)
                break

    def oda_musait_mi(self, oda_no, baslangic, bitis):
        for b, e in self.musaitlik[oda_no]:
            if not (bitis < b or baslangic > e):
                return False
        return True

#**********************************************************************************

class Personel:
    def __init__(self, id, ad, gorev):
        self.id = id
        self.ad = ad
        self.gorev = gorev


class Calisan(Personel):
    def __init__(self, id, ad, gorev, maas):
        super().__init__(id, ad, gorev)
        self.__maas = maas

    def bakimYap(self, EvcilHayvan):
        print(f"{self.ad} adlı personel {EvcilHayvan.isim} için bakım yaptı.")

    def rezervasyonOlustur(self, otel, rezervasyon):
        otel.rezervasyon_ekle(rezervasyon)

    def hastalikKaydiGir(self, hayvan, hastalik):
        hayvan.hastalik_ekle(hastalik)
        print(f"{hayvan.isim} için hastalık kaydı girildi.")

class Yonetici(Calisan):
    def __init__(self, id, ad, gorev, maas, yetki):
        super().__init__(id, ad, gorev, maas)
        self.yetki = yetki


#**********************************************************************************

class OtelBakimi:
    def __init__(self, tarih, yapilan_islem):
        self.tarih = tarih
        self.yapilan_islem = yapilan_islem
    def bakimKaydiOlustur(self):
        print(f"{self.tarih} tarihinde bakım yapıldı: {self.yapilan_islem}")


#**********************************************************************************

class Rezervasyon:
    def __init__(self, id, hayvan, baslangic, bitis, oda_no):
        self.id = id
        self.hayvan = hayvan
        self.baslangic = baslangic
        self.bitis = bitis
        self.oda_no = oda_no
        self.__odeme = None

    def odeme_yap(self, odeme):
        self.__odeme = odeme

    def gun_sayisi(self):
        return (self.bitis - self.baslangic).days + 1

    def toplam_ucret(self, gunluk_ucret=150):
        return self.gun_sayisi() * gunluk_ucret

#**********************************************************************************

class Odeme:
    def __init__(self, tutar, tarih, odeme_turu):
        self.tutar = tutar
        self.tarih = tarih
        self.odeme_turu = odeme_turu


    def faturaOluştur(self):
        print(f"Fatura oluşturuldu. Tutar: {self.tutar} - Tarih: {self.tarih}")

    def odemeOnayla(self):
        print("Ödeme başarıyla onaylandı.")

#---------------------------------------------------------------------------------------------------------------------------
from datetime import datetime, timedelta

def menu():
    print("""
======== PATİ OTELİ OTOMASYONU ========
1- Müşteri & Hayvan Kayıt
2- Rezervasyon Yap
3- Rezervasyon Sil
4- Oda Müsaitlik Kontrol
5- Hastalık Ekle
6- Yiyecek Ver
7- Rutin Uygula
8- Stok Kontrol
9- Personel Ekle
10- Hayvana Bakım Yap
11- Çıkış
12- Ödeme Yap
""")

def sayi_al(mesaj):
    while True:
        try:
            return int(input(mesaj))
        except ValueError:
            print("Sayı giriniz.")

def metin_al(mesaj):
    while True:
        deger = input(mesaj).strip()

        if not deger:
            print("Boş bırakılamaz.")
            continue

        if not deger.isalpha():
            print("Sadece harf giriniz. Sayı veya özel karakter kullanılamaz.")
            continue

        return deger


if __name__ == "__main__":

    print("\nPATİ OTELİ OTOMASYONU BAŞLADI\n")

    otel = Otel("Pati Oteli", 30)
    stok = YiyecekStok()

    # Başlangıç stokları
    stok.yiyecekStokEkle("Kuru Mama", 10)
    stok.yiyecekStokEkle("Konserve Mama", 8)
    stok.yiyecekStokEkle("Balık Yemi", 15)
    stok.yiyecekStokEkle("Kuş Yemi", 12)
    stok.yiyecekStokEkle("Hamster Yemi", 6)

    # Personeller
    calisan = Calisan(1, "Ahmet", "Bakıcı", 8000)
    yonetici = Yonetici(2, "Ayşe", "Yönetici", 12000, "Tam Yetki")
    otel.personel_ekle(calisan)
    otel.personel_ekle(yonetici)

    # Kayıtlar
    musteriler = {}
    hayvanlar = {}
    rezervasyonlar = {}

    while True:
        menu()
        secim = input("Seçiminiz: ")

        if secim == "1":
            mid = sayi_al("Müşteri ID: ")
            musteri = Musteri(
                mid,
                metin_al("Ad: "),
                metin_al("Soyad: "),
                metin_al("Telefon: "),
                metin_al("E-posta: "),
                metin_al("Adres: ")
            )
            otel.musteri_ekle(musteri)
            musteriler[mid] = musteri

            print("Hayvan Türü: 1-Kedi  2-Köpek  3-Balık  4-Kuş  5-Hamster")
            tur = input("Seçim: ")

            hid = sayi_al("Hayvan ID: ")
            isim = metin_al("İsim: ")
            cins = metin_al("Cins: ")
            irk = metin_al("Irk: ")
            yas = sayi_al("Yaş: ")
            oda = sayi_al("Oda No: ")

            if tur == "1":
                hayvan = Kedi(hid, isim, "Kedi", cins, irk, yas, "Sağlıklı", oda, metin_al("Tüy tipi: "))
            elif tur == "2":
                hayvan = Kopek(hid, isim, "Köpek", cins, irk, yas, "Sağlıklı", oda)
            elif tur == "3":
                hayvan = Balik(hid, isim, "Balık", cins, irk, yas, "Sağlıklı", oda, metin_al("Su türü: "))
            elif tur == "4":
                hayvan = Kus(hid, isim, "Kuş", cins, irk, yas, "Sağlıklı", oda, metin_al("Kanat genişliği: "))
            elif tur == "5":
                hayvan = Hamster(hid, isim, "Hamster", cins, irk, yas, "Sağlıklı", oda, metin_al("Renk: "))
            else:
                print("Geçersiz tür.")
                continue

            musteri.hayvan_ekle(hayvan)
            hayvanlar[hid] = hayvan
            print("Kayıt tamamlandı.")

        elif secim == "2":
            rid = sayi_al("Rezervasyon ID: ")
            hid = sayi_al("Hayvan ID: ")

            if hid not in hayvanlar:
                print("Hayvan bulunamadı.")
                continue

            gun = sayi_al("Kaç gün?: ")
            bas = datetime.now()
            bit = bas + timedelta(days=gun)
            oda = sayi_al("Oda No: ")

            rez = Rezervasyon(rid, hayvanlar[hid], bas, bit, oda)
            musteri = next(iter(musteriler.values()))
            
            if musteri.rezervasyon_yap(otel, rez):
               rezervasyonlar[rid] = rez
               print("Rezervasyon oluşturuldu.")
            else:
                print("Rezervasyon oluşturulamadı. Seçilen tarihlerde oda dolu.")  

        elif secim == "3":
            rid = sayi_al("Rezervasyon ID: ")
            otel.rezervasyon_sil(rid , hayvanlar)
            rezervasyonlar.pop(rid, None)

        elif secim == "4":
            oda = sayi_al("Oda No: ")
            bas = datetime.now()
            bit = bas + timedelta(days=1)
            if otel._Otel__odalar_musaitlik.oda_musait_mi(oda, bas, bit):
                print("Oda müsait.")
            else:
                print("Oda dolu.")

        elif secim == "5":
            hid = sayi_al("Hayvan ID: ")
            calisan.hastalikKaydiGir(hayvanlar[hid], metin_al("Hastalık adı: "))

        elif secim == "6":
            hid = sayi_al("Hayvan ID: ")
            print("1-Kuru Mama  2-Konserve Mama  3-Balık Yemi  4-Kuş Yemi  5-Hamster Yemi")
            sec = sayi_al("Seçim: ")
            yiyecekler = {
                1: "Kuru Mama",
                2: "Konserve Mama",
                3: "Balık Yemi",
                4: "Kuş Yemi",
                5: "Hamster Yemi"
            }
            if sec in yiyecekler:
                hayvanlar[hid].yiyecek_ver(stok, yiyecekler[sec])

        elif secim == "7":
            hid = sayi_al("Hayvan ID: ")
            r = Rutin(hayvanlar[hid], "Yürüyüş", "Banyo", "Bakım")
            r.yuruyuseCikar()
            r.banyoYaptir()
            r.bakimYap()

        elif secim == "8":
            for ad in ["Kuru Mama", "Konserve Mama", "Balık Yemi", "Kuş Yemi", "Hamster Yemi"]:
                print(ad, "VAR" if stok.stokKontrol(ad) else "BİTTİ")

        elif secim == "9":
            pid = sayi_al("Personel ID: ")
            otel.personel_ekle(Calisan(pid, metin_al("Ad: "), metin_al("Görev: "), sayi_al("Maaş: ")))
            print("Personel eklendi.")

        elif secim == "10":
            hid = sayi_al("Hayvan ID: ")
            calisan.bakimYap(hayvanlar[hid])

        elif secim == "11":
            print("Sistem kapatıldı.")
            break

        elif secim == "12":
            rid = sayi_al("Rezervasyon ID: ")
            if rid not in rezervasyonlar:
                print("Rezervasyon bulunamadı.")
                continue

            rezervasyon = rezervasyonlar[rid]
            tutar = rezervasyon.toplam_ucret()
            print(f"Toplam ücret: {tutar} TL")

            odeme_turu = metin_al("Ödeme türü (Nakit/Kredi Kartı): ")
            tarih = datetime.now()
            odeme = Odeme(tutar, tarih, odeme_turu)

            rezervasyon.odeme_yap(odeme)
            odeme.faturaOluştur()
            odeme.odemeOnayla()

        else:
            print("Geçersiz seçim.")
