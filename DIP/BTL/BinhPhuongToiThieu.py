import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firls, lfilter

# Nhập thông số từ người dùng
print("Thiết kế bộ lọc FIR thông dải sử dụng phương pháp bình phương tối thiểu")
fs = float(input("Tần số lấy mẫu (fs): "))  # Tần số lấy mẫu
t_start = float(input("Thời gian bắt đầu (t_start): "))  # Thời gian bắt đầu
t_end = float(input("Thời gian kết thúc (t_end): "))  # Thời gian kết thúc
t = np.arange(t_start, t_end, 1/fs)  # Tạo vector thời gian

f = float(input("Tần số của tín hiệu sin (f): "))  # Tần số của tín hiệu sin
x = np.sin(2 * np.pi * f * t) + 0.5 * np.random.randn(len(t))  # Tín hiệu sin với nhiễu

num_taps = int(input("Độ dài của bộ lọc FIR (num_taps): "))  # Độ dài của bộ lọc FIR
cutoff1 = float(input("Tần số cắt dưới (cutoff1): "))  # Tần số cắt dưới
cutoff2 = float(input("Tần số cắt trên (cutoff2): "))  # Tần số cắt trên

# Tạo vector của tần số đáp ứng mong muốn
freq = [0, cutoff1, cutoff2, fs / 2]  # Tần số (tối đa là fs/2)
amp = [0, 1, 0, 0]  # Đáp ứng biên độ mong muốn

# Sửa đổi amp để có đúng số lượng giá trị
# Ở đây ta có 4 tần số, cần 4 giá trị cho amp:
# Giá trị ở 0 Hz là 0 (không cho qua),
# giữa cutoff1 và cutoff2 là 1 (cho qua),
# và sau cutoff2 là 0 (không cho qua)
# Như vậy chúng ta cần 4 giá trị cho amp tương ứng với 4 tần số
amp = [0, 1, 0, 0]  # 0 cho các tần số dưới cutoff1, 1 cho giữa cutoff1 và cutoff2, 0 cho tần số trên cutoff2

# Thiết kế bộ lọc FIR thông dải
b = firls(num_taps, freq, amp, fs=fs)

# Áp dụng bộ lọc FIR cho tín hiệu đầu vào
y = lfilter(b, 1, x)  # Lọc tín hiệu bằng bộ lọc FIR

# Vẽ biểu đồ so sánh tín hiệu đầu vào và đầu ra
plt.figure(figsize=(12, 8))

# Đồ thị tín hiệu đầu vào
plt.subplot(2, 1, 1)
plt.plot(t, x)
plt.title('Tín hiệu đầu vào')
plt.xlabel('Thời gian (s)')
plt.ylabel('Biên độ')
plt.grid()

# Đồ thị tín hiệu đầu ra
plt.subplot(2, 1, 2)
plt.plot(t, y)
plt.title('Tín hiệu đầu ra sau khi lọc')
plt.xlabel('Thời gian (s)')
plt.ylabel('Biên độ')
plt.grid()

plt.tight_layout()
plt.show()
