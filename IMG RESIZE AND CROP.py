import cv2
import numpy as np

img = cv2.imread("Resources/lambo.jpg", 1)
print(img.shape) #to get the shape of the image we can use shape() function. The shape of the image is a tuple of three values. The first value is the height of the image, the second value is the width of the image and the third value is the number of channels in the image. The number of channels can be 1 for grey scale images, 3 for color images and 4 for images with alpha channel.

imgresize = cv2.resize(img , (2500 , 3000))
print(imgresize.shape)

imgcropped = img[0:1000 , 200:1000] #to crop the image we can use slicing. The first argument is the starting point of the crop and the second argument is the ending point of the crop. The starting point is a tuple of two values. The first value is the y coordinate and the second value is the x coordinate. The ending point is a tuple of two values. The first value is the y coordinate and the second value is the x coordinate.

cv2.imshow("Lambo", img)
cv2.imshow("Lambo Resize", imgresize)
cv2.imshow("Lambo Cropped", imgcropped)
cv2.waitKey(0)
