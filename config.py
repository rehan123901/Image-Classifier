"""
Configuration file for the CNN Image Classification application
"""

import os

class Config:
    """Base configuration"""
    # Server settings
    HOST = '0.0.0.0'
    PORT = 5000
    DEBUG = True
    
    # Model settings
    DEFAULT_ARCHITECTURE = 'resnet'
    IMAGE_SIZE = (224, 224)
    
    # Training settings
    DEFAULT_EPOCHS = 20
    DEFAULT_BATCH_SIZE = 64
    DEFAULT_LEARNING_RATE = 0.001
    VAL_SPLIT = 0.1
    
    # Data augmentation settings
    USE_AUGMENTATION = True
    AUGMENTATION_STRENGTH = 'standard'
    
    # Paths
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    MODELS_DIR = os.path.join(BASE_DIR, 'models')
    DATA_DIR = os.path.join(BASE_DIR, 'data')
    
    # Model classes (CIFAR-10)
    CLASS_NAMES = [
        'airplane', 'automobile', 'bird', 'cat', 'deer',
        'dog', 'frog', 'horse', 'ship', 'truck'
    ]
    
    # Image preprocessing (ImageNet normalization)
    IMAGENET_MEAN = [0.485, 0.456, 0.406]
    IMAGENET_STD = [0.229, 0.224, 0.225]
    
    # Model training
    SCHEDULER_STEP_SIZE = 7
    SCHEDULER_GAMMA = 0.1
    WEIGHT_DECAY = 1e-4
    
    # File upload
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
    
    @staticmethod
    def allowed_file(filename):
        """Check if file extension is allowed"""
        return '.' in filename and \
               filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    USE_AUGMENTATION = True

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    PORT = 5000

class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True

# Configuration mapping
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

