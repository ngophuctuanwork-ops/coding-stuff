import numpy as np
import cv2
# load image
img = cv2.imread("power-bi-line.png")

# Convert BGR to gray
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Threshold the gray image to get only black colors
blur = cv2.GaussianBlur(gray,(3, 3),0)
(thresh, mask) = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (15,3))
closing = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel, iterations=1)

cv2.imshow('output',mask)

cv2.waitKey(0)