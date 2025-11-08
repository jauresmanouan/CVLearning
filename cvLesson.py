import cv2 as cv

img = cv.imread('pool.jpg', cv.IMREAD_GRAYSCALE)
cv.imshow('Pool', img)
cv.waitKey(2000)
cv.destroyAllWindows()
cv.imwrite('pool_gray.jpg', img)
