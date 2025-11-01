from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image
import io
import os

app = Flask(__name__)
CORS(app)

# Global model variable
model = None
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

class_names = [
    'airplane', 'automobile', 'bird', 'cat', 'deer',
    'dog', 'frog', 'horse', 'ship', 'truck'
]

# Image preprocessing pipeline
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                        std=[0.229, 0.224, 0.225])
])

def load_model(architecture='resnet', num_classes=10, model_path=None):
    """
    Load a pre-trained model with transfer learning support.
    
    Args:
        architecture: 'resnet' or 'vgg'
        num_classes: Number of output classes
        model_path: Path to trained model weights
    """
    global model
    
    if architecture == 'resnet':
        model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
        num_features = model.fc.in_features
        model.fc = nn.Linear(num_features, num_classes)
    elif architecture == 'vgg':
        model = models.vgg16(weights=models.VGG16_Weights.DEFAULT)
        num_features = model.classifier[6].in_features
        model.classifier[6] = nn.Linear(num_features, num_classes)
    else:
        raise ValueError("Architecture must be 'resnet' or 'vgg'")
    
    if model_path and os.path.exists(model_path):
        model.load_state_dict(torch.load(model_path, map_location=device))
        print(f"Loaded model from {model_path}")
    
    model.to(device)
    model.eval()
    return model

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get image file from request
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Read and preprocess image
        image_bytes = file.read()
        image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        
        # Apply transformations
        input_tensor = transform(image).unsqueeze(0).to(device)
        
        # Make prediction
        with torch.no_grad():
            outputs = model(input_tensor)
            probabilities = torch.nn.functional.softmax(outputs, dim=1)
            top_prob, top_idx = torch.topk(probabilities, k=min(5, len(class_names)))
        
        # Format results
        results = []
        for prob, idx in zip(top_prob[0], top_idx[0]):
            results.append({
                'class': class_names[idx.item()],
                'confidence': round(prob.item() * 100, 2)
            })
        
        return jsonify({
            'success': True,
            'predictions': results,
            'predicted_class': results[0]['class'],
            'confidence': results[0]['confidence']
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/load_model', methods=['POST'])
def load_model_endpoint():
    try:
        data = request.json
        architecture = data.get('architecture', 'resnet')
        model_path = data.get('model_path', None)
        
        load_model(architecture=architecture, model_path=model_path)
        
        return jsonify({
            'success': True,
            'message': f'Model {architecture} loaded successfully',
            'device': str(device)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Load default model on startup
    load_model()
    print(f"Server starting on device: {device}")
    app.run(debug=True, host='0.0.0.0', port=5000)

