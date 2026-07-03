def kisi_bulundu(ad, soyad, kisiler):
    # Para yükleme, kişi silme ve öğrencilik durumu güncelleme
    # fonksiyonlarında kişi bulma işlemi yapıldığı için ayrı fonksiyon oluşturuldu.
    for veriler in kisiler:
        if veriler[0] == ad and veriler[1] == soyad:
            return True
    return False


def kisi_ekle():
    try:
        ad = input("Kişinin adını girin: ")
        soyad = input("Kişinin soyadını girin: ")
        yas = input("Kişinin yaşını girin: ")
        bakiye = input("Kişinin bakiyesini girin: ")
        ogrenci = input("Kişi öğrenci mi? (E/H): ")

        kisi = (ad, soyad, yas, bakiye, ogrenci)

        with open("elkart_verileri.txt", "a", encoding="utf-8") as dosya:
            dosya.write(",".join(kisi) + "\n")

        print("Kişi başarıyla eklendi.")

    except Exception as hata:
        print("Hata oluştu:", str(hata))


def para_yukle():
    try:
        ad = input("Para yüklemek istediğiniz kişinin adını girin: ")
        soyad = input("Para yüklemek istediğiniz kişinin soyadını girin: ")
        miktar = float(input("Yüklemek istediğiniz miktarı girin: "))

        kisiler = []

        with open("elkart_verileri.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                satir = satir.strip()
                veriler = satir.split(",")
                kisiler.append(veriler)

        kisi_bulundu_degeri = kisi_bulundu(ad, soyad, kisiler)

        if kisi_bulundu_degeri:
            with open("elkart_verileri.txt", "w", encoding="utf-8") as dosya:
                for veriler in kisiler:
                    if veriler[0] == ad and veriler[1] == soyad:
                        yeni_bakiye = float(veriler[3]) + miktar
                        veriler[3] = str(yeni_bakiye)

                    dosya.write(",".join(veriler) + "\n")

            print("Para yükleme işlemi tamamlandı.")

        else:
            print("Kişi bulunamadı.")

    except Exception as hata:
        print("Hata oluştu:", str(hata))


def kisi_listele():
    try:
        with open("elkart_verileri.txt", "r", encoding="utf-8") as dosya:
            veriler = dosya.readlines()

            if veriler:
                for satir in veriler:
                    satir = satir.strip()
                    ad, soyad, yas, bakiye, ogrenci = satir.split(",")

                    if ogrenci.lower() == "e":
                        ogrencilik_durumu = "Öğrenci"
                    else:
                        ogrencilik_durumu = "Yetişkin"

                    print(
                        "Ad: {}  Soyad: {}  Yaş: {}  Bakiye: {}  "
                        "Öğrencilik Durumu: {}".format(
                            ad,
                            soyad,
                            yas,
                            bakiye,
                            ogrencilik_durumu
                        )
                    )

            else:
                print("Hiçbir kişi bulunamadı.")

    except Exception as hata:
        print("Hata oluştu:", str(hata))


def kisi_sil():
    try:
        ad = input("Kişinin adını girin: ")
        soyad = input("Kişinin soyadını girin: ")

        kisiler = []

        with open("elkart_verileri.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                satir = satir.strip()
                veriler = satir.split(",")
                kisiler.append(veriler)

        kisi_bulundu_degeri = kisi_bulundu(ad, soyad, kisiler)

        if kisi_bulundu_degeri:
            with open("elkart_verileri.txt", "w", encoding="utf-8") as dosya:
                for veriler in kisiler:
                    if veriler[0] == ad and veriler[1] == soyad:
                        continue

                    dosya.write(",".join(veriler) + "\n")

            print("Kişi başarıyla silindi.")

        else:
            print("Kişi bulunamadı.")

    except Exception as hata:
        print("Hata oluştu:", str(hata))


def ogrencilik_durumu_guncelle():
    try:
        ad = input(
            "Öğrencilik durumunu güncellemek istediğiniz kişinin adını girin: "
        )
        soyad = input(
            "Öğrencilik durumunu güncellemek istediğiniz kişinin soyadını girin: "
        )

        kisiler = []

        with open("elkart_verileri.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                satir = satir.strip()
                veriler = satir.split(",")
                kisiler.append(veriler)

        kisi_bulundu_degeri = kisi_bulundu(ad, soyad, kisiler)

        if kisi_bulundu_degeri:
            with open("elkart_verileri.txt", "w", encoding="utf-8") as dosya:
                for veriler in kisiler:
                    if veriler[0] == ad and veriler[1] == soyad:
                        yeni_ogrencilik_durumu = input(
                            "Yeni öğrencilik durumu (E/H): "
                        )
                        veriler[4] = yeni_ogrencilik_durumu

                    dosya.write(",".join(veriler) + "\n")

            print("Öğrencilik durumu güncellendi.")

        else:
            print("Kişi bulunamadı.")

    except Exception as hata:
        print("Hata oluştu:", str(hata))


def ogrenci_listesi():
    try:
        ogrenciler = []

        with open("elkart_verileri.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                satir = satir.strip()
                veriler = satir.split(",")

                if veriler[4].lower() == "e":
                    ogrenciler.append(veriler)

        if ogrenciler:
            print("Öğrenci Listesi:")

            for ogrenci in ogrenciler:
                print("{} {}".format(ogrenci[0], ogrenci[1]))

        else:
            print("Öğrenci bulunamadı.")

    except Exception as hata:
        print("Hata oluştu:", str(hata))


def yetiskin_listesi():
    try:
        yetiskinler = []

        with open("elkart_verileri.txt", "r", encoding="utf-8") as dosya:
            for satir in dosya:
                satir = satir.strip()
                veriler = satir.split(",")

                if veriler[4].lower() == "h":
                    yetiskinler.append(veriler)

        if yetiskinler:
            print("Yetişkin Listesi:")

            for yetiskin in yetiskinler:
                print("{} {}".format(yetiskin[0], yetiskin[1]))

        else:
            print("Yetişkin bulunamadı.")

    except Exception as hata:
        print("Hata oluştu:", str(hata))


def program_kapat():
    print("El Kartı Otomasyonu kapatılıyor...")
    exit()


def ana_menu():
    while True:
        print("-------------------")
        print("---El Kartı Otomasyonu---")
        print("1. Kişi Ekleme")
        print("2. Para Yükleme")
        print("3. Kişi Listeleme")
        print("4. Kişi Silme")
        print("5. Öğrencilik Durumu Güncelleme")
        print("6. Yetişkin Listesi")
        print("7. Öğrenci Listesi")
        print("8. Programı Kapat")

        secim = input("Bir işlem seçin: ")

        if secim == "1":
            kisi_ekle()

        elif secim == "2":
            para_yukle()

        elif secim == "3":
            kisi_listele()

        elif secim == "4":
            kisi_sil()

        elif secim == "5":
            ogrencilik_durumu_guncelle()

        elif secim == "6":
            yetiskin_listesi()

        elif secim == "7":
            ogrenci_listesi()

        elif secim == "8":
            program_kapat()

        else:
            print("Geçersiz işlem! Lütfen tekrar deneyin.")


ana_menu()