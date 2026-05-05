import streamlit as st
import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image

#  Page setup
# -----------------------------------------------
st.set_page_config(page_title="Snake Classifier", page_icon="🐍")
st.title("🐍 Snake Classification")
st.write("Upload a snake image to check if it's **Venomous** or **Non-Venomous**.")

# Load the trained model
# -----------------------------------------------
@st.cache_resource
def load_model():
    model = models.mobilenet_v2(pretrained=False)
    model.classifier = nn.Sequential(
        nn.Linear(1280, 512),
        nn.ReLU(),
        nn.Dropout(0.4),
        nn.Linear(512, 2)
    )
    model.load_state_dict(torch.load("mobilenet_snake_model.pth", map_location=torch.device('cpu')))
    model.eval()
    return model

model = load_model()

# Define preprocessing (same as training)
# -----------------------------------------------
imagenet_mean = [0.485, 0.456, 0.406]
imagenet_std  = [0.229, 0.224, 0.225]

transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(imagenet_mean, imagenet_std)
])

# File upload section
# -----------------------------------------------
uploaded_file = st.file_uploader("📸 Upload a Snake Image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Show the uploaded image
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Snake Image", use_container_width=True)

    # Preprocess and Predict
    # -------------------------------------------
    img = transform(image).unsqueeze(0)  # Add batch dimension

    with torch.no_grad():
        outputs = model(img)
        _, predicted = torch.max(outputs, 1)
        class_names = ["Non-Venomous", "Venomous"]
        result = class_names[predicted.item()]

    #  Show the result
    # -------------------------------------------
    st.subheader("🔍 Prediction Result")
    st.success(f"The snake is **{result}** 🐍")

