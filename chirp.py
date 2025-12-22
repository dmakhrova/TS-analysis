import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# Параметры сигнала
fs = 1000
t = np.arange(0, 2, 1/fs)
x = signal.chirp(t, f0=0, t1=2, f1=200, method='linear')

scales = np.arange(1, 128)

# Выполняем преобразование
coef = signal.cwt(x, signal.morlet2, scales)

# Вычисляем соответствующие частоты
w = 6
freqs = w / (2 * np.pi * scales) * fs  # преобразуем в Гц

# Построим графики
plt.figure(figsize=(10, 8))

plt.subplot(2, 1, 1)
plt.plot(t, x, color='black')
plt.title("Чирп-сигнал (частота от 0 до 200 Гц)")
plt.xlabel("Время, с")
plt.grid(True)

plt.subplot(2, 1, 2)
plt.imshow(
    np.abs(coef),
    extent=[t[0], t[-1], freqs[-1], freqs[0]],
    cmap='jet',
    aspect='auto',
    interpolation='bilinear'
)
plt.colorbar(label='Амплитуда')
plt.title("Вейвлет-спектрограмма")
plt.xlabel("Время, с")
plt.ylabel("Частота, Гц")
plt.ylim(0, 250) 

plt.tight_layout()
plt.show()
