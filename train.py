from ultralytics import YOLO

def main():
    # Load model (fastest one)
    model = YOLO("yolov8n.pt")

    # Train
    model.train(
        data="helmet_yolo/data.yaml",
        epochs=20,
        imgsz=640,
        batch=16,   # reduce to 8 if RAM issue
        name="helmet_detector"
    )

if __name__ == "__main__":
    main()
