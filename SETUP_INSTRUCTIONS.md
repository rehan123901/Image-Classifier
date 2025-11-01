# 🔧 Setup Instructions

## ⚠️ Python Environment Issue Detected

It looks like your Python installation may have some issues with pip or virtual environments. Here are several solutions:

## ✅ Solution 1: Install PyTorch First (Recommended)

PyTorch often needs to be installed separately first. Try these commands in order:

```bash
# Install PyTorch (CPU version)
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cpu

# OR Install PyTorch (with CUDA if you have NVIDIA GPU)
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# Then install other dependencies
pip3 install flask flask-cors pillow numpy opencv-python requests
```

## ✅ Solution 2: Use Conda (Recommended if Python Issues Persist)

If you have Anaconda or Miniconda installed:

```bash
# Create new conda environment
conda create -n cnn-classifier python=3.10
conda activate cnn-classifier

# Install PyTorch
conda install pytorch torchvision cpuonly -c pytorch

# OR for GPU
conda install pytorch torchvision pytorch-cuda=11.8 -c pytorch -c nvidia

# Install other dependencies
conda install flask pillow numpy opencv requests
```

## ✅ Solution 3: Manual Package Installation

Install packages one by one:

```bash
python -m pip install flask
python -m pip install flask-cors
python -m pip install torch torchvision
python -m pip install pillow
python -m pip install numpy
python -m pip install opencv-python
python -m pip install requests
```

## ✅ Solution 4: Fresh Python Installation

If nothing works, reinstall Python:

1. Download Python from: https://www.python.org/downloads/
2. During installation, check "Add Python to PATH"
3. After installation, open NEW terminal
4. Try installation again

## 🚀 After Installation

Once dependencies are installed, run:

```bash
python app.py
```

Then open: http://localhost:5000

## 🧪 Quick Test

Test if everything works:

```bash
python -c "import torch; import flask; print('Success!')"
```

## 📝 Minimal Installation (Quick Start)

For the fastest start with just web interface:

```bash
pip3 install flask pillow numpy
```

Then run `app.py` - it will use pre-trained models automatically downloaded from PyTorch.

## 🆘 Still Having Issues?

1. Check INSTALL.md for detailed troubleshooting
2. Verify Python version: `python --version` (need 3.8+)
3. Update pip: `python -m pip install --upgrade pip`
4. Use Python 3.10 or 3.11 (most compatible versions)

## 💡 Best Practice: Use GPU if Available

If you have NVIDIA GPU with CUDA:

```bash
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

This will make training 10x+ faster!

## 📞 Alternative: Run Without Local Setup

If you continue having issues, consider:

1. **Google Colab**: Upload files and run in browser
2. **Kaggle Notebooks**: Free GPU access
3. **Replit**: Online Python environment

---

**Need more help?** Check INSTALL.md for comprehensive troubleshooting.


