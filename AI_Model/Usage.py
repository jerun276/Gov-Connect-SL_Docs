import torch
import clip
from PIL import Image
import torch.nn as nn

# -------------------------------
# CONFIG
# -------------------------------
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
MODEL_PATH = "clip_ai_detector.pt"  # your trained model
IMAGE_PATH = "/content/Gemini_Generated_Image_qubl9vqubl9vqubl.png"       # replace with your sample image

# -------------------------------
# LOAD CLIP
# -------------------------------
clip_model, preprocess = clip.load("ViT-B/32", device=DEVICE)
clip_model.eval()

# -------------------------------
# DEFINE CLASSIFIER (same as training)
# -------------------------------
class AIDetector(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(512, 256),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(256, 1)
        )

    def forward(self, x):
        return self.net(x)

# -------------------------------
# LOAD TRAINED MODEL
# -------------------------------
model = AIDetector().to(DEVICE)
model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
model.eval()

# -------------------------------
# PREDICTION FUNCTION
# -------------------------------
def predict(image_path):
    image = preprocess(Image.open(image_path).convert("RGB")).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        features = clip_model.encode_image(image)
        features = features / features.norm(dim=-1, keepdim=True)
        features = features.float()
        score = torch.sigmoid(model(features)).item()

    # Flip the label interpretation
    label = "AI GENERATED" if score <= 0.5 else "REAL"  # ✅ flipped
    if score <= 0.5:
        risk = "HIGH"   # AI image
    elif score <= 0.8:
        risk = "MEDIUM"
    else:
        risk = "LOW"    # Real image

    return {
        "label": label,
        "ai_probability": round(1 - score, 3),  # optional: show AI probability
        "risk_level": risk
    }

# -------------------------------
# RUN SAMPLE
# -------------------------------
result = predict(IMAGE_PATH)
print(result)