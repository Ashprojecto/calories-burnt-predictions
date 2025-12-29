# 🔥 Calories Burnt Prediction System (Flask + Machine Learning)

A complete **end-to-end Machine Learning project** that predicts the number of calories burned during physical activity based on physiological and workout parameters.  
The project covers **data analysis, feature engineering, model training, evaluation, and deployment using Flask**.

---

## 🚀 Project Overview

This project aims to predict **calories burned** using user workout and body data such as:
- Age
- Height
- Weight
- Workout duration
- Heart rate
- Body temperature
- Gender

The final trained model is deployed using **Flask**, allowing real-time predictions via a web interface or API endpoint.

---

## 🧠 Machine Learning Pipeline

### 1️⃣ Data Exploration & Understanding
- Dataset inspection (`info`, `describe`)
- Checked missing values (none found)
- Identified categorical and numerical features

### 2️⃣ Feature Engineering
- Converted `Gender` from categorical → numerical (`0 = Female`, `1 = Male`)
- Dropped irrelevant features (`User_ID`)
- Correlation analysis to understand feature relationships

### 3️⃣ Data Preprocessing
- Train-test split (80/20)
- Feature scaling using `StandardScaler`
- Outlier visualization for key features

### 4️⃣ Model Training & Evaluation
#### Models used:
- **Linear Regression (baseline)**
- **Random Forest Regressor (final model)**

#### Metrics:
- MAE
- MSE
- R² Score
- Cross-validation (5-fold)

✅ **Random Forest achieved R² ≈ 0.998**, indicating excellent predictive performance.

### 5️⃣ Feature Importance Analysis
- Identified key contributors:
  - Workout Duration
  - Heart Rate
  - Body Temperature
- Feature reduction experiments confirmed full feature set performs best

### 6️⃣ Model Persistence
- Saved trained model and scaler using `joblib`
- Ensured consistency between training and deployment pipeline

---

## 🌐 Model Deployment (Flask)

The trained model is deployed using **Flask**, enabling predictions.(run python.app)


---

## 📊 Key Results

| Model | R² Score |
|------|---------|
| Linear Regression | ~0.966 |
| Random Forest | ~0.998 |

---

## 🎯 What This Project Demonstrates

- Strong understanding of **ML fundamentals**
- Ability to choose and justify models
- Proper use of **cross-validation**
- End-to-end deployment experience
- Clean separation of training and inference pipelines

---

## 🚧 Future Improvements

- Model monitoring & logging
- User authentication
- Model explainability (SHAP)

---

## 👤 Author

**Ashish Sanjiv**  
Aspiring Data Scientist | Machine Learning Enthusiast  

---

⭐ If you find this project helpful, consider giving it a star!

