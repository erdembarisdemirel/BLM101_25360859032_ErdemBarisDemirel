## Öğrenci Bilgileri
- **Ad:** Erdem Barış
- **Soyad:** Demirel
- **Öğrenci Numarası:** 25360859032
  
## Proje Konusu: 
Görsel Veri Temsili ve Piksel Sanatı (RGB & Bitmap)

## Kurulum ve Çalıştırma
- Gereken sürüm: Python 3.6 veya üstü
- Çalıştırmak için: python src/proje.py
- Program desen.ppm dosyasını, komutun çalıştırıldığı klasörde oluşturur.
  
## Proje ve Algoritma Açıklaması

### Mimari
Program tek dosyadan oluşuyor ve fonksiyonlar kullanilmistir:
girdi alma,renk hesaplama,dosya yazma ve ana fonksiyon.

### Fonksiyonlar
 Fonksiyon  Amacı 
- sayiAl  = Belirtilen aralıkta tam sayı alır 
- satranc = Satranç deseninde pikselin rengini bulur 
- cizgili = Pikselin hangi şeritte olduğunu bulur 
- gradyan = İki renk arasındaki ara rengi hesaplar 
- ppm_yaz = Başlığı ve pikselleri dosyaya yazar 
- main    = Programın akışını yönetir 

### Çalışma Mantığı
1. Kullanıcı desen, boyut, büyütme ve renk bilgilerini girer.
2. Seçilen desene göre piksel_rengi fonksiyonu tanımlanır.
3. İç içe iki döngü her pikseli gezer ve rengini hesaplar.
4. Sonuç P3 formatında desen.ppm dosyasına yazılır.

### Algoritmalar
- **Satranç:** Oncelikle kareyi buluruz kare boyutu 2 ise 0 ve 1.noktalar ilk karede 2 ve 3.noktalar ikinci karededir ve bunu bulmayi sadece tam bolme verir.
- Her karenin sütun numarasıyla satır numarasını topluyoruz.
- Cift mi tek mi diye kontrol ediyoruz.
- Ciftlere 1.rengi teklere 2.rengi verince desenimiz olusuyor.
    
- **Çizgili:** Kaç şerit olacağını ve her şeridin rengini al.
- Renkleri sırayla bir listeye koy.
- Resmi satır satır gez.
- Her satırın hangi şeride düştüğünü hesapla.
- O satırdaki bütün noktaları listedeki o renge boya.
 
- **Gradyan:** a + (b - a) * oran ile ara renk hesaplanır.
- Başlangıç ve bitiş rengini al.
- Resmi satır satır, her satırda da nokta nokta gez.
- Noktanın ne kadar sağda olduğunu hesapla:
- Kırmızı, yeşil ve mavi için ayrı ayrı ara değeri bul:
- Noktayı bu renge boya.
  
