import cv2

#In anh
img = cv2.imread('flower.jpg')
#cv2.imshow('Display Image', img)

#Cat anh
roi = img[50:500, 20:200]
#cv2.imshow('Region Of Interest', roi)

#Kich thuoc anh
(h, w, d) = img.shape
print("width={}, height={}, depth={}".format(w, h, d))
#Thay doi kich thuoc anh
r = 500.0 / w
dim = (400, int(h * r))
resized = cv2.resize(img, dim)
#cv2.imshow('Display Image', resized)

#Xoay anh
center = (w // 2, h // 2)
M = cv2.getRotationMatrix2D(center, 90, 1.0)
rotated = cv2.warpAffine(img, M, (w, h))
cv2.imshow('Display Image', rotated)

#Lay mau cua mot diem anh
(B, G, R) = img[50, 100]
print("R={}, G={}, B={}".format(R, G, B))

cv2.waitKey(0)
