from ultralytics import YOLO
import cv2
import os

model = YOLO("yolov8n-seg.pt")

input_folder = "images"
output_folder = "segmented"

os.makedirs(output_folder, exist_ok=True)

for img_name in os.listdir(input_folder):
    img_path = os.path.join(input_folder, img_name)

    results = model(img_path)

    for r in results:
        annotated = r.plot()
        save_path = os.path.join(output_folder, img_name)
        cv2.imwrite(save_path, annotated)

print("Segmentation done!")
