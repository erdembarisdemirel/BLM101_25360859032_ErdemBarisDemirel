## Öğrenci Bilgileri

- **Ad:** Erdem Barış
- **Soyad:** Demirel
- **Öğrenci Numarası:** 25360859032

## Proje Konusu

**Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu)**

8 farklı donanımın açık/kapalı durumu tek bir 8 bitlik tamsayıda tutulur ve bit düzeyinde işlemlerle yönetilir.

## Kurulum ve Çalıştırma

- **Gereken sürüm:** Python 3.6 veya üstü
- **Çalıştırmak için:** `python src/proje.py`
- Ek kütüphane kurulmasına gerek yoktur.

## Proje ve Algoritma Açıklaması

### Mimari

Program tek dosyadan oluşur. Üç ana parçası vardır:

- `donanimlar` listesi: donanım adlarını bit sırasına göre tutar.
- `durum` değişkeni: tüm donanımların durumunu tutar, başlangıçta `0` (`00000000`) değerindedir.
- `durumYazdir` fonksiyonu ve menü döngüsü: çıktıyı ve kullanıcı işlemlerini yönetir.

| Bit | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| Donanım | NFC | GPS | Hoparlor | Mikrofon | Kamera | Bluetooth | Wi-Fi | Guc |

### Fonksiyonlar

Kodda tanımlanan tek fonksiyon `durumYazdir(sayi)` fonksiyonudur.

- **Amacı:** Donanımların güncel durumunu ekrana tablo halinde yazdırmak.
- **Parametresi:** `sayi`, donanım durumlarını tutan tamsayıdır.
- **İkiliğe çevirme:** 8 kez dönen döngüde sayının 2’ye bölümünden kalanı alıp metnin başına ekler.
- **Tabloyu yazdırma:** Donanım başlıklarını ve her bitin değerini kutucuklar içinde gösterir.
- **Sonuç:** En altta ikilik ve onluk değeri yazar. Değer döndürmez ve `durum` değişkenini değiştirmez.

Kodda kullanılan hazır Python fonksiyonları:

| Fonksiyon | Amacı |
|---|---|
| `print()` | Ekrana yazı yazdırır |
| `input()` | Kullanıcıdan seçim ve bit numarası alır |
| `range()` | Döngünün dönüş aralığını belirler |
| `str()` | Sayıyı metne çevirir |
| `int()` | Girilen metni tamsayıya çevirir |
| `isdigit()` | Girişin rakamlardan oluşup oluşmadığını kontrol eder (metin metodu) |

### Çalışma Mantığı

1. Program tüm donanımları kapalı kabul ederek başlar.
2. `while True` döngüsü menüyü gösterir ve seçim alır.
3. `1` seçilirse açık donanımlar ve güncel tablo yazdırılır.
4. `2`, `3` veya `4` seçilirse bit numarası (0-7) istenir ve işlem uygulanır.
5. Her değiştirme işleminden sonra güncel tablo yazdırılır.
6. `0` seçilirse program kapanır. Hatalı girişlerde uyarı verilir.

### Algoritmalar

**Maske oluşturma:** `maske = 1 << bit` ifadesi, yalnızca seçilen biti 1 olan sayıyı üretir.

**Açma (OR):** `durum = durum | maske`
- Seçilen bit 1 olur, diğer bitler değişmez.

**Kapatma (AND ve NOT):** `durum = durum & (~maske)`
- `~maske` maskeyi ters çevirir.
- AND işlemiyle yalnızca seçilen bit 0 olur.

**Tersine çevirme (XOR):** `durum = durum ^ maske`
- Bit açıksa kapanır, kapalıysa açılır.

**Kontrol (AND):** `durum & (1 << i)`
- Sonuç 0 değilse `i` numaralı donanım açıktır.

**İkiliğe çevirme:**
- Sayının 2’ye bölümünden kalan alınır.
- Kalan, ikilik metnin başına eklenir.
- Sayı 2’ye tam bölünür.
- Bu işlem 8 kez tekrarlanır.
  
