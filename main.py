
import cv2
import mediapipe as mp

# =====================================
# 1. MEDIAPIPE GÖREV SINIFLARI
# =====================================

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode


# =====================================
# 2. EL ALGILAMA AYARLARI
# =====================================

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=1
)


# =====================================
# 3. MODELİ BAŞLAT
# =====================================

with HandLandmarker.create_from_options(options) as detector:

    # Çizim alanı
    canvas = None

    # Önceki parmak koordinatları
    previous_x, previous_y = None, None

    # Kamerayı başlat
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Kamera açılamadı!")
        exit()

    print("Kamera başarıyla açıldı.")

    # Video zaman damgası
    timestamp = 0

    # =====================================
    # 4. KAMERA DÖNGÜSÜ
    # =====================================

    while True:

        success, frame = camera.read()

        if not success:
            print("Görüntü alınamadı!")
            break

        # Görüntüyü aynala
        frame = cv2.flip(frame, 1)

        # Görüntü boyutları
        height, width, _ = frame.shape

        # Çizim alanını bir kez oluştur
        if canvas is None:
            canvas = frame.copy()
            canvas[:] = 0

        # =====================================
        # 5. GÖRÜNTÜYÜ MEDIAPIPE'A HAZIRLA
        # =====================================

        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # Zaman damgasını güncelle
        timestamp += 33

        # El algılama
        result = detector.detect_for_video(
            mp_image,
            timestamp
        )

        # =====================================
        # 6. İŞARET PARMAĞINI TAKİP ET
        # =====================================

        if result.hand_landmarks:

            for hand_landmarks in result.hand_landmarks:

                # İşaret parmağının ucu (8 numaralı nokta)
                index_finger = hand_landmarks[8]

                # Normalleştirilmiş koordinatları piksele çevir
                x = int(index_finger.x * width)
                y = int(index_finger.y * height)

                # Parmak ucunu göster
                cv2.circle(
                    frame,
                    (x, y),
                    8,
                    (0, 255, 0),
                    -1
                )

                # Önceki konum ile yeni konumu birleştir
                if previous_x is not None and previous_y is not None:

                    cv2.line(
                        canvas,
                        (previous_x, previous_y),
                        (x, y),
                        (0, 255, 0),
                        5
                    )

                # Yeni koordinatları kaydet
                previous_x, previous_y = x, y

        else:

            # El algılanmazsa çizgi bağlantısını kes
            previous_x, previous_y = None, None

        # =====================================
        # 7. ÇİZİMİ KAMERA GÖRÜNTÜSÜNE EKLE
        # =====================================

        frame = cv2.add(frame, canvas)

        # Görüntüyü göster
        cv2.imshow(
            "AirDraw - El ile Cizim",
            frame
        )

        # ESC tuşuyla çık
        if cv2.waitKey(1) & 0xFF == 27:
            break

    # =====================================
    # 8. KAYNAKLARI SERBEST BIRAK
    # =====================================

    camera.release()
    cv2.destroyAllWindows()

    print("AirDraw kapatıldı.")
