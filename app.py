# ==========================================
# BACKEND - app.py
# ==========================================
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
from tensorflow.keras.models import load_model
from PIL import Image, ImageOps
import io
import base64

app = Flask(__name__)
CORS(app)

# Configuración
MODEL_PATH = "keras_model.h5"
LABELS_PATH = "labels.txt"

# Cargar modelo y etiquetas
model = load_model(MODEL_PATH, compile=False)

class_names = []
with open(LABELS_PATH, "r", encoding="utf-8") as f:
    for line in f.readlines():
        # Formato: "0 Nombre del Ave"
        parts = line.strip().split(" ", 1)
        if len(parts) > 1:
            class_names.append(parts[1])
        else:
            class_names.append(parts[0])

print(f"✅ Modelo cargado. Clases disponibles: {class_names}")


def predict_image(img_array):
    """Predice el ave en la imagen"""
    # Convertir a PIL Image
    img = Image.fromarray(img_array)
    
    # Redimensionar y ajustar
    img = ImageOps.fit(img, (224, 224), Image.Resampling.LANCZOS)
    
    # Convertir a array y normalizar
    img_array = np.asarray(img, dtype=np.float32)
    normalized_image = (img_array / 127.5) - 1
    
    # Expandir dimensiones
    data = np.expand_dims(normalized_image, axis=0)
    
    # Predicción
    prediction = model.predict(data, verbose=0)
    
    # Obtener todas las predicciones
    all_predictions = []
    for i, confidence in enumerate(prediction[0]):
        all_predictions.append({
            'name': class_names[i],
            'confidence': float(confidence)
        })
    
    # Ordenar por confianza
    all_predictions.sort(key=lambda x: x['confidence'], reverse=True)
    
    return all_predictions


@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    """Endpoint para predecir desde imagen base64"""
    try:
        data = request.get_json()
        
        # Decodificar imagen base64
        image_data = data['image'].split(',')[1]
        image_bytes = base64.b64decode(image_data)
        
        # Convertir a array numpy
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Predecir
        predictions = predict_image(img_rgb)
        
        return jsonify({
            'success': True,
            'predictions': predictions
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/predict_file', methods=['POST'])
def predict_file():
    """Endpoint para predecir desde archivo subido"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No se envió archivo'}), 400
        
        file = request.files['file']
        
        # Leer imagen
        img_bytes = file.read()
        nparr = np.frombuffer(img_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Predecir
        predictions = predict_image(img_rgb)
        
        return jsonify({
            'success': True,
            'predictions': predictions
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    print("🚀 Servidor iniciado en http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)