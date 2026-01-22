import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import freqz

# Nhập thông số bộ lọc
d1 = float(input('Độ gợn sóng: '))
pf1 = float(input('Passband 1 (f1): '))
pf2 = float(input('Passband 2 (f2): '))
sf1 = float(input('Stopband 1 (f3): '))
sf2 = float(input('Stopband 2 (f4): '))

wc1 = (pf1 + pf2) / 2
wc2 = (sf1 + sf2) / 2
D = sf1 - pf2

fs = 3000  # Tần số lấy mẫu
As = 20 * np.log10(d1)  # Tính biên độ dựa trên độ gợn sóng

# Khởi tạo biến window và n
window = 0
n = 0

# Chọn cửa sổ phù hợp
if As > -30:
    print('Chữ nhật')
    n = int(np.ceil(4 * np.pi / D)) if D > 0 else 1
    window = 1
elif -49 < As <= -30:
    print('Hanning')
    n = int(np.ceil(8 * np.pi / D)) if D > 0 else 1
    window = 2
elif -63 < As <= -49:
    print('Hamming')
    n = int(np.ceil(8 * np.pi / D)) if D > 0 else 1
    window = 3
else:
    print('Blackman')
    n = int(np.ceil(12 * np.pi / D)) if D > 0 else 1
    window = 4

# Đảm bảo m là số lẻ
m = n if n % 2 != 0 else n + 1
print(f'\nBậc của bộ lọc: {m}')

# Tính toán hàm cửa sổ
w = np.zeros(m)

if window == 1:  # Cửa sổ Chữ nhật
    w.fill(1)
elif window == 2:  # Cửa sổ Hanning
    for i in range(m):
        w[i] = 0.5 * (1 - np.cos(2 * np.pi * i / (m - 1))) if m > 1 else 1
elif window == 3:  # Cửa sổ Hamming
    for i in range(m):
        w[i] = 0.54 - 0.46 * np.cos(2 * np.pi * i / (m - 1)) if m > 1 else 1
elif window == 4:  # Cửa sổ Blackman
    for i in range(m):
        w[i] = 0.42 - 0.45 * np.cos(2 * np.pi * i / (m - 1)) + 0.08 * np.cos(4 * np.pi * i / (m - 1)) if m > 1 else 1

# Tính toán đáp ứng xung lý tưởng
a = (m - 1) / 2
hd = np.zeros(m)
for i in range(m):
    if i == a:
        hd[i] = 1 - (wc1 / np.pi)
    else:
        hd[i] = -np.sin(wc1 * (i - a)) / (np.pi * (i - a))

# Tính toán hàm đáp ứng tổng hợp
h = hd * w  # Nhân đáp ứng xung lý tưởng với hàm cửa sổ

# Tính toán đáp ứng tần số
w1, H = freqz(h, 1, 1024)
db = 20 * np.log10(abs(H))  # Chuyển đổi sang đơn vị dB

# Vẽ biểu đồ
n = np.arange(m)
plt.figure()
plt.subplot(4, 1, 1)
plt.stem(n, hd)
plt.title('Đáp ứng xung của bộ lọc lý tưởng')
plt.xlabel('n')
plt.ylabel('hd(n)')
plt.grid()

plt.subplot(4, 1, 2)
plt.stem(n, w)
plt.title('Hàm cửa sổ')
plt.xlabel('n')
plt.ylabel('w(n)')
plt.grid()

plt.subplot(4, 1, 3)
plt.stem(n, h)
plt.title('Hàm đáp ứng tần số')
plt.xlabel('n')
plt.ylabel('h(n)')
plt.grid()

plt.subplot(4, 1, 4)
plt.plot(w1 / np.pi, db)
plt.title('Hàm độ lớn đáp ứng tần số')
plt.xlabel('Tần số')
plt.ylabel('Decibels')
plt.grid()

plt.tight_layout()
plt.show()
