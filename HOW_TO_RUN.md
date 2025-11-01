# 🚀 How to Run This Project

## ✅ Current Status
**The Flask server is now running and ready to use!**

## 🌐 Access the Application

**Open your browser and go to:**
```
http://localhost:5000
```

The web interface will allow you to:
- Upload images via drag-and-drop or file selection
- Classify images into 10 categories (airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck)
- View top-5 predictions with confidence scores

---

## 📋 Two Ways to Run the Application

### Method 1: Using the Quick Start Script (Recommended)
Simply double-click:
```
run.bat
```

This will start the Flask server automatically using the correct Python version.

### Method 2: Using Command Line

Open PowerShell or Command Prompt in this directory and run:
```powershell
C:\Users\syedr\AppData\Local\Programs\Python\Python311\python.exe app.py
```

Or if you want to use just `python`, add Python 3.11 to your PATH first.

---

## 🎯 What's Running

The application consists of:
- **Backend**: Flask web server (Python 3.11.9)
- **Deep Learning**: PyTorch with ResNet18 architecture
- **Frontend**: Beautiful web UI with drag-and-drop support
- **Device**: Running on CPU (GPU support available if CUDA is installed)

---

## 🧪 Test the Application

### Using the Web Interface
1. Go to http://localhost:5000
2. Click "Choose File" or drag an image into the upload area
3. Click "Classify Image"
4. View the results!

### Using the API
You can also test the API programmatically using `demo.py`:
```powershell
C:\Users\syedr\AppData\Local\Programs\Python\Python311\python.exe demo.py
```

---

## 🛑 Stop the Server

To stop the running server:
- Press `Ctrl+C` in the terminal where it's running
- Or close the terminal window

---

## 🎓 Train Your Own Model

To train a custom model on your dataset:
```powershell
C:\Users\syedr\AppData\Local\Programs\Python\Python311\python.exe train.py --architecture resnet --epochs 20
```

Options:
- `--architecture`: Choose 'resnet' or 'vgg'
- `--epochs`: Number of training epochs (default: 20)
- `--batch_size`: Batch size (default: 64)
- `--lr`: Learning rate (default: 0.001)
- `--no_augmentation`: Disable data augmentation

---

## 🔧 Technical Details

### Python Environment
- **Version**: Python 3.11.9
- **Location**: `C:\Users\syedr\AppData\Local\Programs\Python\Python311\`
- **Note**: The default Python 3.12 installation has issues, so we're using Python 3.11

### Dependencies
All required packages are installed:
- Flask 3.0.0
- PyTorch 2.1.0
- torchvision 0.16.0
- Pillow 10.1.0
- numpy 1.26.0
- opencv-python 4.8.1.78
- requests 2.31.0
- flask-cors 4.0.0

### Server Configuration
- **Host**: 0.0.0.0 (accessible from all network interfaces)
- **Port**: 5000
- **Debug Mode**: Enabled

---

## 🆘 Troubleshooting

### Port 5000 Already in Use
If you get "Address already in use":
1. Stop the running server (Ctrl+C)
2. Or change the port in `app.py` (line 128):
   ```python
   app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001
   ```

### Can't Find Python 3.11
If the path doesn't work:
1. Find your Python 3.11 installation:
   ```powershell
   where.exe python
   ```
2. Update `run.bat` with the correct path

### Model Download Takes Time
On first run, PyTorch will download the ResNet18 pre-trained weights (~45MB).
This is a one-time download.

### Want GPU Support?
If you have an NVIDIA GPU with CUDA installed:
1. Uninstall current PyTorch: `pip uninstall torch torchvision`
2. Install CUDA version: `pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118`
3. Restart the server

---

## 📚 More Information

- **Quick Start**: See `START_HERE.md`
- **Full Documentation**: See `README.md`
- **Installation Guide**: See `INSTALL.md`
- **Features**: See `FEATURES.md`
- **Tools & Technologies**: See `TOOLS_AND_TECHNOLOGIES.md`

---

## 🎉 You're All Set!

The application is ready to use. Just open your browser and go to **http://localhost:5000**

Enjoy classifying images! 🖼️🤖

