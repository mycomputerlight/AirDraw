# AirDrawBasic 🖐️

**El Hareketleriyle Kontrol Edilen Akıllı Dijital Tahta**

AirDrawBasic, Python kullanılarak geliştirilen ve el hareketleri aracılığıyla dijital bir tuval üzerinde çizim yapılmasını sağlayan bir görüntü işleme projesidir.

Proje kapsamında OpenCV ve MediaPipe kullanılarak kamera üzerinden el takibi gerçekleştirilmekte ve belirli el hareketleri farklı çizim modlarına dönüştürülmektedir.

## 🚀 Kullanılan Teknolojiler

- Python
- OpenCV
- MediaPipe
- NumPy

## ✨ Mevcut Özellikler

- Webcam üzerinden gerçek zamanlı görüntü alma
- MediaPipe ile el ve parmak takibi
- İşaret parmağı ile ekranda çizim yapma
- El hareketleriyle kalem moduna geçme
- İki parmak hareketiyle silgi moduna geçme
- Açık el ve yumruk hareketleriyle bekleme moduna geçme
- Silgi boyutunu ayarlama
- Ekranda aktif modun adını gösterme
- Klavyeden `C` tuşuyla tuvali temizleme
- `ESC` tuşuyla uygulamadan çıkma

## 🖐️ El Hareketleri

| El Hareketi | İşlev |
|---|---|
| Yalnızca işaret parmağı açık | Kalem Modu |
| İşaret ve orta parmak açık | Silgi Modu |
| Dört parmak açık | Bekleme Modu |
| Yumruk | Bekleme Modu |

## ⌨️ Klavye Kontrolleri

| Tuş | İşlev |
|---|---|
| C | Tuvali temizle |
| ESC | Uygulamadan çık |

## ⚙️ Kurulum

Projeyi bilgisayarınıza indirin:

```bash
git clone https://github.com/mycomputerlight/AirDraw.git
```

Proje klasörüne girin:

```bash
cd AirDraw/AirDrawBasic
```

Sanal ortam oluşturun:

```bash
python -m venv .venv
```

Sanal ortamı etkinleştirin (Windows):

```bash
.venv\Scripts\activate
```

Gerekli kütüphaneleri yükleyin:

```bash
pip install opencv-python numpy mediapipe
```

MediaPipe el takibi için kullanılan `hand_landmarker.task` model dosyasının proje ana dizininde bulunması gerekir.

## ▶️ Çalıştırma

```bash
python main.py
```

Webcam açıldıktan sonra el hareketlerinizi kullanarak çizim yapmaya başlayabilirsiniz.

## 📌 Geliştirme Süreci

Bu proje, Python ile görüntü işleme ve bilgisayarlı görü konularında pratik kazanmak amacıyla adım adım geliştirilmektedir.

İlk aşamada temel el takibi, çizim, silgi ve mod kontrolü özellikleri geliştirilmiştir. İlerleyen aşamalarda yeni özellikler eklenmesi planlanmaktadır.

## 🔮 Planlanan Özellikler

- Kalem rengini değiştirme
- Kalem kalınlığını ayarlama
- Çizimleri PNG olarak kaydetme
- Geri al / ileri al (Undo / Redo)
- Birden fazla tuval desteği
- Daha gelişmiş el hareketleriyle kontrol

---

**Geliştirici:** Emine Ardıç

**Proje:** AirDrawBasic

**GitHub:** [mycomputerlight](https://github.com/mycomputerlight)