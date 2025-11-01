# 📦 Installation Guide

## System Requirements

- Python 3.8 or higher
- pip package manager
- 4GB+ RAM recommended
- GPU optional (CUDA support for faster training)

## Installation Steps

### Windows

1. **Open Command Prompt or PowerShell**

2. **Navigate to project directory**:
```cmd
cd C:\Users\syedr\Downloads\python3
```

3. **Install dependencies**:
```cmd
pip install -r requirements.txt
```

4. **Run the application**:
```cmd
python app.py
```

Or double-click `run.bat`

### Linux/Mac

1. **Open Terminal**

2. **Navigate to project directory**:
```bash
cd python3
```

3. **Install dependencies**:
```bash
pip3 install -r requirements.txt
```

4. **Make run script executable**:
```bash
chmod +x run.sh
```

5. **Run the application**:
```bash
python3 app.py
```

Or use the script:
```bash
./run.sh
```

## GPU Setup (Optional)

### For NVIDIA GPUs with CUDA

1. **Install CUDA Toolkit** (version 11.8 or compatible)

2. **Install PyTorch with CUDA**:
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

3. **Verify CUDA installation**:
```python
python -c "import torch; print(torch.cuda.is_available())"
```

Should print `True` if GPU is available.

## Troubleshooting

### Import Errors

**Problem**: `ModuleNotFoundError`

**Solution**: Install missing dependencies
```bash
pip install -r requirements.txt
```

### Port Already in Use

**Problem**: `Address already in use`

**Solution**: Change port in `app.py`
```python
app.run(debug=True, port=5001)  # Use different port
```

### Torch Installation Issues

**Problem**: PyTorch installation fails

**Solution**: Install from official website
Visit: https://pytorch.org/get-started/locally/

### Out of Memory

**Problem**: Out of memory errors during training

**Solution**: Reduce batch size
```bash
python train.py --batch_size 32  # Instead of 64
```

### CUDA Out of Memory

**Problem**: GPU memory exhausted

**Solution**: Use CPU or smaller batch
```python
device = torch.device('cpu')  # Force CPU mode
```

## Verification

Test the installation:

```bash
python demo.py
```

If successful, you should see:
```
✅ Connection successful
```

## Virtual Environment (Recommended)

### Create Virtual Environment

**Windows**:
```cmd
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac**:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Install in Virtual Environment

```bash
pip install -r requirements.txt
```

### Deactivate Virtual Environment

```bash
deactivate
```

## Docker (Alternative)

### Build Docker Image

```bash
docker build -t cnn-classifier .
```

### Run Container

```bash
docker run -p 5000:5000 cnn-classifier
```

## Minimal Installation

For quick testing without training:

```bash
pip install flask torch torchvision pillow numpy
```

## Full Installation

For complete functionality:

```bash
pip install -r requirements.txt
```

This installs:
- Flask web framework
- PyTorch deep learning
- torchvision models
- Image processing
- Data augmentation
- API testing

## Post-Installation

1. **Test the server**:
   ```bash
   python app.py
   ```

2. **Open browser**: http://localhost:5000

3. **Upload an image** and test classification

4. **Check logs** for any errors

## Getting Help

1. Check `README.md` for general info
2. See `QUICKSTART.md` for quick start
3. Review `PROJECT_SUMMARY.md` for overview
4. Run `python demo.py` to test API

## Common Issues

### Windows Firewall

Firewall may block Flask. Allow access when prompted.

### Antivirus

Some antivirus may flag PyTorch. Add exception if needed.

### Python Version

Ensure Python 3.8+:
```bash
python --version
```

### pip Update

Update pip if issues:
```bash
python -m pip install --upgrade pip
```

---

**Need more help?** Check the main `README.md` file.

