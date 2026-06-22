from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import torch
import torch.nn as nn
from torchvision import models, transforms
import io

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load trained model
checkpoint = torch.load(
    r"A:\AgriCrop\models\mobilenet_model.pth",
    map_location="cpu"
)

classes = checkpoint["classes"]

model = models.mobilenet_v2()

model.classifier[1] = nn.Linear(
    model.last_channel,
    len(classes)
)

model.load_state_dict(
    checkpoint["model_state"]
)

model.eval()

# Image transform
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

@app.get("/")
def home():
    return {
        "project": "AgriCrop AI",
        "status": "Running"
    }

@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    image = Image.open(
        io.BytesIO(await file.read())
    ).convert("RGB")

    img = transform(image)
    img = img.unsqueeze(0)

    with torch.no_grad():

        output = model(img)

        probs = torch.softmax(
            output,
            dim=1
        )

        confidence, pred = torch.max(
            probs,
            1
        )

    disease = classes[pred.item()]

    confidence = round(
        confidence.item() * 100,
        2
    )

    return {
        "disease": disease,
        "confidence": confidence
    }