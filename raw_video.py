import cv2
import os

image_folder = 'images'
video_name = 'raw.mp4'

images = sorted(os.listdir(image_folder))

width = 640
height = 480

video = cv2.VideoWriter(video_name, cv2.VideoWriter_fourcc(*'mp4v'), 5, (width, height))

for image in images:
    img_path = os.path.join(image_folder, image)
    frame = cv2.imread(img_path)

    if frame is None:
        continue

    frame = cv2.resize(frame, (width, height))
    video.write(frame)

video.release()

print("Raw video created!")
