# BLM101 - Sanal Donanım Durum Paneli

Bu repo, Bursa Teknik Üniversitesi Bilgisayar Mühendisliği Bölümü BLM101 - Bilgisayar Mühendisliğine Giriş dersi dönem projesi için hazırladığım Sanal Donanım Durum Paneli uygulamasını, kod açıklamalarını ve sunumu içeriyor.

---

## Öğrenci Bilgileri

- **Üniversite:** Bursa Teknik Üniversitesi
- **Bölüm:** Bilgisayar Mühendisliği
- **Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş
- **Ad Soyad:** Muhammed Barış Şahin
- **Öğrenci Numarası:** 25360859047
- **Proje Grubu:** 3. Grup

---

## Proje Konusu

- **Atanan Proje Konusu:** 3. Proje - Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler
- **Python Uygulaması:** Sanal Donanım Durum Paneli

### Projenin Amacı

Gömülü sistemlerde, mikrodenetleyicilerde ve işletim sistemlerinde donanım özelliklerinin açık mı kapalı mı olduğunu tutmak için her biri için ayrı değişken açmak yerine tek bir 8-bitlik durum baytı (Status Register / Flag Byte) kullanılır. Bu sayede bellekten tasarruf edilir.

Bu projede 8 farklı donanım özelliğinin (`Guc`, `Wi-Fi`, `Bluetooth`, `Kamera`, `Mikrofon`, `GPS`, `NFC`, `Ucak Modu`) durumunu tek bir tamsayı değişkeninde (`ozellik_durumu`) tuttum. Özellikleri açma, kapatma ve tersine çevirme işlemlerini terminal üzerinden bit düzeyinde operatörler (bitwise) ve bit maskeleme kullanarak yaptım.

---

## Kurulum ve Çalıştırma

### Gereksinimler

- Python 3.6 veya üzeri (Python 3.9 ile test edildi)
- Ekstra bir kütüphane kurmaya gerek yok, sadece standart Python kullanılıyor.

### Çalıştırma Adımları

1. Repoyu bilgisayarınıza indirin:

```bash
git clone https://github.com/baris120/BLM101_25360859047_MuhammedBarisSahin.git
cd BLM101_25360859047_MuhammedBarisSahin
```

2. Programı terminalden çalıştırın:

```bash
python src/main.py
```

