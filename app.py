from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.middleware.proxy_fix import ProxyFix  # <-- Add this import
import torch
import torchvision.transforms as transforms
import timm
from PIL import Image
import os

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)  # <-- Add this line
CORS(app, resources={r"/predict": {"origins": ["http://localhost:5500", "http://127.0.0.1:5500"]}})  # <-- Replace existing CORS
# Load model
model = timm.create_model('vit_tiny_patch16_224', pretrained=False, num_classes=4)
model.load_state_dict(torch.load('rice_disease_model_fast.pth', map_location=torch.device('cpu')))
model.eval()

# Image transformations
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

# Disease information (MODIFY THESE VALUES TO MATCH YOUR DESIRED OUTPUT)
disease_info = {
    'Leaf Blast': {
        'details': 'Spindle-shaped lesions on leaves, stems, and panicles.',
        'treatment': 'Apply Tricyclazole or Azoxystrobin fungicides.'
    },
    'Brown Spot': {
        'details': 'Oval or circular spots on leaves, brown to gray in color.',
        'treatment': 'Apply fungicides like Mancozeb.'
    },
    'Hispa': {
        'details': 'Transparent white streaks parallel to the midrib.',
        'treatment': 'Use insecticides like Carbaryl.'
    },
    'Healthy': {
        'details': 'No disease detected.',
        'treatment': 'Maintain current practices.'
    }
}
# model = timm.create_model(...)
# model.load_state_dict(...)
model = None  # Temporary bypass

@app.route('/predict', methods=['POST'])
def predict():
    return jsonify({
        "disease": "Leaf Blast",
        "details": "Test mode - model not loaded",
        "next_steps": "Real predictions require model file"
    })