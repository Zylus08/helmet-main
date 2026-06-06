from ultralytics import YOLO

model = YOLO("runs/detect/helmet_detector-2/weights/best.pt")

model.predict(
    source="traffic.mp4",
    show=True,
    save=True,
    conf=0.4
)
