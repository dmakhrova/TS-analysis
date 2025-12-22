import numpy as np
import matplotlib.pyplot as plt

# Параметры
fs = 1000
t = np.arange(0, 1, 1/fs)
f1, f2 = 50, 120
x = 0.7 * np.sin(2 * np.pi * f1 * t) + np.sin(2 * np.pi * f2 * t)

# Преобразование Фурье
X = np.fft.fft(x)
N = len(x)
f = np.fft.fftfreq(N, 1/fs)

# Обратное преобразование
x_rec = np.fft.ifft(X)

# Построим график
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(t, x)
plt.title("Исходный сигнал")
plt.xlabel("Время, с")

plt.subplot(3, 1, 2)
plt.stem(f[:N//2], np.abs(X[:N//2]) / N, basefmt=" ")
plt.title("Амплитудный спектр")
plt.xlabel("Частота, Гц")

plt.subplot(3, 1, 3)
plt.plot(t, x_rec.real, 'r')
plt.title("Восстановленный сигнал (обратное преобразование Фурье)")
plt.xlabel("Время, с")

plt.tight_layout()
plt.show()
