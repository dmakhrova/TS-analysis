import numpy as np
import matplotlib.pyplot as plt

# Исходный сигнал
fs_full = 10000
t_full = np.arange(0, 0.1, 1/fs_full)
x_full = np.sin(2 * np.pi * 50 * t_full) + 0.5 * np.sin(2 * np.pi * 150 * t_full)

# Дискретизация (fs = 400 Гц > 2*150 = 300)
fs_sample = 400
t_sample = np.arange(0, 0.1 + 1e-9, 1/fs_sample)
x_sample = np.sin(2 * np.pi * 50 * t_sample) + 0.5 * np.sin(2 * np.pi * 150 * t_sample)

# Интерполяция
T = 1 / fs_sample
x_interp = np.zeros_like(t_full)
for n, tn in enumerate(t_sample):
    x_interp += x_sample[n] * np.sinc((t_full - tn) / T)

# Построим график
plt.figure(figsize=(10, 5))
plt.plot(t_full, x_full, 'k', linewidth=1.5, label='Исходный сигнал')
plt.stem(t_sample, x_sample, linefmt='r-', markerfmt='ro', basefmt=" ", label='Отсчёты')
plt.plot(t_full, x_interp, 'b--', label='Интерполированный сигнал')
plt.xlabel("Время, с")
plt.legend()
plt.title("Восстановление сигнала по теореме Котельникова")
plt.grid(True)
plt.show()
