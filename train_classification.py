import torch
import torchvision
from torchvision import transforms, datasets, models
from torch.utils.data import DataLoader
import os
import matplotlib.pyplot as plt

# 1. التحويلات على الصور
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

# 2. تحميل بيانات التدريب
train_data = datasets.ImageFolder('data/train', transform=transform)
train_loader = DataLoader(train_data, batch_size=16, shuffle=True)

# 3. إعداد النموذج (ResNet18 جاهز)
model = models.resnet18(pretrained=True)
num_features = model.fc.in_features
model.fc = torch.nn.Linear(num_features, len(train_data.classes))  # عدد الفئات

# 4. تعريف دالة الخسارة والمحسن
criterion = torch.nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# 5. التدريب البسيط
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = model.to(device)

epochs = 5
for epoch in range(epochs):
    model.train()
    running_loss = 0
    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)
        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()
        running_loss += loss.item()
    print(f"Epoch {epoch+1}/{epochs}, Loss: {running_loss/len(train_loader)}")

# 6. حفظ النموذج بعد التدريب
torch.save(model.state_dict(), 'tire_classification_model.pth')
print("Model saved!")
