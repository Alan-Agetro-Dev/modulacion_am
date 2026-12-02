import numpy as np
import matplotlib.pyplot as plt

# Parámetros generales
fs = 1000
t = np.arange(0, 1, 1/fs)

# Señal de mensaje
fm = 5
Am = 1
mensaje = Am * np.sin(2 * np.pi * fm * t)

# Señal portadora
fc = 50
Ac = 1

portadora = Ac * np.cos(2 * np.pi * fc * t)

# Modulación AM
senal_am = (1 + mensaje) * portadora

# Graficar mensaje
plt.figure(figsize=(10,4))
plt.plot(t, mensaje)
plt.title("Señal de Mensaje")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid(True)
plt.savefig("senal_mensaje.png")
plt.show()

# Graficar portadora
plt.figure(figsize=(10,4))
plt.plot(t, portadora)
plt.title("Señal Portadora")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid(True)
plt.savefig("senal_portadora.png")
plt.show()

# Graficar señal AM
plt.figure(figsize=(10,4))
plt.plot(t, senal_am)
plt.title("Señal Modulada AM")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid(True)
plt.savefig("senal_am.png")
plt.show()

from scipy.fft import fft, fftfreq

# FFT de la señal AM
N = len(senal_am)

fft_am = fft(senal_am)
frecuencias = fftfreq(N, 1/fs)

# Solo frecuencias positivas
mascara = frecuencias >= 0

plt.figure(figsize=(10,4))
plt.plot(frecuencias[mascara], np.abs(fft_am[mascara]))
plt.title("Espectro de Frecuencia de la Señal AM")
plt.xlabel("Frecuencia (Hz)")
plt.ylabel("Magnitud")
plt.grid(True)

plt.savefig("fft_am.png")
plt.show()

# Agregar ruido gaussiano
ruido = np.random.normal(0, 0.3, len(senal_am))

senal_ruidosa = senal_am + ruido

# Graficar señal con ruido
plt.figure(figsize=(10,4))
plt.plot(t, senal_ruidosa)
plt.title("Señal Modulada AM con Ruido")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid(True)

plt.savefig("am_ruido.png")
plt.show()

# Atenuación de la señal
senal_atenuada = 0.5 * senal_am

plt.figure(figsize=(10,4))
plt.plot(t, senal_atenuada)
plt.title("Señal AM Atenuada")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid(True)

plt.savefig("am_atenuada.png")
plt.show()

# Distorsión por recorte (clipping)
senal_distorsionada = np.clip(senal_am, -0.5, 0.5)

plt.figure(figsize=(10,4))
plt.plot(t, senal_distorsionada)
plt.title("Señal AM con Distorsión")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid(True)

plt.savefig("am_distorsionada.png")
plt.show()