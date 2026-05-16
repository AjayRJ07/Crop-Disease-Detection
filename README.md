# 🌿 Crop Disease Detection

An AI-powered web application that detects diseases in crop leaves using a Convolutional Neural Network (CNN).  
Upload a leaf image and get instant disease diagnosis with treatment recommendations.

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange?logo=tensorflow)
![Flask](https://img.shields.io/badge/Flask-3.0-black?logo=flask)
![Deep Learning](https://img.shields.io/badge/Deep%20Learning-CNN-green)

---

##  Project Overview

| Item | Detail |
|---|---|
| **Task** | Multi-class Image Classification |
| **Classes** | 18 Crop Disease Categories |
| **Model** | Convolutional Neural Network (CNN) |
| **Framework** | TensorFlow / Keras |
| **Frontend** | HTML, CSS (Flask Templates) |

---

##  Features

- 📷 Upload any crop leaf image for instant analysis
- 🧠 CNN model trained on 18 disease categories
- 💊 Treatment recommendations for each detected disease
- ⚡ Fast predictions via Flask REST backend
- 🌐 Simple and clean web interface

---

## 🌱 Supported Crop Diseases

The model can identify diseases across **18 categories** including conditions affecting:
- Tomato, Potato, Corn, Apple, Grape, Pepper, and more
- Both healthy and diseased leaf classifications

> Full class list available in `class_indices.json`

---

## 📁 Project Structure

```
crop-disease-detection/
├── app.py                  ← Flask backend & prediction logic
├── treatments.py           ← Treatment recommendations per disease
├── class_indices.json      ← Class label mappings
├── templates/
│   └── index.html          ← Web UI
├── static/                 ← Temporary uploaded images
├── dataset/                ← Training image data (not included)
└── plant_disease_model.h5  ← Trained CNN model (download below)
```

---

## 📦 Model & Dataset Download

The trained model and dataset are not included in this repository due to size.

| File | Link |
|---|---|
| `plant_disease_model.h5` | [Download from Google Drive / Hugging Face](#) |
| Dataset (18 classes) | [PlantVillage Dataset — Kaggle](https://www.kaggle.com/datasets/emmarex/plantdisease) |

> Place `plant_disease_model.h5` in the project root before running.

---

## ⚙️ Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/AjayRJ07/crop-disease-detection.git
cd crop-disease-detection
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Download the model
Download `plant_disease_model.h5` from the link above and place it in the project root.

### 5. Run the app
```bash
python app.py
```

### 6. Open in browser
```
http://127.0.0.1:5000
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Deep Learning | TensorFlow, Keras |
| Backend | Python, Flask |
| Frontend | HTML, CSS, Jinja2 |
| Model Format | Keras `.h5` |
| Image Processing | Pillow, NumPy |

---

## 📸 How It Works

1. User uploads a crop leaf image via the web interface
2. Image is preprocessed and resized to model input size
3. CNN model predicts the disease class
4. App returns the disease name and treatment recommendation

---

## 👤 Author

**Ajay RJ**  
MS Computer Science  
[GitHub](https://github.com/AjayRJ07)
