import cv2 as cv
import matplotlib.pyplot as plt

imgPath = 'pool.jpg'

#Face detection using Haar Cascade Classifier on input image

img = cv.imread(imgPath)

faceClassifier = cv.CascadeClassifier(cv.data.haarcascades + 'haarcascade_frontalface_default.xml')

face = faceClassifier.detectMultiScale(img, scaleFactor=1.1, minNeighbors=5)

for (x, y, w, h) in face:
    cv.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 4)

plt.figure(figsize=(20, 20))
plt.imshow(img)
plt.axis('off')
plt.show()