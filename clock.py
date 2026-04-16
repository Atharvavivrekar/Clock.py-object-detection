import cv2, time
import numpy as np
cam_recorder = cv2.VideoCapture(1)

bg = 0
count = 0
time.sleep(2)

for i in range(60):
    ret,bg = cam_recorder.read()
    #print(ret,bg)

    if not ret:
        continue
bg = np.flip(bg,axis = 1)
while cam_recorder.isOpened():
    ret,frame = cam_recorder.read()
    if not ret:
        break
    frame = np.flip(frame, axis = 1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_red = np.array([100,40,40])
    upper_red = np.array([100,255,255])
    mask1 = cv2.inRange(hsv,lower_red,upper_red)
    lower_red = np.array([155,40,40])
    upper_red = np.array([180,255,255])
    mask2 = cv2.inRange(hsv,lower_red,upper_red)
    mask1 = mask1 + mask2
    mask1 = cv2.morphologyEx(mask1,cv2.MORPH_OPEN,np.ones())