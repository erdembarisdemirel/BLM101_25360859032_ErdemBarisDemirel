donanimlar = ["Guc", "Wi-Fi", "Bluetooth", "Kamera", "Mikrofon", "Hoparlor", "GPS", "NFC"]
durum = 0

def durumYazdir(sayi):
    # sayiyi 8 bitlik ikilik hale cevirme
    ikilik = ""
    gecici = sayi
    for i in range(8):
        kalan = gecici % 2
        ikilik = str(kalan) + ikilik
        gecici = gecici // 2

    print("\n+-------+-------+-------+-------+-------+-------+-------+-------+")
    print("| 7:NFC | 6:GPS | 5:Hop | 4:Mik | 3:Kam | 2:BT  | 1:WiF | 0:Guc |")
    print("+-------+-------+-------+-------+-------+-------+-------+-------+")
    
    kutular = "|"
    for ch in ikilik:
        kutular = kutular + "   " + ch + "   |"
    print(kutular)
    print("+-------+-------+-------+-------+-------+-------+-------+-------+")
    print("Ikilik:", ikilik, "-> Decimal:", sayi)


while True:
    print("\n1- Durumlari Gor")
    print("2- Bir Ozelligi Ac")
    print("3- Bir Ozelligi Kapat")
    print("4- Bir Ozelligi Tersine Cevir")
    print("0- Cikis")
    
    secim = input("Secim: ")

    if secim == "1":
        print("\nAcik donanimlar:")
        sayac = 0
        for i in range(8):
            if (durum & (1 << i)) != 0:
                print(i, "-", donanimlar[i])
                sayac += 1
        if sayac == 0:
            print("Hepsi kapali.")
        durumYazdir(durum)

    elif secim == "2" or secim == "3" or secim == "4":
        for i in range(8):
            print(i, ":", donanimlar[i])
        
        giris = input("Bit numarasi (0-7): ")
        if giris.isdigit() and 0 <= int(giris) <= 7:
            bit = int(giris)
            maske = 1 << bit
            
            if secim == "2":
                durum = durum | maske
                print(donanimlar[bit], "acildi.")
            elif secim == "3":
                durum = durum & (~maske)
                print(donanimlar[bit], "kapatildi.")
            elif secim == "4":
                durum = durum ^ maske
                print(donanimlar[bit], "tersine cevrildi.")
                
            durumYazdir(durum)
        else:
            print("Yanlis bit numarasi girdiniz.")

    elif secim == "0":
        break
    else:
        print("Hatali secim.")
