
import cv2
import mediapipe as mp

# 1. MEDIAPIPE GÖREV SINIFLARI

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode


# 2. EL ALGILAMA AYARLARI

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=1
)


# 3. MODELİ BAŞLAT

with HandLandmarker.create_from_options(options) as detector:

    canvas = None #çizim alanı
    previous_point = None #önceki parmak koordinatları
    current_tool = "idle" #başlangıçta araç boş -pen eraser idle


    # Kamerayı başlat
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Kamera açılamadı!")
        exit()

    print("Kamera başarıyla açıldı.")

    # Video zaman damgası
    timestamp = 0

    # 4. KAMERA DÖNGÜSÜ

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

        # 5. GÖRÜNTÜYÜ MEDIAPIPE'A HAZIRLA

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

        # 6. İŞARET PARMAĞINI TAKİP ET

        if result.hand_landmarks:

            for hand_landmarks in result.hand_landmarks:

                #EL HAREKETLERİ İÇİN PARMAK DURUMLARİ
                #parmaşk ucu - eklem noktaları
                index_open = hand_landmarks[8].y < hand_landmarks[6].y  # İşaret parmağı açık mı
                middle_open = hand_landmarks[12].y < hand_landmarks[10].y  # Orta parmak açık mı
                ring_open = hand_landmarks[16].y < hand_landmarks[14].y  # Yüzük parmağı açık mı
                pinky_open = hand_landmarks[20].y < hand_landmarks[18].y  # Serçe parmak açık mı

                if index_open and not middle_open and not ring_open and not pinky_open:
                    new_tool = "pen"

                elif index_open and middle_open and not ring_open and not pinky_open:
                    new_tool = "eraser"

                elif index_open and middle_open and ring_open and pinky_open: #4parmak açık bekleme
                    new_tool = "idle"

                elif not index_open and not middle_open and not ring_open and not pinky_open: #yumruk bekleme
                    new_tool = "idle"

                else:
                    new_tool = "idle"

                if new_tool != current_tool:
                    previous_point = None  # Araç değiştiğinde önceki noktayı sıfırla

                current_tool = new_tool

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

                #kalem modu
                if current_tool == "pen":

                    if previous_point is not None:
                        cv2.line(
                            canvas,
                            previous_point,
                            (x, y),
                            (0,255,0),
                            5
                        )
                    
                    previous_point = (x, y)


                #silgi modu
                elif current_tool == "eraser":

                    if previous_point is not None:
                        cv2.line(
                            canvas,
                            previous_point,
                            (x, y),
                            (0, 0, 0),
                            40
                        )
                    
                    previous_point = (x, y)

                #bekleme modu   
                else:
                    previous_point = None


            
        else:
            previous_point = None
            current_tool = "idle" 


        if current_tool == "pen":
            mode_text = "Kalem Modu"

        elif current_tool == "eraser":
            mode_text = "Silgi Modu"

        else:
            mode_text = "Bekleme Modu"

        cv2.putText(
            frame,
            mode_text,
            (20, 40), #konumu
            cv2.FONT_HERSHEY_SIMPLEX,
            1, #boyutu
            (0, 255, 255), #rengi
            2 #yazi kalınlığı
        )

        # 7. ÇİZİMİ KAMERA GÖRÜNTÜSÜNE EKLE

        frame = cv2.add(frame, canvas)

        # Görüntüyü göster
        cv2.imshow(
            "AirDraw - El ile Cizim",
            frame
        )

        key = cv2.waitKey(1) & 0xFF 

        # ESC tuşuyla çık
        if key == 27:
            break

        elif key == ord('c'):  # c tuşuna basıldığında temizle
            canvas[:] = 0
            previous_point = None

    # 8. KAYNAKLARI SERBEST BIRAK

    camera.release()
    cv2.destroyAllWindows()

    print("AirDraw kapatıldı.")
