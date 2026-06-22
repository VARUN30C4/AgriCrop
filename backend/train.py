import torch
import torch.nn as nn
from torchvision import datasets, transforms, models
from torch.utils.data import DataLoader

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

dataset = datasets.ImageFolder(
    r"A:\AgriCrop\dataset",
    transform=transform
)

print("Classes:", dataset.classes)

loader = DataLoader(
    dataset,
    batch_size=8,
    shuffle=True
)
model = models.mobilenet_v2(weights="DEFAULT")

model.classifier[1] = nn.Linear(
    model.last_channel,
    len(dataset.classes)
)

model = model.to(device)

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)

epochs = 3

for epoch in range(epochs):

    running_loss = 0

    for images, labels in loader:

        images = images.to(device)
        labels = labels.to(device)

        optimizer.zero_grad()

        outputs = model(images)

        loss = criterion(outputs, labels)

        loss.backward()

        optimizer.step()

        running_loss += loss.item()

    print(
        f"Epoch {epoch+1}/{epochs} Loss: {running_loss:.4f}"
    )

torch.save(
    {
        "model_state": model.state_dict(),
        "classes": dataset.classes
    },
    r"A:\AgriCrop\models\mobilenet_model.pth"
)

print("Model saved successfully!")