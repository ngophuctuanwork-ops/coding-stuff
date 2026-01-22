import cv2

img = cv2.imread("graph2.jpg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Threshold the gray image to get only black colors
#blur = cv2.GaussianBlur(gray,(3, 3),0)
(thresh, bnw) = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

#kernel = np.ones((5,5),np.uint8)
#img = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel, iterations= 3

cv2.imshow('output',bnw)

cv2.waitKey(0)