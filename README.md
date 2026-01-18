🐾 Pati Oteli Otomasyon Sistemi
Pati Oteli Otomasyonu, evcil hayvan otellerinin operasyonel süreçlerini dijitalleştirmek için Python ile geliştirilmiş, Nesne Yönelimli Programlama (OOP) prensiplerine dayalı bir yönetim sistemidir.

Bu sistem; müşteri kayıtlarından oda müsaitlik takibine, hayvan sağlığı izlemeden stok yönetimine kadar bir otelin ihtiyaç duyabileceği tüm temel fonksiyonları kapsar.

✨ Temel Özellikler
Gelişmiş Rezervasyon Sistemi: Çakışmaları önleyen tarih bazlı oda müsaitlik kontrolü.

Çeşitli Hayvan Desteği: Kedi, Köpek, Balık, Kuş ve Hamster gibi farklı türler için özel veri yapıları (Inheritance).

Sağlık ve Bakım Takibi: Hayvanların hastalık geçmişlerini kaydetme, rutin bakım (banyo, yürüyüş vb.) takibi.

Envanter (Stok) Yönetimi: Mama ve yem stoklarının takibi ve otomatik güncellenmesi.

Personel Yönetimi: Çalışan ve yönetici yetkilendirme rolleri.

Ödeme ve Faturalandırma: Konaklama süresine göre ücret hesaplama ve ödeme onayı.

🛠️ Kullanılan Teknolojiler
Dil: Python 3.x

Modüller: datetime (Zaman ve süre hesaplamaları için)

OOP Prensipleri: Kalıtım (Inheritance), Kapsülleme (Encapsulation), Soyutlama.

🚀 Kurulum ve Çalıştırma
Bu depoyu bilgisayarınıza klonlayın:

Bash
git clone https://github.com/kullanici-adiniz/pati-oteli-otomasyonu.git
Proje dizinine gidin:

Bash
cd pati-oteli-otomasyonu
Uygulamayı çalıştırın:

Bash
python main.py

📋 Kullanım Rehberi
Uygulama başlatıldığında sizi etkileşimli bir menü karşılar. Bu menü üzerinden aşağıdaki işlemleri yapabilirsiniz:

Kayıt: Önce müşteri ve ardından evcil hayvan bilgilerini girerek sisteme dahil edin.

Rezervasyon: Kayıtlı hayvanın ID'sini ve konaklayacağı gün sayısını belirleyerek oda ataması yapın.

Hizmetler: Hayvanlara yiyecek verin, hastalık kaydı açın veya rutin bakımlarını gerçekleştirin.

Finans: Konaklama bitiminde "Ödeme Yap" seçeneği ile otomatik tutar hesaplatıp fatura oluşturun.

🏗️ Sınıf Yapısı (Mimari)
Otel: Sistemin ana merkezi, tüm koleksiyonları (oda, personel, rezervasyon) yönetir.

EvcilHayvan: Temel sınıftır; Kedi, Kopek vb. sınıflar buradan türetilmiştir.

OdaMusaitlik: Tarih aralıklarını kontrol ederek çakışan rezervasyonları engeller.

YiyecekStok: Mama türlerine göre miktarları kontrol eder.

Personel: Calisan ve Yonetici rolleri ile sistem içi aksiyonları yönetir.
