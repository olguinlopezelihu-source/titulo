import numpy as np
import matplotlib.pyplot as plt

T = 2*np.pi

def f(t):
    return (2/np.pi) * np.arcsin(np.sin(t))

def coeficientes_fourier(N):

    M = 10000
    t = np.linspace(0, T, M)

    a0 = (2/T) * np.trapezoid(f(t), t)

    an = np.zeros(N)
    bn = np.zeros(N)

    for n in range(1, N+1):

        integrando_a = f(t) * np.cos(2*np.pi*n*t/T)
        integrando_b = f(t) * np.sin(2*np.pi*n*t/T)

        an[n-1] = (2/T) * np.trapezoid(integrando_a, t)
        bn[n-1] = (2/T) * np.trapezoid(integrando_b, t)

    return a0, an, bn

def reconstruir(t, a0, an, bn, N):

    y = a0/2

    for n in range(1, N+1):
        y += an[n-1]*np.cos(2*np.pi*n*t/T)
        y += bn[n-1]*np.sin(2*np.pi*n*t/T)

    return y

N = 20

a0, an, bn = coeficientes_fourier(N)

print("a0 =", a0)

t = np.linspace(-np.pi, np.pi, 2000)

y_original = f(t)
y_fourier = reconstruir(t, a0, an, bn, N)

plt.plot(t, y_original, label="Original")
plt.plot(t, y_fourier, '--', label="Fourier")
plt.grid()
plt.legend()
plt.show()