import cv2

from ultralytics import YOLO

model = YOLO("yolo11n-seg.pt")

result = model.track(source="0", show=True, save=True)


