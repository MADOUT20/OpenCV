import cv2
import numpy as np

img = cv2.imread("Resources/lena.jpg")
kernel = np.ones((5,5), np.uint8) #to create a kernel we can use the ones() function. The first argument is the size of the kernel and the second argument is the data type of the kernel. The data type can be uint8, int32, float32, etc. The kernel is used to perform morphological operations on the image. The kernel is a matrix of ones and zeros. The ones are used to perform the operation and the zeros are used to ignore the operation.


greyimg = cv2.cvtColor(img , cv2.COLOR_BGR2GRAY) #for converting the image to grey scale .
blurimg = cv2.GaussianBlur(greyimg , (3,5) , 0) #to get a blur image we can use GaussianBlur() function. The first argument is the image, the second argument is the kernel size and the third argument is the standard deviation in X and Y direction. If we set it to 0 then it will be calculated from the kernel size.
cannyimg = cv2.Canny(blurimg , 100 , 200) #to get the edges of the image we can use Canny() function. The first argument is the image, the second argument is the threshold1 and the third argument is the threshold2. The threshold1 is used to find the edges and the threshold2 is used to find the strong edges.
dialteimg = cv2.dilate(cannyimg , kernel , iterations = 1) #to dilate the image we can use dilate() function. The first argument is the image, the second argument is the kernel and the third argument is the number of iterations. The number of iterations is used to increase the thickness of the edges.
Erodedimg = cv2.erode(dialteimg , kernel , iterations = 1) #to erode the image we can use erode() function. The first argument is the image, the second argument is the kernel and the third argument is the number of iterations. The number of iterations is used to decrease the thickness of the edges.

cv2.imshow("Grey Image", greyimg)
cv2.imshow("Blur Image", blurimg)
cv2.imshow("Canny Image", cannyimg)
cv2.imshow("Dilate Image", dialteimg)
cv2.imshow("Eroded Image", Erodedimg)

cv2.waitKey(0)