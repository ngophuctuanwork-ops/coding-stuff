import cv2
import numpy as np
from matplotlib import pyplot as plt

image = cv2.imread('graph2.jpg')

#Quét ảnh
#Phương thức sắp xếp các điểm
def order_points(pts):
    '''Sắp xếp tọa độ theo thứ tự
      trên-phải, trên-trái, dưới-phải, dưới-trái'''
    #Mảng 2 chiều các điểm tìm được
    rect = np.zeros((4, 2), dtype='float32') #Tạo ma trận trống
    pts = np.array(pts) #Tạo mảng các điểm tìm được

    # Tính tổng x, y của các điểm
    s = pts.sum(axis=1)
    # Điểm trên trái có x, y nhỏ nhất => tổng nhỏ nhất
    rect[0] = pts[np.argmin(s)]
    # Điểm dưới phải có x, y lớn nhất => tổng lớn nhất
    rect[2] = pts[np.argmax(s)]

    # Tính khoảng cách x, y của các điểm
    diff = np.diff(pts, axis=1)
    # Điểm trên phải có khoảng cách x và y nhỏ nhất
    rect[1] = pts[np.argmin(diff)]
    # Điểm dưới phải có khoảng cách x và y lớn nhất
    rect[3] = pts[np.argmax(diff)]

    # Trả mảng các điểm được sắp xếp
    return rect.astype('int').tolist()

def find_dest(pts):
    (tl, tr, br, bl) = pts
    # Khoảng cách của hai điểm: np.sqrt(((a - A) ** 2 + (b - B) ** 2))
    # Tìm độ dài lớn nhất (Khoảng cách giữa hai chiều dài)
    widthA = np.sqrt(((br[0] - bl[0]) ** 2) + ((br[1] - bl[1]) ** 2))
    widthB = np.sqrt(((tr[0] - tl[0]) ** 2) + ((tr[1] - tl[1]) ** 2))
    maxWidth = max(int(widthA), int(widthB))

    # Trả độ cao lớn nhất (Khoảng cách giữa hai chiều rộng)
    heightA = np.sqrt(((tr[0] - br[0]) ** 2) + ((tr[1] - br[1]) ** 2))
    heightB = np.sqrt(((tl[0] - bl[0]) ** 2) + ((tl[1] - bl[1]) ** 2))
    maxHeight = max(int(heightA), int(heightB))
    # Tọa độ của điểm của bốn góc
    destination_corners = [[0, 0], [maxWidth, 0], [maxWidth, maxHeight], [0, maxHeight]]

    return order_points(destination_corners)

def scan(img):
    # Thay đổi kích cỡ ảnh
    dim_limit = 1080
    max_dim = max(img.shape)
    if max_dim > dim_limit:
        resize_scale = dim_limit / max_dim
        img = cv2.resize(img, None, fx=resize_scale, fy=resize_scale)
    # Tạo một copy của ảnh được thay đổi
    orig_img = img.copy()
    # Tạo phương thức đóng
    kernel = np.ones((5, 5), np.uint8)
    img = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel, iterations=3)
    # Phương thức GrabCut
    mask = np.zeros(img.shape[:2], np.uint8)
    bgdModel = np.zeros((1, 65), np.float64)
    fgdModel = np.zeros((1, 65), np.float64)
    rect = (20, 20, img.shape[1] - 20, img.shape[0] - 20)
    cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)
    mask2 = np.where((mask == 2) | (mask == 0), 0, 1).astype('uint8')
    img = img * mask2[:, :, np.newaxis]

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (11, 11), 0)
    # Phát hiện mép ảnh
    canny = cv2.Canny(gray, 0, 200)
    canny = cv2.dilate(canny, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))

    # Tìm đường viền của mép ảnh
    contours, hierarchy = cv2.findContours(canny, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    # Giữ đường viền của mép ảnh lớn nhất
    page = sorted(contours, key=cv2.contourArea, reverse=True)[:5]

    # Phát hiện mép ảnh qua xấp xỉ đường viền.
    # Đi qua từng đường viền
    if len(page) == 0:
        return orig_img
    for c in page:
        # Xấp xỉ đường viền
        epsilon = 0.02 * cv2.arcLength(c, True)
        corners = cv2.approxPolyDP(c, epsilon, True)
        # Nếu đường viền có bốn góc
        if len(corners) == 4:
            break
    # Sắp xếp bốn góc và chuyển thành và khối mình cần
    corners = sorted(np.concatenate(corners).tolist())
    # Bốn điểm góc được phát hiện
    corners = order_points(corners)

    destination_corners = find_dest(corners)

    # Tìm phép biến đổi.
    M = cv2.getPerspectiveTransform(np.float32(corners), np.float32(destination_corners))
    # Thay đổi vùng nhìn qua phép biến đổi.
    final = cv2.warpPerspective(orig_img, M, (destination_corners[2][0], destination_corners[2][1]),
                                flags=cv2.INTER_LINEAR)
    return final

img = scan(image)

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

lower_black = np.array([0, 0, 0])
upper_black = np.array([350,55,100])

mask = cv2.inRange(hsv, lower_black, upper_black)

mask_inv = cv2.bitwise_not(mask)

cv2.imshow('output', mask_inv)

cv2.waitKey(0)