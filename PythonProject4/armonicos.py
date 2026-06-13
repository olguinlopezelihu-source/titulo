import numpy as np
import matplotlib.pyplot as plt

# Dominio de tiempo
t = np.linspace(-np.pi, np.pi, 2000)

# Función para reconstruir la señal cuadrada
def senal_cuadrada_fourier(N, t):
    f = np.zeros_like(t)

    # Solo armónicos impares
    for n in range(1, N + 1, 2):
        f += (1 / n) * np.sin(n * t)

    return (4 / np.pi) * f


# Cantidad de armónicos solicitados
armonicos = [1, 3, 5, 10, 25]

# Crear figura
plt.figure(figsize=(12, 10))

for i, N in enumerate(armonicos, 1):
    plt.subplot(3, 2, i)

    # Si N es par, usar el impar anterior
    if N % 2 == 0:
        N -= 1

    y = senal_cuadrada_fourier(N, t)

    plt.plot(t, y, linewidth=2)
    plt.grid(True)
    plt.title(f'{N} armónicos')
    plt.xlabel('t')
    plt.ylabel('f(t)')
    plt.ylim(-1.5, 1.5)

plt.tight_layout()
plt.show()
