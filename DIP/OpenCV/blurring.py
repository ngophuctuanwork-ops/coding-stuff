import numpy as np
import cv2

image = cv2.imread('flower.jpg')
#cv2.imshow("Original", image)

#average
blurred = np.hstack([
    cv2.blur(image, (3, 3)),
    cv2.blur(image, (7, 7)),
    cv2.blur(image, (13, 13))])
cv2.imshow("Averaged", blurred)

#gaussian
blurred = np.hstack([
    cv2.GaussianBlur(image, (3, 3), 0),
    cv2.GaussianBlur(image, (7, 7), 0),
    cv2.GaussianBlur(image, (13, 13), 0)])
cv2.imshow("Gaussian", blurred)

#median
blurred = np.hstack([
    cv2.medianBlur(image, 3),
    cv2.medianBlur(image, 7),
    cv2.medianBlur(image, 13)])
cv2.imshow("Median", blurred)

#bilateral
blurred = np.hstack([
    cv2.bilateralFilter(image, 3, 11, 11),
    cv2.bilateralFilter(image, 7, 31, 31),
    cv2.bilateralFilter(image, 13, 61, 61)])
cv2.imshow("Bilateral", blurred)

cv2.waitKey(0)


