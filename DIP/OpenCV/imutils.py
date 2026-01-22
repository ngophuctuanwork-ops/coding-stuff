import numpy as np
import cv2

img = cv2.imread('flower.jpg')

#shift
#def translate(image, x, y):
#    M = np.float32([[1, 0, x], [0, 1, y]])
#    shifted = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))
#    return shifted

#shifted = translate(img, 200, -200)
#cv2.imshow("Shifted Down", shifted)

#rotate
#def rotate(image, angle, center = None, scale = 1.0):
#    (h, w) = image.shape[:2]

#    if center is None:
#        center = (w // 2, h // 2)
#    M = cv2.getRotationMatrix2D(center, angle, scale)
#    rotated = cv2.warpAffine(image, M, (w, h))

#    return rotated

#rotated = rotate(img, 135)
#cv2.imshow("Rotated by 135 Degrees", rotated)

#def resize(image, width = None, height = None, inter = cv2.INTER_AREA):
#    dim = None
#    (h, w) = image.shape[:2]
#    if width is None and height is None:
#        return image
#    if width is None:
#        r = height / float(h)
#        dim = (int(w * r), height)
#    else:
#        r = width / float(w)
#        dim = (width, int(h * r))
#    resized = cv2.resize(image, dim, interpolation = inter)
#    return resized

#resized = resize(img, width = 200)
#cv2.imshow("Resized via Function", resized)

# 1: flip x, 0: flip y, -1:flip x AND y
flipped = cv2.flip(img, 1)
cv2.imshow("Flipped", flipped)

cv2.waitKey(0)