import numpy as np
import cv2

image = cv2.imread('flower.jpg')
(B, G, R) = cv2.split(image)

cv2.imshow("Red", R)
cv2.imshow("Green", G)
cv2.imshow("Blue", B)

merged = cv2.merge([B, G, R])
cv2.imshow("Merged", merged)

zeros = np.zeros(image.shape[:2], dtype = "uint8")
cv2.imshow("Red Merged", cv2.merge([zeros, zeros, R]))
cv2.imshow("Green Merged", cv2.merge([zeros, G, zeros]))
cv2.imshow("Blue Merged", cv2.merge([B, zeros, zeros]))
cv2.waitKey(0)