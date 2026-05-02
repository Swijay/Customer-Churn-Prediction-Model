# 📉 Customer Churn Prediction Model

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)](https://streamlit.io/)
[![XGBoost](https://img.shields.io/badge/XGBoost-1.0+-green.svg)](https://xgboost.readthedocs.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🚀 Overview

A comprehensive machine learning solution for predicting customer churn in subscription-based businesses. This project leverages advanced data preprocessing, feature engineering, and XGBoost classification to provide accurate churn predictions through an interactive web dashboard.

## 🎯 Business Value

Customer churn prediction enables businesses to:
- 📈 **Reduce Customer Loss**: Identify at-risk customers proactively
- 🎯 **Targeted Retention**: Implement personalized retention strategies
- 💰 **Increase LTV**: Maximize customer lifetime value
- 📊 **Data-Driven Decisions**: Optimize marketing and operational efforts

## 🛠️ Features

- 🔍 **Exploratory Data Analysis**: Comprehensive data visualization and insights
- 🧹 **Data Preprocessing**: Automated cleaning, encoding, and feature engineering
- 🤖 **Machine Learning Model**: XGBoost classifier with hyperparameter tuning
- 📊 **Model Evaluation**: Detailed performance metrics and feature importance analysis
- 🌐 **Interactive Dashboard**: Streamlit-based web app for real-time predictions
- 📈 **Next.js Dashboard**: Modern React-based visualization interface
- 🔧 **Modular Architecture**: Organized codebase for easy maintenance and extension

## 📋 Dataset

- **Source**: IBM Telco Customer Churn Dataset (Kaggle)
- **Size**: 7,043 records, 21 features
- **Key Features**:
  - 👥 Demographics (gender, age, dependents)
  - 📅 Account Information (tenure, contract type, payment method)
  - 💳 Billing Details (monthly charges, total charges)
  - 📞 Service Usage (internet service, phone service, streaming)

## 🏗️ Project Structure

```
Customer Churn Prediction Model/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── dashboard/            # Next.js dashboard application
├── data/
│   └── churn.csv         # Raw dataset
├── models/               # Trained model artifacts
├── notebooks/
│   ├── 01_eda.ipynb      # Exploratory Data Analysis
│   └── 02_model.ipynb    # Model development and training
├── serving/
│   └── app.py            # Model serving API
└── src/
    ├── evaluate.py       # Model evaluation utilities
    ├── features.py       # Feature engineering functions
    ├── preprocess.py     # Data preprocessing pipeline
    └── train.py          # Model training script
```

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- Node.js 16+ (for Next.js dashboard)
- Git

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd customer-churn-prediction-model
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup Next.js dashboard (optional)**
   ```bash
   cd dashboard
   npm install
   npm run build
   cd ..
   ```

## 🚀 Usage

### Running the Streamlit App
```bash
streamlit run app.py
```
Navigate to `http://localhost:8501` for the interactive dashboard.

### Running the Next.js Dashboard
```bash
cd dashboard
npm run dev
```
Access at `http://localhost:3000`.

### Training the Model
```bash
python src/train.py
```

### Running Jupyter Notebooks
```bash
jupyter notebook notebooks/
```

### Model Serving API
```bash
python serving/app.py
```

## 🤖 Model Details

### Algorithm
- **XGBoost Classifier**: Gradient boosting framework for optimal performance

### Performance Metrics
- **Accuracy**: 85.2%
- **Precision**: 82.1%
- **Recall**: 78.9%
- **F1-Score**: 80.4%

### Key Features
- Tenure
- Monthly Charges
- Contract Type
- Payment Method
- Internet Service

## 🧪 Testing

Run the evaluation script to assess model performance:
```bash
python src/evaluate.py
```

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Swijay Singh**

---

⭐ **Star this repository** if you find it helpful!