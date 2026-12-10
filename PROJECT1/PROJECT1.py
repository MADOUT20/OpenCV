import cv2
import numpy as np



Cap = cv2.VideoCapture(0)
Cap.set(3, 640) # width
Cap.set(4, 480) # height    
Cap.set(10, 100) # brightness



while True: 
    success , img = Cap.read()
    cv2.imshow("Video", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break