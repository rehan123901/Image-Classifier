"""
Data Augmentation utilities for improving CNN model performance
on limited datasets
"""

import torch
import torchvision.transforms as transforms
from torch.utils.data import Dataset, DataLoader
from PIL import Image
import numpy as np
import random

class AdvancedAugmentation:
    """
    Advanced data augmentation techniques for CNN training.
    """
    
    @staticmethod
    def get_train_transforms():
        """
        Get training augmentation transforms.
        Includes geometric and photometric transformations.
        """
        return transforms.Compose([
            transforms.RandomHorizontalFlip(p=0.5),
            transforms.RandomVerticalFlip(p=0.3),
            transforms.RandomRotation(degrees=15),
            transforms.ColorJitter(
                brightness=0.2,
                contrast=0.2,
                saturation=0.2,
                hue=0.1
            ),
            transforms.RandomAffine(
                degrees=10,
                translate=(0.1, 0.1),
                scale=(0.9, 1.1),
                shear=5
            ),
            transforms.RandomPerspective(distortion_scale=0.2, p=0.3),
            transforms.RandomResizedCrop(size=224, scale=(0.8, 1.0)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])
    
    @staticmethod
    def get_val_transforms():
        """
        Get validation/test transforms (no augmentation).
        """
        return transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])
    
    @staticmethod
    def get_test_time_augmentation(num_augmentations=5):
        """
        Get test-time augmentation transforms.
        
        Args:
            num_augmentations: Number of augmented versions to create
        
        Returns:
            List of transform pipelines
        """
        augmentation_pipelines = [
            transforms.Compose([
                transforms.Resize((224, 224)),
                transforms.ToTensor(),
                transforms.Normalize(
                    mean=[0.485, 0.456, 0.406],
                    std=[0.229, 0.224, 0.225]
                )
            ])
        ]
        
        for _ in range(num_augmentations - 1):
            pipeline = transforms.Compose([
                transforms.Resize((224, 224)),
                transforms.RandomHorizontalFlip(p=0.5),
                transforms.ColorJitter(
                    brightness=0.1,
                    contrast=0.1,
                    saturation=0.1
                ),
                transforms.ToTensor(),
                transforms.Normalize(
                    mean=[0.485, 0.456, 0.406],
                    std=[0.229, 0.224, 0.225]
                )
            ])
            augmentation_pipelines.append(pipeline)
        
        return augmentation_pipelines

class CutoutAugmentation:
    """
    Cutout augmentation - randomly masks out square regions.
    """
    
    def __init__(self, length=16):
        self.length = length
    
    def __call__(self, image):
        """
        Apply cutout to the image.
        
        Args:
            image: PIL Image
        
        Returns:
            PIL Image with cutout applied
        """
        if isinstance(image, Image.Image):
            img = np.array(image)
        else:
            img = image
        
        h, w = img.shape[:2]
        mask = np.ones((h, w), np.float32)
        
        # Random cutout
        y = np.random.randint(h)
        x = np.random.randint(w)
        
        y1 = np.clip(y - self.length // 2, 0, h)
        y2 = np.clip(y + self.length // 2, 0, h)
        x1 = np.clip(x - self.length // 2, 0, w)
        x2 = np.clip(x + self.length // 2, 0, w)
        
        mask[y1:y2, x1:x2] = 0
        
        mask = mask[:, :, np.newaxis]
        img = img * mask
        
        return Image.fromarray(img.astype(np.uint8))

class MixUpAugmentation:
    """
    MixUp augmentation for data augmentation.
    """
    
    def __init__(self, alpha=0.2):
        self.alpha = alpha
    
    def __call__(self, batch):
        """
        Apply mixup to a batch of images and labels.
        
        Args:
            batch: tuple of (images, labels)
        
        Returns:
            Mixed batch
        """
        images, labels = batch
        batch_size = images.size(0)
        index = torch.randperm(batch_size).to(images.device)
        
        lam = np.random.beta(self.alpha, self.alpha)
        
        mixed_images = lam * images + (1 - lam) * images[index]
        labels_a, labels_b = labels, labels[index]
        
        return mixed_images, labels_a, labels_b, lam

class AugmentedDataset(Dataset):
    """
    Custom Dataset with augmentation support.
    """
    
    def __init__(self, dataset, transforms=None, use_mixup=False, 
                 mixup_alpha=0.2):
        """
        Initialize augmented dataset.
        
        Args:
            dataset: Base dataset
            transforms: Augmentation transforms
            use_mixup: Whether to use MixUp
            mixup_alpha: MixUp alpha parameter
        """
        self.dataset = dataset
        self.transforms = transforms
        self.use_mixup = use_mixup
        if use_mixup:
            self.mixup = MixUpAugmentation(alpha=mixup_alpha)
    
    def __len__(self):
        return len(self.dataset)
    
    def __getitem__(self, idx):
        image, label = self.dataset[idx]
        
        if self.transforms:
            image = self.transforms(image)
        
        return image, label

def create_augmented_loader(dataset, batch_size=32, shuffle=True, 
                           num_workers=2, augmentation='standard'):
    """
    Create a DataLoader with augmentation.
    
    Args:
        dataset: Dataset to load
        batch_size: Batch size
        shuffle: Whether to shuffle
        num_workers: Number of worker processes
        augmentation: 'standard', 'advanced', or 'test_time'
    
    Returns:
        DataLoader with augmentation
    """
    if augmentation == 'standard':
        transform = AdvancedAugmentation.get_train_transforms()
    elif augmentation == 'advanced':
        transform = AdvancedAugmentation.get_train_transforms()
    else:
        transform = AdvancedAugmentation.get_val_transforms()
    
    augmented_dataset = AugmentedDataset(dataset, transforms=transform)
    
    loader = DataLoader(
        augmented_dataset,
        batch_size=batch_size,
        shuffle=shuffle,
        num_workers=num_workers
    )
    
    return loader

if __name__ == '__main__':
    # Example usage
    print("Training Augmentation Pipeline:")
    train_transforms = AdvancedAugmentation.get_train_transforms()
    print(train_transforms)
    
    print("\nValidation Augmentation Pipeline:")
    val_transforms = AdvancedAugmentation.get_val_transforms()
    print(val_transforms)


