import cv2
import numpy as np
import os



cam = cv2.VideoCapture(0)

cv2.namedWindow('test')
ContourArea = 150000
ContourAreaMax = 500000
Alpha = 7
Beta = 0
#Im obtaining aids from this anal retentive threshold shit
#My camera is a bitch, 1280x720 is the resolution for my camera, needs to be set manually, likely 16-9 tho so idk
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

while True:
    ret, frame = cam.read()

    #bitch image shit for finding the thresh values
    bbxFrame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    bbxFrame = cv2.adaptiveThreshold(bbxFrame, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, Alpha, Beta)
    
    #contours
    cv2.imshow('bbxFrame', bbxFrame)
    contours, cnt = cv2.findContours(bbxFrame, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours:
        if ContourArea < cv2.contourArea(cnt) < ContourAreaMax:
            rect = cv2.minAreaRect(cnt)
            box = cv2.boxPoints(rect)
            box = box.astype(int)
            cv2.drawContours(frame, [box], 0, (255, 0, 0), 2)
            Height = ( (box[0][0] - box[1][0])**2 + (box[0][1] - box[1][1])**2 ) ** 0.5
            Width = ( (box[1][0] - box[2][0])**2 + (box[1][1] - box[2][1])**2 ) ** 0.5
            IdealImage = np.array([[0, Height], [0,0], [Width, 0], [Width, Height]], dtype=np.float32)
            Matrix = cv2.getPerspectiveTransform(box.astype(np.float32), IdealImage)
            PokemonCard = cv2.warpPerspective(frame, Matrix, (int(Width), int(Height)))
    #printing values

    #tired of coding situation
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


    #oh fuck situation
    if not ret:
        print("No frames")
        break

    cv2.imshow('test', PokemonCard)

cam.release()
cv2.destroyAllWindows()