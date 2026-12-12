
def sayiAl(deger, enAz, enCok):
    while True:
        cevap = input(deger)

        if cevap.isdecimal():
            sayi = int(cevap)
            if enAz <= sayi <= enCok:
                return sayi
            else:
                print(f"Lutfen {enAz} ile {enCok} arasinda bir sayi giriniz.")
        else:
            print("Lutfen gecerli bir sayi giriniz.")


def renkAl(isim):
    print(f"\n{isim} (her deger 0-255)")
    r = sayiAl("Kirmizi (R): ", 0, 255)
    g = sayiAl("Yesil   (G): ", 0, 255)
    b = sayiAl("Mavi    (B): ", 0, 255)
    return (r, g, b)


def satranc(x, y, renk1, renk2, kare):
    if (x // kare + y // kare) % 2 == 0:
        return renk1
    else:
        return renk2


def cizgili(y, yukseklik, renkler):
    serit = y * len(renkler) // yukseklik
    return renkler[serit]


def gradyan(x, genislik, renk1, renk2):
    if genislik > 1:
        oran = x / (genislik - 1)
    else:
        oran = 0

    r = round(renk1[0] + (renk2[0] - renk1[0]) * oran)
    g = round(renk1[1] + (renk2[1] - renk1[1]) * oran)
    b = round(renk1[2] + (renk2[2] - renk1[2]) * oran)
    return (r, g, b)


def ppmYaz(dosyaAdi, genislik, yukseklik, olcek, secim, renkler, kare):
    dosya = open(dosyaAdi, "w")
    dosya.write("P3\n")
    dosya.write(f"{genislik * olcek} {yukseklik * olcek}\n")
    dosya.write("255\n")

    for y in range(yukseklik * olcek):
        for x in range(genislik * olcek):
            gercekX = x // olcek
            gercekY = y // olcek

            if secim == 1:
                r, g, b = satranc(gercekX, gercekY, renkler[0], renkler[1], kare)
            elif secim == 2:
                r, g, b = cizgili(gercekY, yukseklik, renkler)
            else:
                r, g, b = gradyan(gercekX, genislik, renkler[0], renkler[1])

            dosya.write(f"{r} {g} {b}\n")

    dosya.close()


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

    if secim == 1:
        kare = sayiAl("Bir karenin kenari (piksel): ", 1, min(genislik, yukseklik))
        renkler.append(renkAl("1. renk"))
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
