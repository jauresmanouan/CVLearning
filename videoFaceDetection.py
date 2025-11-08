import cv2 as cv

#Face detection using Haar Cascade Classifier on webcam feed
faceClassifier = cv.CascadeClassifier(cv.data.haarcascades + 'haarcascade_frontalface_default.xml')
videoCapture = cv.VideoCapture(0)

def detectBoundingBox(vid):
    img = cv.cvtColor(vid, cv.COLOR_BGR2RGB)
    faces = faceClassifier.detectMultiScale(img, scaleFactor=1.1, minNeighbors=5)
    for (x, y, w, h) in faces:
        cv.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 4)
    return img

while True:
    ret, frame = videoCapture.read()
    if not ret:
        break
    frameWithBox = detectBoundingBox(frame)
    cv.imshow('Webcam Face Detection', frameWithBox)
    if cv.waitKey(1) & 0xFF == ord('q'):
        break

videoCapture.release()
cv.destroyAllWindows()
