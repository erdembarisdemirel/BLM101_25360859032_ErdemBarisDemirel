## Öğrenci Bilgileri
- **Ad:** Erdem Barış
- **Soyad:** Demirel
- **Öğrenci Numarası:** 25360859032
  
## Proje Konusu: 
Görsel Veri Temsili ve Piksel Sanatı (RGB & Bitmap)

## Kurulum ve Çalıştırma
- Gereken sürüm: Python 3.6 veya üstü
- Çalıştırmak için: `python src/proje.py`
- Program `desen.ppm` dosyasını, komutun çalıştırıldığı klasörde oluşturur.
  
## Proje ve Algoritma Açıklaması

### Mimari
Program tek dosyadan oluşuyor ve fonksiyonlar kullanilmistir:
girdi alma,renk hesaplama,dosya yazma ve ana fonksiyon.

### Fonksiyonlar
| Fonksiyon | Amacı |
|---|---|
| `sayiAl` | Belirtilen aralıkta tam sayı alır |
| `renkAl` | Bir rengin R, G, B değerlerini alır |
| `satranc` | Satranç deseninde pikselin rengini bulur |
| `cizgili` | Pikselin hangi şeritte olduğunu bulur |
| `gradyan` | İki renk arasındaki ara rengi hesaplar |
| `ppm_yaz` | Başlığı ve pikselleri dosyaya yazar |
| `main` | Programın akışını yönetir |

### Çalışma Mantığı
1. Kullanıcı desen, boyut, büyütme ve renk bilgilerini girer.
2. Seçilen desene göre `piksel_rengi` fonksiyonu tanımlanır.
3. İç içe iki döngü her pikseli gezer ve rengini hesaplar.
4. Sonuç P3 formatında `desen.ppm` dosyasına yazılır.

### Algoritmalar
- **Satranç:** `(x // kare + y // kare) % 2` ile renk seçilir.
- **Çizgili:** `y * şerit_sayısı // yükseklik` şerit numarasını verir.
- **Gradyan:** `a + (b - a) * oran` ile ara renk hesaplanır.
  
