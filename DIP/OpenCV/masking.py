import numpy as np
import cv2

image = cv2.imread('flower.jpg')

#masking
mask = np.zeros(image.shape[:2], dtype = "uint8")
(cX, cY) = (image.shape[1] // 2, image.shape[0] // 2)

#drawing masks
#cv2.rectangle(mask, (cX - 25, cY - 25), (cX + 125 , cY + 125), 255, -1)
cv2.circle(mask, (cX, cY), 300, 255, -1)

masked = cv2.bitwise_and(image, image, mask = mask)

cv2.imshow("Mask", mask)
cv2.imshow("Mask Applied to Image", masked)

cv2.waitKey(0)