import cv2

image = cv2.imread('ecg.jpeg')

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

blur = cv2.GaussianBlur(gray,(7,7),0)
(thresh, bnw) = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY+cv2.THRESH_OTSU)

cv2.imshow('output', bnw)

cv2.waitKey(0)