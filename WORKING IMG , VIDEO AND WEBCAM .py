import cv2

print("package imported successfully")



# -----------------------------for images-------------------------------------------------------

# img = cv2.imread("Resources/lena.jpg")
# print("Image loaded successfully")

# print("Here is the loaded image:")
# cv2.imshow("Loaded Image", img)
# cv2.waitKey(0)
# -----------------------------------------------------------------------------


# ----------------------------for videos-------------------------------------------------------
# Cap = cv2.VideoCapture("Resources/test_video.mp4")

# while True: 
#     success , img = Cap.read()
#     cv2.imshow("Video", img)
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
# -------------------------------------------------------------------------------

# ----------------------------for webcam-------------------------------------------------------
# Cap = cv2.VideoCapture(0)
# Cap.set(3, 640) # width
# Cap.set(4, 480) # height    
# Cap.set(10, 100) # brightness

# and many more properties can be set using the set() function.

# while True: 
#     success , img = Cap.read()
#     cv2.imshow("Video", img)
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
# -------------------------------------------------------------------------------

