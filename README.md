# 🎓 Student Performance Predictor

A machine learning-powered web application that predicts student academic performance based on various factors such as study hours, previous scores, attendance, and more.

![Project Status](https://img.shields.io/badge/status-Complete-green)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-2.0%2B-brightgreen)
![scikit-learn](https://img.shields.io/badge/scikit-learn-1.0%2B-orange)

## 📋 Project Overview

This project uses a Random Forest machine learning model to predict student final scores based on six input features. The application consists of:

- **Frontend**: A responsive HTML/CSS/JavaScript user interface
- **Backend**: A Flask REST API that serves predictions
- **ML Model**: A trained Random Forest regressor with R² = 0.7982

## ✨ Features

- 📊 Interactive form for entering student data
- 🤖 Machine learning-powered predictions using Random Forest
- 📱 Responsive design that works on desktop and mobile
- 🔄 Real-time predictions via REST API
- ✅ Input validation and error handling
- 📈 Performance feedback based on predicted score

## 🗂️ Project Structure

```
Student Performance Predictor/
├── spp.html          # Frontend HTML
├── spp.css           # Frontend CSS styling
├── spp.js            # Frontend JavaScript
├── TODO.md           # Implementation plan
├── README.md         # This file
└── backend/
    ├── app.py               # Flask backend API
    ├── train_model.py       # ML model training script
    ├── model.pkl           # Trained ML model
    └── requirements.txt     # Python dependencies
```

## 🚀 How to Use

### Prerequisites

- Python 3.x installed
- Web browser (Chrome, Firefox, Safari, etc.)

### Step 1: Install Dependencies

Navigate to the backend directory and install Python dependencies:

```
bash
cd backend
pip install -r requirements.txt
```

### Step 2: Train the Model (Optional)

The model is already trained and saved in `backend/model.pkl`. If you want to retrain it:

```
bash
cd backend
python train_model.py
```

This will:

- Generate synthetic training data
- Train both Linear Regression and Random Forest models
- Select the best model based on R² score
- Save the model to `model.pkl`
- Display feature importance

**Model Performance:**

- Random Forest R² Score: 0.7982
- Linear Regression R² Score: 0.7978

### Step 3: Run the Backend

Start the Flask API server:

```
bash
cd backend
python app.py
```

The API will be available at: **http://localhost:5000**

### Step 4: Run the Frontend

Simply open the HTML file in your web browser:

```
bash
# Option 1: Open directly
spp.html

# Option 2: Using Python's HTTP server
python -m http.server 8000
# Then open http://localhost:8000/spp.html
```

## 📡 API Endpoints

| Endpoint   | Method | Description       |
| ---------- | ------ | ----------------- |
| `/`        | GET    | API information   |
| `/health`  | GET    | Health check      |
| `/predict` | POST   | Make a prediction |

### Prediction Endpoint

**Request:**

```
json
POST /predict
{
    "study_hours": 4.5,
    "previous_score": 85.0,
    "attendance": 90.0,
    "sleep_hours": 7.0,
    "extracurricular": 3.0,
    "homework_hours": 10.0
}
```

**Response:**

```
json
{
    "predicted_score": 82.35,
    "status": "success",
    "input": {
        "study_hours": 4.5,
        "previous_score": 85.0,
        "attendance": 90.0,
        "sleep_hours": 7.0,
        "extracurricular": 3.0,
        "homework_hours": 10.0
    }
}
```

### Input Validation

| Field           | Range |
| --------------- | ----- |
| study_hours     | 0-24  |
| previous_score  | 0-100 |
| attendance      | 0-100 |
| sleep_hours     | 0-24  |
| extracurricular | 0-40  |
| homework_hours  | 0-50  |

## 🔬 Model Details

- **Algorithm**: Random Forest Regressor
- **Features**: 6 input features
- **Target**: Final score (0-100)
- **Training Samples**: 1000 synthetic data points
- **Train/Test Split**: 80/20
- **Performance**: R² = 0.7982

### Feature Importance

The model identifies the following factors as most important for predicting student performance:

1. **previous_score** - Strongest predictor
2. **study_hours** - Significant positive impact
3. **attendance** - Important factor
4. **homework_hours** - Contributes positively
5. **sleep_hours** - Moderate impact
6. **extracurricular** - Slight negative impact when excessive

## 📝 Final Project Summary

This Student Performance Predictor is a complete end-to-end machine learning project that demonstrates:

- ✅ **Full-stack development** with Flask and vanilla web technologies
- ✅ **Machine learning** using scikit-learn with model selection
- ✅ **REST API design** with proper error handling and validation
- ✅ **Responsive UI** with modern CSS and interactive JavaScript
- ✅ **Production-ready code** with documentation and clean structure

### Quick Start Commands

```
bash
# 1. Install dependencies
cd backend && pip install -r requirements.txt

# 2. Train model (optional)
python train_model.py

# 3. Run backend
python app.py

# 4. Open frontend
# Simply open spp.html in your browser
```

## 📄 License

This project is for educational purposes.

## 👤 Author

Created as a demonstration of machine learning web applications.

---

**Note**: The model was trained on synthetic data for demonstration purposes. For production use, real student data with proper privacy considerations would be required.
