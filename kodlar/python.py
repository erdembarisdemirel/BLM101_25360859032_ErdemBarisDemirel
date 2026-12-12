"""PPM (P3) formatında piksel sanatı üretici."""


def sayi_al(mesaj, en_az, en_cok):
    """Kullanıcıdan belirtilen aralıkta bir tam sayı alır."""
    while True:
        try:
            sayi = int(input(mesaj))
            if en_az <= sayi <= en_cok:
                return sayi
        except ValueError:
            pass
        print(f"Lütfen {en_az} ile {en_cok} arasında bir tam sayı girin.")


def renk_al(ad):
    """Bir rengin R, G, B değerlerini alır."""
    print(f"\n{ad} (her değer 0-255)")
    r = sayi_al("  Kırmızı (R): ", 0, 255)
    g = sayi_al("  Yeşil   (G): ", 0, 255)
    b = sayi_al("  Mavi    (B): ", 0, 255)
    return (r, g, b)


def satranc(x, y, renk1, renk2, kare):
    """x // kare ve y // kare, pikselin hangi karede olduğunu verir."""
    if (x // kare + y // kare) % 2 == 0:
        return renk1
    return renk2


def cizgili(y, yukseklik, renkler):
    """Resmi, renk sayısı kadar yatay şeride böler."""
    serit = y * len(renkler) // yukseklik
    return renkler[serit]


def gradyan(x, genislik, renk1, renk2):
    """Soldan sağa renk1'den renk2'ye geçiş (doğrusal interpolasyon)."""
    oran = x / (genislik - 1) if genislik > 1 else 0
    return tuple(round(a + (b - a) * oran) for a, b in zip(renk1, renk2))


def ppm_yaz(dosya_adi, genislik, yukseklik, olcek, piksel_rengi):
    """Başlığı ve pikselleri dosyaya yazar.

    olcek: her mantıksal piksel olcek x olcek boyutunda çizilir.
    """
    with open(dosya_adi, "w") as dosya:
        dosya.write("P3\n")
        dosya.write(f"{genislik * olcek} {yukseklik * olcek}\n")
        dosya.write("255\n")

        for y in range(yukseklik * olcek):
            for x in range(genislik * olcek):
                r, g, b = piksel_rengi(x // olcek, y // olcek)
                dosya.write(f"{r} {g} {b}\n")


def main():
    print("=== PPM Piksel Sanatı Üretici ===")
    print("1 - Satranç tahtası")
    print("2 - Çizgili bayrak")
    print("3 - İki renk arası gradyan")
    secim = sayi_al("Seçiminiz: ", 1, 3)

    genislik = sayi_al("Genişlik (piksel): ", 1, 500)
    yukseklik = sayi_al("Yükseklik (piksel): ", 1, 500)
    olcek = sayi_al("Büyütme katsayısı (1-20): ", 1, 20)

    if secim == 1:
        kare = sayi_al("Bir karenin kenarı (piksel): ", 1, min(genislik, yukseklik))
        renk1 = renk_al("1. renk")
        renk2 = renk_al("2. renk")

        def piksel_rengi(x, y):
            return satranc(x, y, renk1, renk2, kare)

    elif secim == 2:
        adet = sayi_al("Şerit sayısı: ", 1, min(10, yukseklik))
        renkler = [renk_al(f"{i + 1}. şerit rengi") for i in range(adet)]

        def piksel_rengi(x, y):
            return cizgili(y, yukseklik, renkler)

    else:
        renk1 = renk_al("Başlangıç rengi")
        renk2 = renk_al("Bitiş rengi")

        def piksel_rengi(x, y):
            return gradyan(x, genislik, renk1, renk2)

    dosya_adi = "desen.ppm"
    ppm_yaz(dosya_adi, genislik, yukseklik, olcek, piksel_rengi)
    print(f"\n{dosya_adi} oluşturuldu.")


if __name__ == "__main__":
    main()
