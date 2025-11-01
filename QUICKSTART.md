# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open in Browser
Navigate to `http://localhost:5000` and start classifying images!

## 📸 Using the Web Interface

1. **Upload Image**: Drag and drop an image or click to browse
2. **Classify**: Click the "Classify Image" button
3. **View Results**: See top predictions with confidence scores

## 🎓 Want to Train Your Own Model?

Train a model on CIFAR-10:

```bash
python train.py --architecture resnet --epochs 20
```

Your trained model will be saved in the `models/` directory.

## 🐛 Troubleshooting

**Import errors?**
- Make sure all dependencies are installed: `pip install -r requirements.txt`

**Port already in use?**
- Change the port in `app.py`: `app.run(debug=True, port=5001)`

**Need GPU support?**
- Install PyTorch with CUDA: `pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118`

## 📚 Learn More

See [README.md](README.md) for detailed documentation.


