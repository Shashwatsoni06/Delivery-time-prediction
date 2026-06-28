# 🍔 AI Food Delivery Time Predictor

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-red?logo=streamlit)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine_Learning-orange?logo=scikitlearn)
![Random Forest](https://img.shields.io/badge/Random_Forest-Regressor-success)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-blue?logo=pandas)
![License](https://img.shields.io/badge/License-MIT-green)

</p>

---

# 📖 Overview

**AI Food Delivery Time Predictor** is an end-to-end Machine Learning application that estimates the expected delivery time of a food order based on real-world delivery conditions.

The application leverages an **Optimized Random Forest Regressor** trained on delivery-related features such as distance, traffic, weather, vehicle type, preparation time, and courier experience.

Built with **Python** and **Streamlit**, the project demonstrates the complete machine learning workflow—from preprocessing and model training to deployment through an interactive web interface.

---

# ✨ Features

- 🍔 Predict food delivery time instantly
- 🚴 Interactive and user-friendly Streamlit interface
- 🌦️ Supports multiple weather conditions
- 🚦 Accounts for traffic levels
- 🚗 Considers different vehicle types
- ⏱️ Includes preparation time and courier experience
- 🤖 Machine Learning-powered predictions
- ⚡ Instant prediction with intelligent status messages

---

# 🛠️ Tech Stack

| Category | Technologies |
|-----------|--------------|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Algorithm | Optimized Random Forest Regressor |
| Data Processing | Pandas |
| Model Serialization | Pickle |
| Web Framework | Streamlit |

---

# 📂 Project Structure

```text
Delivery-time-prediction/
│
├── main.py
├── requirements.txt
├── README.md
│
├── optimized_random_forest_model.pkl
└── label_encoders_all.pkl
```

---

# 📊 Model Inputs

The model predicts delivery time using the following features:

- 📍 Distance (KM)
- 🌦️ Weather Condition
- 🚦 Traffic Level
- 🕒 Time of Day
- 🚗 Vehicle Type
- 🍳 Food Preparation Time
- 👨‍💼 Courier Experience

---

# ⚙️ How It Works

1. User enters delivery information.
2. Categorical inputs are transformed using trained Label Encoders.
3. Numerical and encoded features are combined into a prediction dataset.
4. The Optimized Random Forest model predicts the estimated delivery time.
5. The application displays:
   - Estimated delivery time
   - Delivery status message

---

# 🧠 Machine Learning Pipeline

### Data Preprocessing

- Data Cleaning
- Label Encoding
- Feature Engineering
- Dataset Preparation

### Model

The prediction model uses:

- **Optimized Random Forest Regressor**

The trained model and label encoders are stored using Pickle for efficient deployment.

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/Shashwatsoni06/Delivery-time-prediction.git
```

## Navigate to Project

```bash
cd Delivery-time-prediction
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run main.py
```

---

# 📦 Dependencies

- Streamlit
- Pandas
- Scikit-learn
- NumPy
- Pickle

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

# 📸 Application Preview

## 🏠 Home Screen

> <img width="2872" height="1448" alt="image" src="https://github.com/user-attachments/assets/c3f6cf4e-f9db-44f8-9d40-6c6a9406429d" />


---

## ⏱️ Delivery Time Prediction

> <img width="2880" height="1444" alt="image" src="https://github.com/user-attachments/assets/0dbe3649-47a6-4471-91db-becc38900ddf" />


---

# 💡 Learning Outcomes

This project provided hands-on experience with:

- Regression-based Machine Learning
- Random Forest Regressor
- Feature Encoding
- Model Serialization using Pickle
- Streamlit Deployment
- Interactive UI Development
- End-to-End Machine Learning Workflow

---

# 🔮 Future Improvements

- Google Maps API integration
- Real-time traffic information
- Weather API integration
- Route optimization
- Restaurant location support
- Delivery tracking dashboard
- Batch prediction using CSV upload
- Cloud deployment using AWS or Azure

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push your branch
5. Open a Pull Request

---

# 👨‍💻 Author

## Shashwat Soni

- 💼 LinkedIn: https://www.linkedin.com/in/shashwat-soni/
- 💻 GitHub: https://github.com/Shashwatsoni06
- Live Demo: https://delivery-time-prediction-frjpayum5dm3bwcymb9akf.streamlit.app/

---

# ⭐ Support

If you found this project useful:

⭐ Star this repository

🍴 Fork it

📢 Share it with others

---

<p align="center">

**Built with ❤️ using Python, Random Forest, Machine Learning & Streamlit**

</p>
