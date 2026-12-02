# Implementación y Análisis de un Sistema de Modulación en Amplitud (AM)

## Descripción

Este proyecto tiene como objetivo implementar un sistema de modulación en amplitud (AM) utilizando Python. Se analiza el comportamiento de una señal modulada bajo diferentes condiciones de comunicación, incluyendo ruido, atenuación y distorsión.

La actividad permite comprender el funcionamiento básico de los sistemas de comunicación analógicos y el impacto que diversos fenómenos pueden tener sobre la transmisión de información.

## Objetivos

- Implementar un sistema de modulación AM utilizando Python.
- Analizar la señal en el dominio del tiempo y de la frecuencia.
- Evaluar el efecto del ruido sobre la señal modulada.
- Analizar el impacto de la atenuación y la distorsión.
- Interpretar los resultados obtenidos mediante gráficas.

## Herramientas Utilizadas

- Python
- NumPy
- SciPy
- Matplotlib
- Visual Studio Code
- GitHub

## Estructura del Proyecto

```text
ACT4_Modulacion_AM/
│
├── modulacion_am.py
├── README.md
├── senal_mensaje.png
├── senal_portadora.png
├── senal_am.png
├── fft_am.png
├── am_ruido.png
├── am_atenuada.png
└── am_distorsionada.png
```

## Desarrollo

### Señal de Mensaje

Se generó una señal senoidal de baja frecuencia que representa la información que será transmitida.

### Señal Portadora

Se generó una portadora de alta frecuencia que sirve como medio para transportar la información.

### Modulación AM

La señal modulada se obtuvo multiplicando la portadora por la señal de mensaje utilizando modulación en amplitud.

### Análisis en Frecuencia

Se utilizó la Transformada Rápida de Fourier (FFT) para visualizar las componentes frecuenciales presentes en la señal modulada.

### Ruido

Se añadió ruido gaussiano a la señal modulada para simular interferencias presentes en sistemas reales de comunicación.

### Atenuación

Se simuló una pérdida de amplitud de la señal para representar la disminución de potencia durante la transmisión.

### Distorsión

Se aplicó una distorsión por recorte (clipping) para analizar cómo la alteración de la forma de onda afecta la calidad de la señal.

## Resultados

Los resultados obtenidos muestran que:

- La modulación AM permite transmitir información mediante una señal portadora.
- El análisis espectral permite identificar la portadora y las bandas laterales.
- El ruido dificulta la recuperación exacta de la información.
- La atenuación reduce la potencia de la señal transmitida.
- La distorsión modifica la forma original de la señal y puede degradar la calidad de la comunicación.

## Aplicaciones

La modulación AM sigue utilizándose en diversos sistemas de comunicación, entre ellos:

- Radiodifusión AM.
- Comunicaciones aeronáuticas.
- Sistemas de radio analógicos.
- Sistemas educativos de telecomunicaciones.

## Conclusiones

La implementación realizada permitió comprender el funcionamiento de la modulación en amplitud y los efectos que diferentes condiciones de transmisión tienen sobre la señal. Las herramientas utilizadas facilitaron el análisis visual y matemático de los fenómenos estudiados.

## Autor

Alan Humberto Ortega Aguayo

Universidad Virtual del Estado de Guanajuato (UVEG)

Materia: Señales y Sistemas

## Licencia

Proyecto desarrollado con fines académicos.