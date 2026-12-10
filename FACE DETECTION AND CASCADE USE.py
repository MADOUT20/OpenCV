import cv2
import numpy as np 



faceCascade =cv2.CascadeClassifier("Resources/haarcascade_frontalface_default.xml") #importing the facedetection default xml file from opencv library.

img  = cv2.imread("Resources/lena.jpg")
imgGray = cv2.cvtColor(img , cv2.COLOR_BGR2GRAY)

faces = faceCascade.detectMultiScale(imgGray,1.1,4) #here the parameters can be changed based of quality of the output. 

for (x,y,w,h) in faces:
    cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2) #this function is used to draw a rectangle around the face detected in the image.

cv2.imshow("Output",img)

cv2.waitKey(0)