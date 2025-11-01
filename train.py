"""
Training script for CNN models with transfer learning and data augmentation
"""

import torch
import torch.nn as nn
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
import os
from model_builder import CNNModelBuilder, ModelTrainer
from data_augmentation import AdvancedAugmentation

def download_cifar10_data(root='./data'):
    """
    Download CIFAR-10 dataset.
    
    Args:
        root: Root directory to store data
    """
    print("Downloading CIFAR-10 dataset...")
    
    # This will automatically download if not present
    train_dataset = datasets.CIFAR10(
        root=root,
        train=True,
        download=True,
        transform=None
    )
    
    test_dataset = datasets.CIFAR10(
        root=root,
        train=False,
        download=True,
        transform=None
    )
    
    print(f"Dataset downloaded: {len(train_dataset)} training, {len(test_dataset)} test samples")
    return train_dataset, test_dataset

def prepare_data_loaders(train_dataset, test_dataset, batch_size=64, 
                        val_split=0.1, augment=True):
    """
    Prepare data loaders with augmentation.
    
    Args:
        train_dataset: Training dataset
        test_dataset: Test dataset
        batch_size: Batch size
        val_split: Validation split ratio
        augment: Whether to apply augmentation
    
    Returns:
        train_loader, val_loader, test_loader
    """
    # Split training data
    train_size = int((1 - val_split) * len(train_dataset))
    val_size = len(train_dataset) - train_size
    train_subset, val_subset = torch.utils.data.random_split(
        train_dataset, [train_size, val_size]
    )
    
    # Get transforms
    if augment:
        train_transform = AdvancedAugmentation.get_train_transforms()
    else:
        train_transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])
    
    val_transform = AdvancedAugmentation.get_val_transforms()
    test_transform = AdvancedAugmentation.get_val_transforms()
    
    # Apply transforms
    train_dataset.dataset.transform = train_transform
    test_dataset.transform = test_transform
    
    # Create loaders
    train_loader = DataLoader(
        train_subset,
        batch_size=batch_size,
        shuffle=True,
        num_workers=2,
        pin_memory=True
    )
    
    val_loader = DataLoader(
        val_subset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=2,
        pin_memory=True
    )
    
    test_loader = DataLoader(
        test_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=2,
        pin_memory=True
    )
    
    return train_loader, val_loader, test_loader

def train_model(architecture='resnet', epochs=20, batch_size=64, 
               lr=0.001, use_augmentation=True, save_dir='./models'):
    """
    Train a CNN model with transfer learning.
    
    Args:
        architecture: 'resnet' or 'vgg'
        epochs: Number of training epochs
        batch_size: Batch size
        lr: Learning rate
        use_augmentation: Whether to use data augmentation
        save_dir: Directory to save models
    """
    # Create save directory
    os.makedirs(save_dir, exist_ok=True)
    
    # Set device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")
    
    # Download and prepare data
    train_dataset, test_dataset = download_cifar10_data()
    
    train_loader, val_loader, test_loader = prepare_data_loaders(
        train_dataset, test_dataset, 
        batch_size=batch_size, 
        augment=use_augmentation
    )
    
    # Build model
    print(f"\nBuilding {architecture} model...")
    builder = CNNModelBuilder(num_classes=10, architecture=architecture)
    model = builder.build_model(pretrained=True)
    
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    print(f"Total parameters: {total_params:,}")
    print(f"Trainable parameters: {trainable_params:,}")
    
    # Train model
    print("\nStarting training...")
    trainer = ModelTrainer(model, device=device)
    train_losses, val_accuracies = trainer.train(
        train_loader, 
        val_loader, 
        epochs=epochs,
        lr=lr
    )
    
    # Evaluate on test set
    print("\nEvaluating on test set...")
    model.eval()
    test_correct = 0
    test_total = 0
    
    with torch.no_grad():
        for inputs, labels in test_loader:
            inputs, labels = inputs.to(device), labels.to(device)
            outputs = model(inputs)
            _, predicted = torch.max(outputs.data, 1)
            test_total += labels.size(0)
            test_correct += (predicted == labels).sum().item()
    
    test_accuracy = 100 * test_correct / test_total
    print(f"Test Accuracy: {test_accuracy:.2f}%")
    
    # Save final model
    final_model_path = os.path.join(save_dir, f'final_{architecture}_model.pth')
    trainer.save_model(final_model_path)
    
    print(f"\nTraining complete! Model saved to {final_model_path}")
    
    return model, train_losses, val_accuracies, test_accuracy

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Train CNN models')
    parser.add_argument('--architecture', type=str, default='resnet',
                       choices=['resnet', 'vgg'],
                       help='Model architecture')
    parser.add_argument('--epochs', type=int, default=20,
                       help='Number of training epochs')
    parser.add_argument('--batch_size', type=int, default=64,
                       help='Batch size')
    parser.add_argument('--lr', type=float, default=0.001,
                       help='Learning rate')
    parser.add_argument('--no_augmentation', action='store_true',
                       help='Disable data augmentation')
    parser.add_argument('--save_dir', type=str, default='./models',
                       help='Directory to save models')
    
    args = parser.parse_args()
    
    train_model(
        architecture=args.architecture,
        epochs=args.epochs,
        batch_size=args.batch_size,
        lr=args.lr,
        use_augmentation=not args.no_augmentation,
        save_dir=args.save_dir
    )


