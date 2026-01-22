import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import ifft, fft
from scipy.signal import freqz, lfilter

# Thông số của bộ lọc
print("Thiết kế bộ lọc thông dải FIR sử dụng phương pháp lấy mẫu tần số")
M = int(input("Số mẫu (M): "))  # Số mẫu
Wp1 = float(input("Tần số cắt dưới của dải truyền (Wp1): "))  # Tần số cắt dưới
Wp2 = float(input("Tần số cắt trên của dải truyền (Wp2): "))  # Tần số cắt trên
fs = 2000  # Tần số lấy mẫu

# Các tần số cần lọc
f1 = float(input("Tần số thứ nhất cần lọc (f1): "))
f2 = float(input("Tần số thứ hai cần lọc (f2): "))
f3 = float(input("Tần số thứ ba cần lọc (f3): "))

# Tính toán các mẫu trên miền tần số
m = np.arange(0, M / 2 + 1)
Wm = 2 * np.pi * m / (M + 1)
mtr1 = int(np.ceil(Wp1 * (M + 1) / (2 * np.pi)))  # Điểm lấy mẫu tần số cắt dưới
mtr2 = int(np.ceil(Wp2 * (M + 1) / (2 * np.pi)))  # Điểm lấy mẫu tần số cắt trên

# Định nghĩa đặc tính biên độ của bộ lọc trong miền tần số
Ad = np.zeros_like(Wm)
Ad[mtr1:mtr2] = 1  # Chỉ cho phép các tần số trong khoảng Wp1 đến Wp2
Hd = Ad * np.exp(-1j * 0.5 * M * Wm)  # Định nghĩa vector mẫu trong miền tần số H(k)
Hd = np.concatenate([Hd, np.conj(np.flip(Hd[1:M // 2 + 1]))])  # Ghép đối xứng để có đáp ứng tần số hoàn chỉnh

# Tính toán đáp ứng xung của bộ lọc bằng cách lấy IDFT
h = np.real(ifft(Hd))

# Đồ thị biểu diễn biên độ - tần số của bộ lọc
w, H = freqz(h, worN=1000)
plt.figure(figsize=(12, 8))
plt.subplot(3, 1, 1)
# Tránh lỗi divide by zero
H_db = 20 * np.log10(np.abs(H) + 1e-10)  # Thêm một giá trị nhỏ để tránh log(0)
plt.plot(w / np.pi, H_db)
plt.xlabel("Tần số chuẩn hóa")
plt.ylabel("Gain (dB)")
plt.title("Phản ứng biên độ của bộ lọc thông dải")
plt.ylim(-50, 5)
plt.grid()

# Tín hiệu đầu vào (trước khi lọc)
t = np.arange(0, 0.25, 1 / fs)
s = np.sin(2 * np.pi * f1 * t) + np.sin(2 * np.pi * f2 * t) + np.sin(2 * np.pi * f3 * t)
plt.subplot(3, 1, 2)
plt.plot(t, s)
plt.xlabel("Thời gian (s)")
plt.ylabel("Biên độ")
plt.title("Tín hiệu trước khi lọc")
plt.grid()

# Biểu diễn tín hiệu đầu vào trong miền tần số
S = np.abs(fft(s, 512))
frequencies = np.linspace(0, fs / 2, 256)
plt.subplot(3, 1, 3)
plt.plot(frequencies, S[:256])
plt.xlabel("Tần số (Hz)")
plt.ylabel("Biên độ")
plt.title("Phổ tần số của tín hiệu trước khi lọc")
plt.grid()

plt.tight_layout()
plt.show()

# Lọc tín hiệu
sf = np.convolve(s, h, mode='same')  # Lọc tín hiệu bằng bộ lọc thông dải

# Đồ thị tín hiệu sau khi lọc
plt.figure(figsize=(12, 8))
plt.subplot(2, 1, 1)
plt.plot(t, sf)
plt.xlabel("Thời gian (s)")
plt.ylabel("Biên độ")
plt.title("Tín hiệu sau khi lọc")
plt.grid()

# Biểu diễn tín hiệu sau khi lọc trong miền tần số
Sf = np.abs(fft(sf, 512))
plt.subplot(2, 1, 2)
plt.plot(frequencies, Sf[:256])
plt.xlabel("Tần số (Hz)")
plt.ylabel("Biên độ")
plt.title("Phổ tần số của tín hiệu sau khi lọc")
plt.grid()

plt.tight_layout()
plt.show()
