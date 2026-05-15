import cv2
import os
from ultralytics import YOLO

IMAGE_FOLDER = "inference_images"

model = YOLO("runs/classify/fruit_classifier-4/weights/best.pt")

files = os.listdir(IMAGE_FOLDER)

print("Isi folder:", files)

for filename in files:

    image_path = os.path.join(IMAGE_FOLDER, filename)

    print("Membaca:", image_path)

    image = cv2.imread(image_path)

    if image is None:
        print("Gagal membaca gambar")
        continue

    results = model(image)

    probs = results[0].probs

    class_id = probs.top1
    confidence = probs.top1conf.item()

    class_name = results[0].names[class_id]

    label = f"{class_name} ({confidence:.2f})"

    cv2.putText(
        image,
        label,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    print(f"Prediksi: {label}")

    cv2.imshow("Fruit Classification", image)

    key = cv2.waitKey(0)

    if key == 27:
        break

cv2.destroyAllWindows()