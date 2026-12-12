import cv2
from pathlib import Path

projectDir = Path(__file__).resolve().parent
resourcesDir = projectDir / "Resources"

frameWidth = 640
frameHeight = 480

cascadePath = resourcesDir / "haarcascade_russian_plate_number.xml"
if not cascadePath.is_file():
    cascadePath = Path(cv2.data.haarcascades) / "haarcascade_russian_plate_number.xml"
nPlateCascade = cv2.CascadeClassifier(str(cascadePath))
if nPlateCascade.empty():
    raise SystemExit(f"Could not load number plate cascade: {cascadePath}")

minArea = 200
color = (255,0,255)

videoPath = resourcesDir / "video12.mp4"
if videoPath.is_file():
    cap = cv2.VideoCapture(str(videoPath))
else:
    print(f"Video not found: {videoPath}. Using the default webcam.")
    cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise SystemExit("Could not open the video file or webcam.")

cap.set(3, frameWidth)
cap.set(4, frameHeight)
cap.set(10,150)
count = 0
imgRoi = None

while True:
    success, img = cap.read()
    if not success or img is None:
        print("Could not read a frame from the video source.")
        break

    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    numberPlates = nPlateCascade.detectMultiScale(imgGray, 1.1, 10)
    for (x, y, w, h) in numberPlates:
        area = w*h
        if area >minArea:
            cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 255), 2)
            cv2.putText(img,"Number Plate",(x,y-5),
                        cv2.FONT_HERSHEY_COMPLEX_SMALL,1,color,2)
            imgRoi = img[y:y+h,x:x+w]
            cv2.imshow("ROI", imgRoi)

    cv2.imshow("Result", img)

    if cv2.waitKey(1) & 0xFF == ord('s'):
        if imgRoi is None:
            print("No number plate has been detected yet; nothing to save.")
            continue
        scannedDir = resourcesDir / "Scanned"
        scannedDir.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(scannedDir / f"NoPlate_{count}.jpg"),imgRoi)
        cv2.rectangle(img,(0,200),(640,300),(0,255,0),cv2.FILLED)
        cv2.putText(img,"Scan Saved",(150,265),cv2.FONT_HERSHEY_DUPLEX,
                    2,(0,0,255),2)
        cv2.imshow("Result",img)
        cv2.waitKey(500)
        count +=1
