# BLM101 - Bilgisayar Mühendisliğine Giriş Dönem Projesi
# Konu: Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler

# 8 farklı cihaz özelliğinini bit pozisyonlarına (0'dan 7'ye) göre tanımlıyoruz.
# Bu tanımlamayı yaparken liste mantığı ile ilerleyecez
CIHAZ_OZELLIGI = [
    "Guc",           # 0. Bit (2^0 = 1)
    "Wi-Fi",         # 1. Bit (2^1 = 2)
    "Bluetooth",     # 2. Bit (2^2 = 4)
    "Kamera",        # 3. Bit (2^3 = 8)
    "Mikrofon",      # 4. Bit (2^4 = 16)
    "GPS",           # 5. Bit (2^5 = 32)
    "NFC",           # 6. Bit (2^6 = 64)
    "Ucak Modu"      # 7. Bit (2^7 = 128)
]


def ozelligi_goster(durum):
    
    #Mevcut 8-bitlik tamsayıyı ikilik (binary) formata çevirir,
    #bit kutucuklarını ve her özelliğini açık/kapalı durumunu ekrana basar.
    
    # Sayıyı başına 0 ekleyerek 8 haneli ikilik metne çevirir (Örn: 12 -> '00001100')
    ikilik_gorunum = format(durum, '08b')

    print("\n" + "=" * 50)
    print(f"GUNCEL BAYT DURUMU : {ikilik_gorunum}  (Onluk Gosterim: {durum})")
    print("=" * 50)

    # Bit kutucuklarını en soldan en sağa doğru çizdiriyoruz
    print("Bit Indeksi :  7   6   5   4   3   2   1   0")
    
    kutucuklar = ""                     #değişene başlangıçta değer vermemiz gerektiği için boş bir veri veriyoruz.
    for r in ikilik_gorunum:            # "r" burda bit'i temsil ediyor.
        kutucuklar = kutucuklar + f"[{r}] "
        
    print(f"Bit Degeri  : {kutucuklar}")
    print("-" * 50)

    # 0'dan 7'ye kadar her özelliğin ilgili bitini okuyup durumunu yazdırıyoruz
    for i in range(8):
        # i. biti en sağa kaydırıp (>>) 1 ile AND (&) işlemine sokarak değerini (0 veya 1) buluyoruz
        bit_degeri = (durum >> i) & 1
        
        if bit_degeri == 1:
            durum_metni = "ACIK  [1]"
        else:
            durum_metni = "KAPALI [0]"
            
        print(f"Bit {i} | {CIHAZ_OZELLIGI[i]:<15} : {durum_metni}") #":<" ile hepsinin aynı hizada olmasını saglıyorum. 

    print("=" * 50 + "\n")


def ozellik_ac(durum, bit_indeksi):
    
    #Bitwise OR operatörü kullanarak seçilen biti 1 yapar.
    #Diğer bitlerin mevcut durumunu değiştirmez.
  
    Islem_biti = 1 << bit_indeksi  # 1 sayısını bit_indeksi kadar sola kaydırarak maske üretir
    yeni_durum = durum | Islem_biti
    return yeni_durum


def ozellik_kapat(durum, bit_indeksi):
    
    #Bitwise AND ve NOT operatörlerini kullanarak seçilen biti 0 yapar.
   
    Islem_biti = ~(1 << bit_indeksi)  # Hedef bit 0, diğer tüm bitler 1 olan ters maske üretir
    yeni_durum = durum & Islem_biti
    return yeni_durum


def ozellik_tersine_cevir(durum, bit_indeksi):
    
    #Bitwise XOR operatörü kullanarak seçilen bit 1 ise 0, 0 ise 1 yapar.
    
    Islem_biti = 1 << bit_indeksi
    yeni_durum = durum ^ Islem_biti
    return yeni_durum


def bit_indeksi_al():
    
    #Kullanıcıdan 0 ile 7 arasında geçerli bir bit numarası alır.
    #Hatalı girişlerde programın çökmesini engeller.
   
    while True:
        try:
            indeks = int(input("Islem yapilacak donanim bit numarasini girin (0-7): "))
            if 0 <= indeks <= 7:
                return indeks
            else:
                print("Hata: Lutfen 0 ile 7 arasinda bir sayi girin!")
        except ValueError:
            print("Hata: Gecersiz giris! Lutfen sadece tam sayi girin.")


def ana_menu():
   # Programın ana kontrol döngüsüdür. Kullanici cikiş yapana kadar menüyü gösterir.
    
    # Başlangıçta tüm donanımlar kapalıdır (İkilik: 00000000)
    ozeliik_durumu = 0

    print("Sanal Donanim Durum Paneli Baslatildi.")
    # İlk açılışta başlangıç durumunu ekranda gösterelim
    ozelligi_goster(ozeliik_durumu)

    while True:
        print("--- KONTROL MENUSU ---")
        print("1 - Durumlari Gor")
        print("2 - Bir Ozelligi Ac")
        print("3 - Bir Ozelligi Kapat")
        print("4 - Bir Ozelligi Tersine Cevir")
        print("0 - Cikis")

        secim = input("Seciminiz (0-4): ").strip()

        if secim == "1":
            ozelligi_goster(ozeliik_durumu)

        elif secim == "2":
            bit_no = bit_indeksi_al()
            ozeliik_durumu = ozellik_ac(ozeliik_durumu, bit_no)
            print(f"\n>> {CIHAZ_OZELLIGI[bit_no]} (Bit {bit_no}) ACILDI.")
            ozelligi_goster(ozeliik_durumu)

        elif secim == "3":
            bit_no = bit_indeksi_al()
            ozeliik_durumu = ozellik_kapat(ozeliik_durumu, bit_no)
            print(f"\n>> {CIHAZ_OZELLIGI[bit_no]} (Bit {bit_no}) KAPATILDI.")
            ozelligi_goster(ozeliik_durumu)

        elif secim == "4":
            bit_no = bit_indeksi_al()
            ozeliik_durumu = ozellik_tersine_cevir(ozeliik_durumu, bit_no)
            print(f"\n>> {CIHAZ_OZELLIGI[bit_no]} (Bit {bit_no}) DURUMU TERSINE CEVRILDI.")
            ozelligi_goster(ozeliik_durumu)

        elif secim == "0":
            print("Panel kapatiliyor. Iyi calismalar!")
            break

        else:
            print("\nHata: Gecersiz menu secimi! Lutfen 0 ile 4 arasinda bir deger girin.\n")


# Program doğrudan çalıştırıldığında ana_menu() fonksiyonunu başlatır
if __name__ == "__main__":
    ana_menu()