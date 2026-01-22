import numpy as np
import cv2

#colors
green = (0, 255, 0)
red = (0, 0, 255)
blue = (255, 0, 0)
white = (255, 255, 255)

#deploy canvas
canvas = np.zeros((300, 300, 3), dtype = "uint8")

#draw lines
#cv2.line(canvas, (0, 0), (300, 300), green) #green line
#cv2.line(canvas, (300, 0), (0, 300), red, 3) #thick red line

#draw rectangles
#cv2.rectangle(canvas, (10, 100), (60, 150), green) #green rectangle
#cv2.rectangle(canvas, (50, 200), (200, 225), red, 5) #thick red rectangle
#cv2.rectangle(canvas, (200, 50), (225, 125), blue, -1) #solid blue rectangle

#identify center of canvas
#(centerX, centerY) = (canvas.shape[1] // 2, canvas.shape[0] // 2)

#drawing circles
#for r in range(0, 175, 25):
#    cv2.circle(canvas, (centerX, centerY), r, white)

#drawing random circles
for i in range(0, 25):
    radius = np.random.randint(5, high = 200)
    color = np.random.randint(0, high = 256, size = (3,)).tolist()
    pt = np.random.randint(0, high = 300, size = (2,))
    cv2.circle(canvas, tuple(pt), radius, color, -1)

cv2.imshow("Canvas", canvas)
cv2.waitKey(0)