*(Windows'ta `py src/main.py`, Linux/macOS tarafında `python3 src/main.py` yazarak da çalıştırabilirsiniz.)*

---

## 8-Bit Donanım Haritası (`CIHAZ_OZELLIGI`)

`src/main.py` içinde 8 donanım özelliği 0'dan 7'ye kadar bit numaralarına denk gelecek şekilde `CIHAZ_OZELLIGI` listesinde tutuluyor:

```text
==================================================
GUNCEL BAYT DURUMU : 00000000  (Onluk Gosterim: 0)
==================================================
Bit Indeksi :  7   6   5   4   3   2   1   0
Bit Degeri  : [0] [0] [0] [0] [0] [0] [0] [0]
--------------------------------------------------
Bit 0 | Guc             : KAPALI [0]
Bit 1 | Wi-Fi           : KAPALI [0]
Bit 2 | Bluetooth       : KAPALI [0]
Bit 3 | Kamera          : KAPALI [0]
Bit 4 | Mikrofon        : KAPALI [0]
Bit 5 | GPS             : KAPALI [0]
Bit 6 | NFC             : KAPALI [0]
Bit 7 | Ucak Modu       : KAPALI [0]
==================================================
```

> **Not:** Tüm özellikler kapalıyken değer `0` (`00000000`), hepsi açıkken `255` (`11111111`) olur.

---

## Proje ve Algoritma Açıklaması

### Kod Yapısı ve Fonksiyonlar

`src/main.py` içindeki her işlem kendi fonksiyonuna bölündü:

- **`CIHAZ_OZELLIGI`:** Bit 0'dan Bit 7'ye kadar 8 cihaz özelliğinin adını sırayla tutan liste (`0: Guc` ... `7: Ucak Modu`).
- **`ozelligi_goster(durum)`:** Elimizdeki sayıyı `format(durum, '08b')` ile 8 haneli ikilik formata çevirip üstte bit kutucuklarını çizdirir. Sonra `0` ile `7` arasında döngü kurup `(durum >> i) & 1` ile her bitin `ACIK [1]` ya da `KAPALI [0]` olduğunu ekrana yazar.
- **`ozellik_ac(durum, bit_indeksi)`:** `Islem_biti = 1 << bit_indeksi` maskesini oluşturup `durum | Islem_biti` işlemiyle sadece seçilen biti `1` yapar, diğer bitlere dokunmaz.
- **`ozellik_kapat(durum, bit_indeksi)`:** `Islem_biti = ~(1 << bit_indeksi)` ile hedef bitin `0`, diğerlerinin `1` olduğu ters maskeyi hazırlar ve `durum & Islem_biti` ile o biti `0` yapar.
- **`ozellik_tersine_cevir(durum, bit_indeksi)`:** `Islem_biti = 1 << bit_indeksi` maskesini `durum ^ Islem_biti` (XOR) ile uygular; bit açıksa kapatır, kapalıysa açar.
- **`bit_indeksi_al()`:** `while True` ve `try-except ValueError` kullanarak kullanıcıdan `0` ile `7` arasında geçerli bir sayı alır. Harf, boşluk veya aralık dışı bir değer girilirse program çökmeden tekrar sorar.
- **`ana_menu()`:** `ozellik_durumu = 0` ile başlar, ilk durumu ekrana basar ve kullanıcı `0` girip çıkana kadar menü üzerinden seçilen işlemi çalıştırır.

### Kullanılan Bit Operatörleri

- **`<<` (Sola Kaydırma):** `1 << bit_indeksi` yazarak sadece işlem yapılacak bitin `1` olduğu maskeyi üretir (örneğin `1 << 3` -> `00001000`).
- **`>>` (Sağa Kaydırma) ve `&` (AND - Okuma):** `(durum >> i) & 1` ile `i`. biti en sağa çekip değerinin `0` mı `1` mi olduğunu okur.
- **`|` (OR - Açma):** `durum | Islem_biti` ile hedef biti kesin olarak `1` yapar.
- **`~` (NOT) ve `&` (AND - Kapatma):** Önce `Islem_biti = ~(1 << bit_indeksi)` ile hedef bitin `0`, diğerlerinin `1` olduğu ters maskeyi hazırlar; sonra `durum & Islem_biti` uygulayarak diğer bitleri koruyup hedef biti `0` yapar.
- **`^` (XOR - Tersine Çevirme):** `durum ^ Islem_biti` ile hedef bitin durumunu tersine çevirir (`0 -> 1`, `1 -> 0`).

### Programın Çalışma Akışı

1. Program çalıştırıldığında `ana_menu()` başlar ve `ozellik_durumu = 0` olarak atanır.
2. Başlangıçtaki tüm özelliklerin kapalı olduğu (`00000000`) tablo ekrana yazdırılır.
3. Menüden `1` ile durum görüntülenir, `2` ile özellik açılır, `3` ile kapatılır, `4` ile tersine çevrilir, `0` ile programdan çıkılır.
4. `2`, `3` veya `4` seçildiğinde önce `bit_indeksi_al()` ile bit numarası alınır, ilgili işlem yapılır ve güncel 8-bit durum tekrar ekrana basılır.

---

## Örnek Kullanım Çıktısı

Program çalışırken menüden `2` seçilip Bit `3` (`Kamera`) açıldığında ve ardından `0` ile çıkıldığında görünen çıktı:

```text

Sanal Donanim Durum Paneli Baslatildi.

==================================================
GUNCEL BAYT DURUMU : 00000000  (Onluk Gosterim: 0)
==================================================
Bit Indeksi :  7   6   5   4   3   2   1   0
Bit Degeri  : [0] [0] [0] [0] [0] [0] [0] [0] 
--------------------------------------------------
Bit 0 | Guc             : KAPALI [0]
Bit 1 | Wi-Fi           : KAPALI [0]
Bit 2 | Bluetooth       : KAPALI [0]
Bit 3 | Kamera          : KAPALI [0]
Bit 4 | Mikrofon        : KAPALI [0]
Bit 5 | GPS             : KAPALI [0]
Bit 6 | NFC             : KAPALI [0]
Bit 7 | Ucak Modu       : KAPALI [0]
==================================================

--- KONTROL MENUSU ---
1 - Durumlari Gor
2 - Bir Ozelligi Ac
3 - Bir Ozelligi Kapat
4 - Bir Ozelligi Tersine Cevir
0 - Cikis
Seciminiz (0-4): 2
Islem yapilacak donanim bit numarasini girin (0-7): 3

>> Kamera (Bit 3) ACILDI.

==================================================
GUNCEL BAYT DURUMU : 00001000  (Onluk Gosterim: 8)
==================================================
Bit Indeksi :  7   6   5   4   3   2   1   0
Bit Degeri  : [0] [0] [0] [0] [1] [0] [0] [0] 
--------------------------------------------------
Bit 0 | Guc             : KAPALI [0]
Bit 1 | Wi-Fi           : KAPALI [0]
Bit 2 | Bluetooth       : KAPALI [0]
Bit 3 | Kamera          : ACIK  [1]
Bit 4 | Mikrofon        : KAPALI [0]
Bit 5 | GPS             : KAPALI [0]
Bit 6 | NFC             : KAPALI [0]
Bit 7 | Ucak Modu       : KAPALI [0]
==================================================

--- KONTROL MENUSU ---
1 - Durumlari Gor
2 - Bir Ozelligi Ac
3 - Bir Ozelligi Kapat
4 - Bir Ozelligi Tersine Cevir
0 - Cikis
Seciminiz (0-4): 0
Panel kapatiliyor. Iyi calismalar!

```

---

## Proje Sunumu

Konu anlatım sunumu ana dizindeki [sunum.pdf](sunum.pdf) dosyasında yer almaktadır.
