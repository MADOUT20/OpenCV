import cv2
import numpy as np

#0 is black and 1 is white

img = np.zeros((500,500,3) , np.uint8) #to create a black image we can use zeros() function. The first argument is the size of the image and the second argument is the data type of the image. The data type can be uint8, int32, float32, etc. The image is a matrix of zeros and ones. The zeros are used to create a black image and the ones are used to create a white image.

# print(img)

# img[:] = 255 ,0,0. #to create a white image we can use slicing. The first argument is the starting point of the slice and the second argument is the ending point of the slice. The starting point is a tuple of two values. The first value is the y coordinate and the second value is the x coordinate. The ending point is a tuple of two values. The first value is the y coordinate and the second value is the x coordinate. The third argument is the color of the image. The color can be a tuple of three values. The first value is the blue channel, the second value is the green channel and the third value is the red channel.

cv2.line(img , (0,0) , (500,500) , (0 ,255,0) , 3)#here we are drawing a line on the image. The first argument is the image, the second argument is the starting point of the line, the third argument is the ending point of the line, the fourth argument is the color of the line and the fifth argument is the thickness of the line.
cv2.rectangle(img , (0,0), (250 ,250) ,(0,0,255),cv2.FILLED)
cv2.circle(img , (125,125) , 100 , (255,0,0) ,cv2.FILLED)

cv2.putText(img , "KING" , (90,130), cv2.FONT_HERSHEY_COMPLEX , 1 , (0,390,0) , 2) #used to put text on the img wherver we want. [width , height] is the bracket position .

cv2.imshow("Black Image", img)

print(img.shape)



cv2.waitKey(0)
