import cv2   #OpenCV kütüphanesi
import numpy as np #Matematiksel Matris kütüphanesi

def resim_alma():
    YOL = "resim/renk2.gif"
    gorsel = cv2.imread(YOL)
    if gorsel is None:
        print("Görsel Dosyası Boş Geldi, Lütfen Ayarlamayı Yapın")
        gorsel = np.zeros((300, 400, 3), dtype=np.uint8)
        cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1) #turuncu
        cv2.circle(gorsel, (200, 150), 60, (0, 255, 0)) # mavi
    # Resmin Künyesini elde etme
    yukseklik, genislik, kanal = gorsel.shape
    print("Gorselin Boyutları", gorsel.shape)
    print("Gorselin Yuksekliği", yukseklik)
    print("Gorselin Genisliği", genislik)
    print("Gorselin Kanal", kanal)
    cv2.imshow("Gorsel Penceresi", gorsel)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    

def kamera_alma():
    print("Kamera fonksiyonu çalışmaya başladı...")
    kamere = cv2.VideoCapture(0)  # 0, varsayılan kamera cihazını temsil eder
    if not kamere.isOpened():
        print("Kamera açılamadı. Lütfen kamera bağlantısını kontrol edin.")
        return
    while True:
        ok, kare = kamere.read()
        if not ok:
            print("Kare alınamadı. Lütfen kamera bağlantısını kontrol edin.")
            break
        kare = cv2.resize(kare, (400, 300))  # Kameradan alınan kareyi yeniden boyutlandır
        kare = cv2.flip(kare, 1)  # Yatay eksende çevirme (ayna efekti)
        cv2.imshow("Kamera Çalışıyor", kare)
        if cv2.waitKey(1) & 0xFF == ord('q'):  # 'q' tuşuna basıldığında döngüden çık
            break
    kamere.release()
    cv2.destroyAllWindows()

def video_alma():
    print("Video fonksiyonu çalışmaya başladı...")
    video_yolu = "video/deneme.mp4"  # Video dosyasının yolu
    video = cv2.VideoCapture(video_yolu)
    if not video.isOpened():
        print("Video açılamadı. Lütfen video yolunu kontrol edin.")
        return
    while True:
        ok, kare = video.read()
        if not ok:
            print("Video bitti veya kare alınamadı.")
            break
        kare = cv2.resize(kare, (400, 300))  # Videodan alınan kareyi yeniden boyutlandır
        cv2.imshow("Video Çalışıyor", kare)
        if cv2.waitKey(30) & 0xFF == ord('q'):  # 'q' tuşuna basıldığında döngüden çık
            break
    video.release()
    cv2.destroyAllWindows()
    
if __name__ == "__main__":
    print("Görüntü İşleme Workshop --> Resim Video Kamera Uygulaması")
    resim_alma()
    kamera_alma()
    video_alma()  # video_alma fonksiyonunu çağır