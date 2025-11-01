"""
CNN Model Builder with ResNet and VGG architectures
Supports transfer learning and custom classification heads
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import models
from torch.utils.data import DataLoader
import torch.nn.functional as F

class CNNModelBuilder:
    """
    Builder class for creating CNN models with transfer learning support.
    """
    
    def __init__(self, num_classes=10, architecture='resnet'):
        """
        Initialize the model builder.
        
        Args:
            num_classes: Number of output classes
            architecture: 'resnet', 'vgg', or 'custom'
        """
        self.num_classes = num_classes
        self.architecture = architecture.lower()
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        
    def build_model(self, pretrained=True):
        """
        Build the CNN model based on the specified architecture.
        
        Args:
            pretrained: Whether to use pretrained weights
            
        Returns:
            The built model
        """
        if self.architecture == 'resnet':
            return self._build_resnet(pretrained)
        elif self.architecture == 'vgg':
            return self._build_vgg(pretrained)
        elif self.architecture == 'custom':
            return self._build_custom()
        else:
            raise ValueError(f"Unknown architecture: {self.architecture}")
    
    def _build_resnet(self, pretrained=True):
        """Build a ResNet-based model with transfer learning."""
        if self.architecture == 'resnet18':
            model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT if pretrained else None)
        elif self.architecture == 'resnet34':
            model = models.resnet34(weights=models.ResNet34_Weights.DEFAULT if pretrained else None)
        elif self.architecture == 'resnet50':
            model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT if pretrained else None)
        else:
            model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT if pretrained else None)  # Default
        
        # Freeze early layers for transfer learning
        for param in list(model.parameters())[:-10]:
            param.requires_grad = False
        
        # Replace the final fully connected layer
        num_features = model.fc.in_features
        model.fc = nn.Sequential(
            nn.Dropout(0.3),
            nn.Linear(num_features, 256),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(256, self.num_classes)
        )
        
        return model.to(self.device)
    
    def _build_vgg(self, pretrained=True):
        """Build a VGG-based model with transfer learning."""
        if self.architecture == 'vgg16':
            model = models.vgg16(weights=models.VGG16_Weights.DEFAULT if pretrained else None)
        elif self.architecture == 'vgg19':
            model = models.vgg19(weights=models.VGG19_Weights.DEFAULT if pretrained else None)
        else:
            model = models.vgg16(weights=models.VGG16_Weights.DEFAULT if pretrained else None)  # Default
        
        # Freeze early layers for transfer learning
        for param in list(model.features.parameters())[:-10]:
            param.requires_grad = False
        
        # Replace the classifier
        num_features = model.classifier[6].in_features
        model.classifier[6] = nn.Sequential(
            nn.Dropout(0.3),
            nn.Linear(num_features, 256),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(256, self.num_classes)
        )
        
        return model.to(self.device)
    
    def _build_custom(self):
        """Build a custom CNN model from scratch."""
        model = nn.Sequential(
            # First Conv Block
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.Conv2d(32, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout2d(0.25),
            
            # Second Conv Block
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.Conv2d(64, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout2d(0.25),
            
            # Third Conv Block
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.Conv2d(128, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.MaxPool2d(2, 2),
            nn.Dropout2d(0.25),
            
            # Flatten and Fully Connected
            nn.Flatten(),
            nn.Linear(128 * 28 * 28, 512),
            nn.ReLU(),
            nn.Dropout(0.5),
            nn.Linear(512, 256),
            nn.ReLU(),
            nn.Dropout(0.5),
            nn.Linear(256, self.num_classes)
        )
        
        return model.to(self.device)

class ModelTrainer:
    """
    Trainer class for training CNN models with data augmentation.
    """
    
    def __init__(self, model, device='cuda'):
        self.model = model
        self.device = device
        self.model.to(device)
    
    def train(self, train_loader, val_loader, epochs=10, lr=0.001, 
              scheduler_step_size=7, scheduler_gamma=0.1):
        """
        Train the model.
        
        Args:
            train_loader: DataLoader for training data
            val_loader: DataLoader for validation data
            epochs: Number of training epochs
            lr: Learning rate
            scheduler_step_size: Step size for learning rate scheduler
            scheduler_gamma: Gamma for learning rate scheduler
        """
        criterion = nn.CrossEntropyLoss()
        optimizer = optim.Adam(self.model.parameters(), lr=lr)
        scheduler = optim.lr_scheduler.StepLR(
            optimizer, step_size=scheduler_step_size, gamma=scheduler_gamma
        )
        
        train_losses = []
        val_accuracies = []
        best_val_acc = 0.0
        
        for epoch in range(epochs):
            # Training phase
            self.model.train()
            train_loss = 0.0
            train_correct = 0
            train_total = 0
            
            for inputs, labels in train_loader:
                inputs, labels = inputs.to(self.device), labels.to(self.device)
                
                # Forward pass
                optimizer.zero_grad()
                outputs = self.model(inputs)
                loss = criterion(outputs, labels)
                
                # Backward pass
                loss.backward()
                optimizer.step()
                
                # Statistics
                train_loss += loss.item()
                _, predicted = torch.max(outputs.data, 1)
                train_total += labels.size(0)
                train_correct += (predicted == labels).sum().item()
            
            # Validation phase
            self.model.eval()
            val_correct = 0
            val_total = 0
            
            with torch.no_grad():
                for inputs, labels in val_loader:
                    inputs, labels = inputs.to(self.device), labels.to(self.device)
                    outputs = self.model(inputs)
                    _, predicted = torch.max(outputs.data, 1)
                    val_total += labels.size(0)
                    val_correct += (predicted == labels).sum().item()
            
            # Calculate metrics
            epoch_train_loss = train_loss / len(train_loader)
            train_acc = 100 * train_correct / train_total
            val_acc = 100 * val_correct / val_total
            
            train_losses.append(epoch_train_loss)
            val_accuracies.append(val_acc)
            
            # Learning rate scheduling
            scheduler.step()
            
            # Save best model
            if val_acc > best_val_acc:
                best_val_acc = val_acc
                self.save_model(f'models/best_model_epoch_{epoch+1}.pth')
            
            # Print progress
            print(f'Epoch [{epoch+1}/{epochs}]')
            print(f'Train Loss: {epoch_train_loss:.4f}, Train Acc: {train_acc:.2f}%')
            print(f'Val Acc: {val_acc:.2f}%, Best Val Acc: {best_val_acc:.2f}%')
            print('-' * 50)
        
        return train_losses, val_accuracies
    
    def save_model(self, path):
        """Save the model to a file."""
        torch.save(self.model.state_dict(), path)
        print(f'Model saved to {path}')

if __name__ == '__main__':
    # Example usage
    builder = CNNModelBuilder(num_classes=10, architecture='resnet')
    model = builder.build_model(pretrained=True)
    print(f"Model created with {sum(p.numel() for p in model.parameters())} parameters")

