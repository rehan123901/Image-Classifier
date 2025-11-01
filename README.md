# Image Classification with Convolutional Neural Networks (CNNs)

A comprehensive web application for image classification using deep learning. This project implements CNN architectures like ResNet and VGG with transfer learning and data augmentation to accurately classify images into multiple categories.

## 🌟 Features

- **Multiple CNN Architectures**: Support for ResNet and VGG models
- **Transfer Learning**: Leverage pre-trained models for better performance
- **Data Augmentation**: Advanced augmentation techniques including:
  - Geometric transformations (rotation, flip, perspective, affine)
  - Photometric transformations (brightness, contrast, saturation, hue)
  - Cutout augmentation
  - MixUp augmentation
- **Modern Web Interface**: Beautiful, responsive UI with drag-and-drop support
- **Real-time Predictions**: Instant image classification with confidence scores
- **Top-5 Predictions**: View multiple predictions with probability scores

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd python3
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Usage

1. Start the Flask web server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Upload an image using the drag-and-drop interface or click to browse

4. Click "Classify Image" to get predictions

## 📊 Model Training

### Train a New Model

Train a custom CNN model on your dataset:

```bash
python train.py --architecture resnet --epochs 20 --batch_size 64
```

### Training Options

- `--architecture`: Choose architecture (resnet or vgg)
- `--epochs`: Number of training epochs (default: 20)
- `--batch_size`: Batch size for training (default: 64)
- `--lr`: Learning rate (default: 0.001)
- `--no_augmentation`: Disable data augmentation
- `--save_dir`: Directory to save trained models

### Example Training Commands

Train ResNet with augmentation:
```bash
python train.py --architecture resnet --epochs 30
```

Train VGG without augmentation:
```bash
python train.py --architecture vgg --no_augmentation
```

Custom training:
```bash
python train.py --architecture resnet --epochs 50 --batch_size 128 --lr 0.0001
```

## 🏗️ Project Structure

```
python3/
│
├── app.py                      # Flask web application
├── model_builder.py            # CNN model architectures
├── data_augmentation.py        # Augmentation utilities
├── train.py                    # Training script
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
│
├── templates/
│   └── index.html             # Web interface
│
├── static/
│   ├── css/
│   │   └── style.css          # Styling
│   └── js/
│       └── app.js             # Frontend JavaScript
│
└── models/                     # Trained model storage
```

## 🧠 Model Architectures

### ResNet (Residual Networks)
- Deep residual connections for gradient flow
- Pretrained on ImageNet
- Customizable depth (ResNet18, 34, 50)
- Fine-tuned with dropout for regularization

### VGG (Visual Geometry Group)
- Classic deep convolutional architecture
- Pretrained on ImageNet
- Stacked convolutional layers
- Fully connected classifier head

### Custom Architecture
- Built from scratch with modern techniques
- Batch normalization and dropout
- Progressive feature extraction

## 📈 Data Augmentation Techniques

### Standard Augmentation
- Random horizontal/vertical flips
- Random rotation
- Color jittering
- Random affine transformations

### Advanced Augmentation
- Random perspective distortion
- Random resized crops
- Cutout regions
- MixUp data combination

### Test-Time Augmentation
- Multiple augmented versions
- Ensemble predictions
- Improved robustness

## 🎯 Supported Image Categories

The default model supports CIFAR-10 classes:
- Airplane
- Automobile
- Bird
- Cat
- Deer
- Dog
- Frog
- Horse
- Ship
- Truck

Custom datasets can be trained by modifying the dataset in `train.py`.

## 🔧 API Endpoints

### POST /predict
Classify an uploaded image.

**Request:**
- Multipart form data with 'file' field

**Response:**
```json
{
  "success": true,
  "predictions": [
    {"class": "airplane", "confidence": 95.2},
    {"class": "bird", "confidence": 3.1},
    ...
  ],
  "predicted_class": "airplane",
  "confidence": 95.2
}
```

### POST /load_model
Load a different model architecture.

**Request:**
```json
{
  "architecture": "resnet",
  "model_path": "./models/trained_model.pth"
}
```

## 🛠️ Development

### Running in Development Mode

```bash
export FLASK_ENV=development
python app.py
```

### Code Structure

- **app.py**: Flask routes and model loading
- **model_builder.py**: Model architecture definitions
- **data_augmentation.py**: Augmentation pipelines
- **train.py**: Training loop and utilities

## 📝 Notes

- The default model uses ResNet18 architecture
- Models are automatically downloaded on first use
- GPU acceleration is supported if CUDA is available
- Best model checkpoints are saved during training

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- PyTorch team for excellent deep learning framework
- torchvision for pretrained models
- CIFAR-10 dataset creators

---

Built with ❤️ using PyTorch, Flask, and modern web technologies.


