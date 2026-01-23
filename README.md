# Car Price Prediction – End-to-End MLOps Project

This project is an end-to-end Machine Learning application to predict car prices, deployed using Flask, Docker, GitHub Actions, and Render Cloud.

The goal of this project is to demonstrate a complete MLOps workflow from model training to cloud deployment with CI/CD.

---

## 🔧 Tech Stack

- Python  
- Pandas, NumPy, Scikit-learn  
- Flask (Web API + UI)  
- Docker (Containerization)  
- Git & GitHub (Version Control)  
- GitHub Actions (CI Pipeline)  
- Render Cloud (Production Deployment)  

---

## 📂 Project Structure

car_price_prediction/
│
├── app.py # Flask application
├── requirements.txt # Python dependencies
├── Dockerfile # Docker configuration
├── README.md # Project documentation
│
├── price_prediction.pkl # Trained ML model
├── label_encoders.pkl # Label encoders
├── car_price_dataset.csv # Dataset
├── price_prediction.ipynb # Training notebook
│
├── templates/
│ └── index.html # Frontend UI
│
└── .github/
└── workflows/
└── docker-ci.yml # GitHub Actions CI pipeline


---

## 🧠 Machine Learning Workflow

1. Data Cleaning & Preprocessing  
2. Feature Selection & Label Encoding  
3. Train-Test Split  
4. Model Training using Linear Regression  
5. Model Evaluation  

### 📊 Model Performance

- R2 Score : 0.91  
- MAE      : 793  
- RMSE     : 904  

---

## 🌐 Deployment Workflow (MLOps Pipeline)

Dataset
↓
Model Training (Scikit-learn)
↓
Save Model (.pkl)
↓
Flask API + HTML UI
↓
Docker Containerization
↓
GitHub Repository
↓
GitHub Actions (CI Pipeline)
↓
Render Cloud Deployment
↓
LIVE ML WEB APPLICATION 

Run Container
docker run -p 5000:5000 car-price-app


Open in browser:

http://localhost:5000

☁️ Live Deployment

The application is deployed on Render Cloud with automatic deployment using GitHub Actions.

🔗 Live App URL: (https://car-price-prediction-1-az5n.onrender.com)

👨‍💻 Author

Gokul Kul
Aspiring Machine Learning Engineer 
