from ultralytics import YOLO

def main():

    model = YOLO("yolov8n-cls.pt")

    model.train(
        data="dataset/Fruits by YOLO/Fruits by YOLO",
        epochs=4,
        imgsz=224,
        batch=4,
        device="cpu",
        name="fruit_classifier"
    )

if __name__ == "__main__":
    main()