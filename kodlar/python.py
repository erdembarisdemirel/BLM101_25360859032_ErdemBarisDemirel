# Kullanicidan belirtilen aralikta tam sayi almak icin fonksiyon
def sayiAl(deger, enAz, enCok):
    while True:
        cevap = input(deger)  

        # Girilen degerin sadece rakamlardan olusup olusmadigina bakiyoruz
        if cevap.isdecimal():  # isdecimal() metnin sadece rakam olup olmadigini kontrol eder
            sayi = int(cevap)  
            if enAz <= sayi <= enCok:
                return sayi
            else:
                print(f"Lutfen {enAz} ile {enCok} arasinda bir sayi giriniz.")  
        else:
            print("Lutfen gecerli bir sayi giriniz.")


# Kullanicidan R, G, B renk kodlarini alan fonksiyon
def renkAl(isim):
    print(f"\n{isim} (her deger 0-255)")
    r = sayiAl("Kirmizi (R): ", 0, 255)
    g = sayiAl("Yesil   (G): ", 0, 255)
    b = sayiAl("Mavi    (B): ", 0, 255)
    return (r, g, b)


# Satranc tahtasi deseni icin pikselin rengini hesaplar
def satranc(x, y, renk1, renk2, kare):
    # Tam bolme ile hangi karede oldugumuzu bulup satir ve sutunu topluyoruz
    if (x // kare + y // kare) % 2 == 0:
        return renk1
    else:
        return renk2


# Cizgili bayrak deseni icin satirin hangi seride dustugunu bulur
def cizgili(y, yukseklik, renkler):
    serit = y * len(renkler) // yukseklik  # len() listedeki toplam renk sayisini verir
    return renkler[serit]


# Iki renk arasinda yatay gecis (gradyan) rengini hesaplar
def gradyan(x, genislik, renk1, renk2):
    # Genislik 1 ise sifira bolme hatasi olmamasi icin orani 0 yapiyoruz
    if genislik > 1:
        oran = x / (genislik - 1)
    else:
        oran = 0

    # Kirmizi, yesil ve mavi icin ara degerleri bulup yuvarliyoruz
    r = round(renk1[0] + (renk2[0] - renk1[0]) * oran)  # round() ondalikli sayiyi en yakin tam sayiya yuvarlar
    g = round(renk1[1] + (renk2[1] - renk1[1]) * oran)
    b = round(renk1[2] + (renk2[2] - renk1[2]) * oran)
    return (r, g, b)


# Hesaplanan pikselleri PPM formatinda dosyaya yazan fonksiyon
def ppmYaz(dosyaAdi, genislik, yukseklik, olcek, secim, renkler, kare):
    dosya = open(dosyaAdi, "w")  

    # PPM (P3) dosya basligi bilgileri
    dosya.write("P3\n")  
    dosya.write(f"{genislik * olcek} {yukseklik * olcek}\n")
    dosya.write("255\n")

    # Resmin tum satir ve sutunlarini tek tek geziyoruz
    for y in range(yukseklik * olcek):  # range() 0'dan baslayip belirtilen sayiya kadar sayi uretir
        for x in range(genislik * olcek):
            # Buyutme katsayisina gore gercek koordinati buluyoruz
            gercekX = x // olcek
            gercekY = y // olcek

            if secim == 1:
                r, g, b = satranc(gercekX, gercekY, renkler[0], renkler[1], kare)
            elif secim == 2:
                r, g, b = cizgili(gercekY, yukseklik, renkler)
            else:
                r, g, b = gradyan(gercekX, genislik, renkler[0], renkler[1])

            dosya.write(f"{r} {g} {b}\n")

    dosya.close()  # close() acik olan dosyayi kapatir ve kaydeder


# Programin akisini yoneten ana fonksiyon
def main():
    print("--- PPM Piksel Sanati Uretici ---")
    print("1 - Satranc tahtasi")
    print("2 - Cizgili bayrak")
    print("3 - Iki renk arasi gradyan")
    secim = sayiAl("Seciminiz: ", 1, 3)

    genislik = sayiAl("Genislik (piksel): ", 1, 500)
    yukseklik = sayiAl("Yukseklik (piksel): ", 1, 500)
    olcek = sayiAl("Buyutme katsayisi (1-20): ", 1, 20)

    renkler = []
    kare = 1

    # Secilen desene gore gerekli renkleri ve boyutlari aliyoruz
    if secim == 1:
        kare = sayiAl("Bir karenin kenari (piksel): ", 1, min(genislik, yukseklik))  # min() iki sayidan kucuk olani secer
        renkler.append(renkAl("1. renk"))  # append() listenin sonuna yeni eleman ekler
        renkler.append(renkAl("2. renk"))

    elif secim == 2:
        adet = sayiAl("Serit sayisi: ", 1, min(10, yukseklik))
        for i in range(adet):
            renk = renkAl(f"{i + 1}. serit rengi")
            renkler.append(renk)

    else:
        renkler.append(renkAl("Baslangic rengi"))
        renkler.append(renkAl("Bitis rengi"))

    dosyaAdi = "desen.ppm"
    ppmYaz(dosyaAdi, genislik, yukseklik, olcek, secim, renkler, kare)
    print(f"\n{dosyaAdi} olusturuldu.")

main()
