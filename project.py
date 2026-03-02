import time
from djitellopy import Tello
import cv2
from ultralytics import YOLO
import threading


video_path = "tello_recording.mp4"
FPS = 20
CONFIDENCE = 0.6
recording = True

# defining a recording function to use in a different thread
def record_video(tello, writer, model):
    while recording:
        frame = tello.get_frame_read().frame
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image = cv2.resize(image, (640, 480))
        results = model(image, conf=CONFIDENCE, verbose=False)
        r = results[0]
        annotated = r.plot()
        writer.write(annotated)


model = YOLO(r"runs/detect/train/weights/best.pt") # model trained on a public dataset

tello = Tello()
tello.connect()
print("Battery:", tello.get_battery())
tello.streamon()
time.sleep(1) # wait for stream to start

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
writer = cv2.VideoWriter(video_path, fourcc, FPS, (640, 480))

recording_thread = threading.Thread(target=record_video, args=(tello, writer, model))
recording_thread.start() # to record while moving

tello.takeoff()
tello.move_up(40)
for i in range(2):
    tello.move_forward(70)
    tello.rotate_clockwise(90)
    tello.move_forward(70)
    tello.rotate_clockwise(90)

recording = False
tello.streamoff()
tello.land()
recording_thread.join()
writer.release()
tello.end()