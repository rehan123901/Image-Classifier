"""
Demo script to test the image classification API
"""

import requests
import json

def test_classification(image_path):
    """
    Test the image classification API with a local image file.
    
    Args:
        image_path: Path to the image file
    """
    print(f"\n🧪 Testing Classification API")
    print(f"Image: {image_path}")
    print("-" * 50)
    
    try:
        with open(image_path, 'rb') as f:
            files = {'file': f}
            response = requests.post('http://localhost:5000/predict', files=files)
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get('success'):
                print("✅ Classification Successful!")
                print(f"\n🎯 Top Prediction:")
                print(f"   Class: {data['predicted_class']}")
                print(f"   Confidence: {data['confidence']}%")
                
                print(f"\n📊 Top 5 Predictions:")
                for i, pred in enumerate(data['predictions'], 1):
                    bar = "█" * int(pred['confidence'] / 2)
                    print(f"   {i}. {pred['class']:<12} {pred['confidence']:>5.2f}% {bar}")
            else:
                print("❌ Classification Failed:", data.get('error'))
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Make sure the Flask server is running!")
        print("   Run: python app.py")
    except FileNotFoundError:
        print(f"❌ File Not Found: {image_path}")
    except Exception as e:
        print(f"❌ Error: {e}")

def test_model_loading():
    """Test loading different model architectures"""
    print("\n🔄 Testing Model Loading")
    print("-" * 50)
    
    architectures = ['resnet', 'vgg']
    
    for arch in architectures:
        try:
            response = requests.post(
                'http://localhost:5000/load_model',
                json={'architecture': arch},
                headers={'Content-Type': 'application/json'}
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print(f"✅ Loaded {arch.upper()} successfully")
                    print(f"   Device: {data['device']}")
                else:
                    print(f"❌ Failed to load {arch}: {data.get('error')}")
            else:
                print(f"❌ HTTP Error for {arch}: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print("❌ Connection Error: Make sure the Flask server is running!")
            return
        except Exception as e:
            print(f"❌ Error loading {arch}: {e}")

if __name__ == '__main__':
    print("=" * 50)
    print("🎨 CNN Image Classification Demo")
    print("=" * 50)
    
    # Test model loading
    test_model_loading()
    
    # Test classification (uncomment and provide a real image path)
    # test_classification('path/to/your/image.jpg')
    
    print("\n💡 To test with an image, provide a path to test_classification()")
    print("   Example: test_classification('test_image.jpg')")
    print("\n" + "=" * 50)

