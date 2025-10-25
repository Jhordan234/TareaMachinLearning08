# 🦅 Bird Detection Dashboard

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15.0-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**Sistema profesional de detección y análisis de aves usando Inteligencia Artificial**

[Características](#características) • [Instalación](#instalación) • [Uso](#uso) • [Demo](#demo) • [Documentación](#documentación)

</div>

---

## 📋 Tabla de Contenidos

- [Acerca del Proyecto](#acerca-del-proyecto)
- [Características](#características)
- [Aves Detectables](#aves-detectables)
- [Tecnologías](#tecnologías)
- [Requisitos](#requisitos)
- [Instalación](#instalación)
- [Uso](#uso)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [API Endpoints](#api-endpoints)
- [Dashboard](#dashboard)
- [Contribuir](#contribuir)
- [Licencia](#licencia)
- [Contacto](#contacto)

---

## 🎯 Acerca del Proyecto

**Bird Detection Dashboard** es un sistema completo de reconocimiento de aves que utiliza Deep Learning (TensorFlow/Keras) para identificar especies de aves en tiempo real. El proyecto incluye un dashboard web profesional que muestra métricas, estadísticas y análisis en tiempo real.

### ¿Qué hace este proyecto?

- 🎥 **Detección en tiempo real** desde webcam
- 📸 **Análisis de imágenes** subidas por el usuario
- 📊 **Dashboard analítico** con métricas y gráficos
- 🔍 **6 especies de aves** detectables
- ⚡ **Respuestas rápidas** con modelo optimizado
- 📈 **Historial de detecciones** y estadísticas

---

## ✨ Características

### 🎨 Dashboard Profesional

- **Diseño oscuro moderno** inspirado en dashboards empresariales
- **Métricas en tiempo real**: Total de detecciones, confianza promedio, tasa de éxito
- **Gráficos interactivos**: 
  - Gráfico de barras (detecciones por hora)
  - Gráfico circular (distribución de confianza)
- **Tabla de rendimiento**: Estadísticas por especie de ave
- **Interfaz responsive**: Adaptable a dispositivos móviles y desktop

### 🤖 Inteligencia Artificial

- **Modelo**: TensorFlow/Keras entrenado con Teachable Machine
- **Precisión**: Normalización optimizada para mejor rendimiento
- **6 clases de aves** con alta precisión
- **Predicciones múltiples**: Muestra probabilidades de todas las especies

### 🛠️ Funcionalidades

- ✅ Detección desde cámara web en tiempo real
- ✅ Subida y análisis de imágenes
- ✅ Visualización de resultados en tiempo real
- ✅ Historial de detecciones
- ✅ Estadísticas y métricas avanzadas
- ✅ API REST para integración

---

## 🐦 Aves Detectables

El sistema puede identificar las siguientes especies:

| # | Especie | Emoji | Descripción |
|---|---------|-------|-------------|
| 0 | **Jilguero Americano** | 🐦 | Pequeño pájaro cantor de América del Norte |
| 1 | **Lechuza** | 🦉 | Ave rapaz nocturna |
| 2 | **Abejaruco Carmín** | 🐝 | Ave colorida que se alimenta de insectos |
| 3 | **Carpintero Velloso** | 🪶 | Ave trepadora de América del Norte |
| 4 | **Pingüino Emperador** | 🐧 | El más grande de los pingüinos |
| 5 | **Flamenco** | 🦩 | Ave acuática de color rosado |

---

## 🚀 Tecnologías

### Backend
- **Python 3.8+**
- **Flask 3.0.0** - Framework web
- **TensorFlow 2.15.0** - Deep Learning
- **Keras** - API de redes neuronales
- **OpenCV** - Procesamiento de imágenes
- **Pillow** - Manipulación de imágenes
- **NumPy** - Computación científica
- **Flask-CORS** - Manejo de CORS

### Frontend
- **HTML5**
- **CSS3** (Custom styling)
- **JavaScript (Vanilla)**
- **Chart.js 4.x** - Gráficos interactivos
- **Canvas API** - Procesamiento de video

---

## 📦 Requisitos

### Requisitos del Sistema
- **Sistema Operativo**: Windows 10/11, macOS, Linux
- **Python**: 3.8 o superior
- **RAM**: Mínimo 4GB (8GB recomendado)
- **Cámara web**: Para detección en tiempo real (opcional)
- **Navegador**: Chrome, Firefox, Safari o Edge (actualizado)

### Dependencias de Python
```txt
flask==3.0.0
flask-cors==4.0.0
tensorflow==2.15.0
opencv-python==4.8.1.78
pillow==10.1.0
numpy==1.24.3
```

---

## 🔧 Instalación

### Paso 1: Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/bird-detection-dashboard.git
cd bird-detection-dashboard
```

### Paso 2: Crear entorno virtual (Recomendado)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Paso 3: Instalar dependencias

```bash
pip install -r requirements.txt
```

### Paso 4: Verificar archivos del modelo

Asegúrate de tener estos archivos en la raíz del proyecto:
```
proyecto_aves/
├── keras_model.h5      # Modelo entrenado
├── labels.txt          # Etiquetas de las clases
└── ...
```

**Formato de `labels.txt`:**
```
0 Jilguero Americano
1 Lechuza
2 Abejaruco Carmín
3 Carpintero Velloso
4 Pingüino Emperador
5 Flamenco
```

### Paso 5: Crear estructura de carpetas

```bash
mkdir templates
# Mover index.html a la carpeta templates/
```

---

## 🎮 Uso

### Iniciar el servidor

```bash
python app.py
```

El servidor se iniciará en: **http://localhost:5000**

### Acceder al Dashboard

1. Abre tu navegador
2. Ve a `http://localhost:5000`
3. ¡Listo! Ya puedes usar el dashboard

### Opciones de Detección

#### 1️⃣ Usar la Cámara Web
- Haz clic en **"📹 Iniciar Cámara"**
- Permite el acceso a la cámara cuando el navegador lo solicite
- El sistema detectará aves automáticamente cada 2 segundos
- Haz clic en **"⏹ Detener"** para terminar

#### 2️⃣ Subir una Imagen
- Haz clic en **"📁 Subir Imagen"**
- Selecciona una imagen de tu computadora
- El sistema analizará la imagen instantáneamente
- Formatos soportados: JPG, JPEG, PNG, BMP

---

## 🔌 API Endpoints

### 1. Página Principal
```http
GET /
```
Retorna el dashboard HTML principal.

### 2. Predecir desde Base64
```http
POST /predict
Content-Type: application/json

{
  "image": "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
}
```

**Respuesta:**
```json
{
  "success": true,
  "predictions": [
    {
      "name": "Pingüino Emperador",
      "confidence": 0.9876
    },
    {
      "name": "Flamenco",
      "confidence": 0.0089
    },
    ...
  ]
}
```

### 3. Predecir desde Archivo
```http
POST /predict_file
Content-Type: multipart/form-data

file: [imagen.jpg]
```

**Respuesta:**
```json
{
  "success": true,
  "predictions": [
    {
      "name": "Jilguero Americano",
      "confidence": 0.9234
    },
    ...
  ]
}
```

---

## 📊 Dashboard

### Secciones del Dashboard

#### 1. Header
- Logo y título del proyecto
- Fecha actual
- Botones de refresh y configuración

#### 2. Métricas Principales
- **Total Detecciones**: Contador total
- **Confianza Promedio**: Tiempo en formato MM:SS
- **Detecciones Exitosas**: Confianza > 70%
- **Tiempo Promedio**: De procesamiento
- **Tasa Baja Confianza**: Porcentaje

#### 3. Detección en Tiempo Real
- Video/imagen en vivo
- Controles de cámara
- **Resultado destacado**: Ave detectada con porcentaje y barra de progreso

#### 4. Gráficos
- **Gráfico de Barras**: Detecciones por hora del día
- **Gráfico Circular**: Distribución de niveles de confianza

#### 5. Tabla de Rendimiento
- Lista de las 6 especies
- Estado (Activo/Detectando)
- Número de detecciones por especie
- Confianza promedio por especie

---

## 🎨 Capturas de Pantalla

### Dashboard Principal
```
┌─────────────────────────────────────────────────────────┐
│  BIRD AI    Bird Detection Dashboard    [📅 Date]      │
├─────────────────────────────────────────────────────────┤
│  ┌─────┐  ┌──────────────────┐  ┌─────┐  ┌──────┐     │
│  │  0  │  │    00:00  ↓      │  │  0  │  │ 0.00s│     │
│  │Total│  │Confianza Promedio│  │Exit.│  │Tiempo│     │
│  └─────┘  └──────────────────┘  └─────┘  └──────┘     │
│                                                          │
│  ┌────────────────────────┐  ┌────────────────────┐    │
│  │                        │  │  ▂▃▅▇▆▅▄▃▂▁▂▄▆     │    │
│  │   [VIDEO AQUI]         │  │  Detecciones/Hora  │    │
│  │                        │  │                     │    │
│  │  [📹] [⏹] [📁]        │  └────────────────────┘    │
│  │                        │                            │
│  │  🎯 Ave Detectada      │  ┌────────────────────┐    │
│  │  Pingüino Emperador    │  │  Rendimiento       │    │
│  │  95.6% ████████░░      │  │  [Tabla de Aves]   │    │
│  └────────────────────────┘  └────────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

---

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Si deseas mejorar este proyecto:

1. **Fork** el repositorio
2. Crea una **rama** para tu feature (`git checkout -b feature/AmazingFeature`)
3. **Commit** tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. **Push** a la rama (`git push origin feature/AmazingFeature`)
5. Abre un **Pull Request**

### Ideas para Contribuir
- 🎨 Mejorar el diseño del dashboard
- 🐦 Agregar más especies de aves
- 📊 Nuevos gráficos y métricas
- 🌍 Traducción a otros idiomas
- 🔧 Optimización del modelo
- 📱 Versión mobile-first

---

## 🐛 Solución de Problemas

### Error: "No se pudo cargar el modelo"
**Solución**: Verifica que `keras_model.h5` esté en la raíz del proyecto.

### Error: "No se puede acceder a la cámara"
**Solución**: 
- Verifica permisos del navegador
- Asegúrate de usar HTTPS o localhost
- Cierra otras aplicaciones que usen la cámara

### Error: "CORS policy blocked"
**Solución**: Verifica que `flask-cors` esté instalado correctamente.

### Predicciones incorrectas
**Solución**: 
- Asegúrate de tener buena iluminación
- Acerca el ave a la cámara
- Verifica que el modelo esté entrenado correctamente

---

## 📈 Roadmap

- [x] Detección básica de aves
- [x] Dashboard con métricas
- [x] Gráficos interactivos
- [ ] Exportar reportes en PDF
- [ ] Historial persistente en base de datos
- [ ] Detección de múltiples aves simultáneas
- [ ] API de autenticación
- [ ] Modo offline
- [ ] App móvil nativa

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

```
MIT License

Copyright (c) 2025 Bird Detection Dashboard

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 👥 Autores

**Tu Nombre**
- GitHub: [@Jhordan](https://github.com/Jhordan234)
- Email: jhordangonzalo234@gmail.com
---

## 🙏 Agradecimientos

- [TensorFlow](https://www.tensorflow.org/) - Framework de Deep Learning
- [Flask](https://flask.palletsprojects.com/) - Framework web
- [Chart.js](https://www.chartjs.org/) - Biblioteca de gráficos
- [Teachable Machine](https://teachablemachine.withgoogle.com/) - Entrenamiento del modelo
- Comunidad de desarrolladores de IA

---

<div align="center">

**⭐ Si este proyecto te fue útil, considera darle una estrella ⭐**

Hecho con ❤️ y Python 🐍

[⬆ Volver arriba](#-bird-detection-dashboard)

</div>