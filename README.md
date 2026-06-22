# 🌱 AgriCrop - AI Powered Plant Disease Detection System

## Overview

AgriCrop is an AI-powered plant disease detection web application that helps identify crop diseases from leaf images using Deep Learning. The system uses a MobileNetV2 model trained on plant leaf datasets and provides real-time disease predictions through a FastAPI backend and a user-friendly web interface.

---

## Features

✅ Upload crop leaf images

✅ AI-based disease detection using MobileNetV2

✅ Real-time prediction through FastAPI

✅ Confidence score generation

✅ Responsive web interface

✅ Supports Tomato and Potato disease classification

---

## Technology Stack

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* FastAPI
* Python

### AI / Machine Learning

* PyTorch
* MobileNetV2
* TorchVision

### Development Tools

* Git
* GitHub
* VS Code

---

## Project Architecture

User Uploads Leaf Image
↓
Frontend (HTML/CSS/JavaScript)
↓
FastAPI Backend
↓
MobileNetV2 Model
↓
Disease Prediction
↓
Confidence Score
↓
Results Displayed

---

## Dataset

PlantVillage Dataset

Classes Used:

* Potato___Early_blight
* Potato___Late_blight
* Potato___healthy
* Tomato_Early_blight
* Tomato_Late_blight
* Tomato_healthy

---

## Sample Prediction

Input:

Leaf Image

Output:

Disease: Tomato_healthy

Confidence: 98.26%

---

## Installation

### Clone Repository

```bash
git clone https://github.com/VARUN30C4/AgriCrop.git
cd AgriCrop
```

### Create Virtual Environment

```bash
cd backend

python -m venv venv

venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Backend

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

### Run Frontend

```bash
cd frontend

python -m http.server 5500
```

Frontend URL:

```text
http://127.0.0.1:5500
```

---

## Project Structure

```text
AgriCrop
│
├── backend
│   ├── main.py
│   ├── train.py
│   ├── requirements.txt
│
├── frontend
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── models
│   └── mobilenet_model.pth
│
├── dataset
│
└── README.md
```

---

## Future Enhancements

* MongoDB Integration
* Prediction History Dashboard
* Disease Treatment Recommendations
* User Authentication
* Cloud Deployment using Render and Netlify
* Multi-Crop Disease Detection
* Geospatial Farm Monitoring

---

## Author

**Vadlapudi Varun Kumar**

B.Tech – Artificial Intelligence & Data Science

NBKR Institute of Science & Technology

GitHub: https://github.com/VARUN30C4

---

## License

This project is developed for educational and research purposes.
