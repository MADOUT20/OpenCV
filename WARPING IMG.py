import cv2
import numpy as np

img = cv2.imread("Resources/cards.jpeg")

width , height = 328 ,550 #in this get the points for the image , and measure their size for correct wraping

pts1 = np.float32([[280, 26], [584, 55], [505, 620], [163, 543]])

pts2 = np.float32([[0, 0], [328, 0], [328, 550], [0, 550]])


matrix = cv2.getPerspectiveTransform(pts1, pts2)
imgOutput = cv2.warpPerspective(img, matrix, (width , height))

cv2.imshow("img", img)
cv2.imshow("imgOutput", imgOutput)


cv2.waitKey(0)
