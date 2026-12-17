import cv2
import os
cam = cv2.VideoCapture(0)

cv2.namedWindow('test')
cv2.createTrackbar('Alpha', 'test', 3, 255, lambda x: None)
cv2.createTrackbar('Beta', 'test', 0, 255, lambda x: None)
ContourArea = 100000
ContourAreaMax = 500000
#Im obtaining aids from this anal retentive threshold shit

#My camera is a bitch, 1280x720 is the resolution for my camera, needs to be set manually, likely 16-9 tho so idk
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

while True:
    ret, frame = cam.read()

    #bitch image shit for finding the thresh values
    Alpha = (cv2.getTrackbarPos('Alpha', 'test'))*2+1
    Beta = cv2.getTrackbarPos('Beta', 'test')

    bbxFrame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    bbxFrame = cv2.adaptiveThreshold(bbxFrame, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, Alpha, Beta)
    #contours
    cv2.imshow('bbxFrame', bbxFrame)
    contours, cnt = cv2.findContours(bbxFrame, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours:
        if ContourArea < cv2.contourArea(cnt) < ContourAreaMax:
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
            print ('alpha: ', (Alpha/2)-1)
            print ('beta: ', Beta)        
    #printing values

    #tired of coding situation
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


    #oh fuck situation
    if not ret:
        print("No frames")
        break

    cv2.imshow('test', frame)

cam.release()
cv2.destroyAllWindows()