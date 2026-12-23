# 🛍️ Amazon Product Review Sentiment Analysis

## 📌 Project Overview

Amazon Product Review Sentiment Analysis is a Machine Learning project that analyzes customer reviews and classifies them into two sentiment categories: **Positive** and **Negative**.

The system uses Natural Language Processing (NLP) techniques and a Logistic Regression classification model to understand customer opinions from written product reviews.

Users can enter a product review through a simple Streamlit web application and receive an instant sentiment prediction.

## 🎯 Project Objectives

- Analyze Amazon customer product reviews.
- Clean and preprocess text data.
- Convert text into numerical features using TF-IDF.
- Train a Machine Learning classification model.
- Predict whether a review is positive or negative.
- Evaluate model performance using accuracy and F1-score.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorization
- Logistic Regression
- Streamlit
- Joblib

## 📂 Project Structure

```text
Amazon-Review-Sentiment-Analysis/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── models/
    ├── sentiment_model.pkl
    └── tfidf_vectorizer.pkl
```

## 📊 Dataset

The project uses an Amazon product review dataset obtained from Hugging Face.

**Dataset:** Cleanlab Amazon Reviews

The dataset contains:
- Review text
- Sentiment labels (Positive and Negative)

Dataset source:

https://huggingface.co/datasets/Cleanlab/amazon-reviews

## ⚙️ Project Workflow

### 1. Data Collection
Loaded Amazon product reviews from the dataset.

### 2. Data Preprocessing
- Removed missing values.
- Removed duplicate reviews.
- Converted text into lowercase.
- Removed HTML tags and URLs.
- Removed special characters and unnecessary spaces.

### 3. Feature Extraction
Used **TF-IDF (Term Frequency–Inverse Document Frequency)** to convert text reviews into numerical features.

### 4. Model Training
Trained a **Logistic Regression** classification model using Scikit-learn.

### 5. Model Evaluation
Evaluated the trained model using:
- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

### 6. Sentiment Prediction
The trained model predicts whether a newly entered product review is positive or negative.

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Tiranya123/Amazon-Review-Sentiment-Analysis.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Amazon-Review-Sentiment-Analysis
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
python -m streamlit run app.py
```

### Step 5: Open the Application

Open the following URL in your browser:

```text
http://localhost:8501
```

## 💡 Example Predictions

| Customer Review | Predicted Sentiment |
|---|---|
| This product is amazing. I absolutely love it. | Positive |
| Excellent quality and worth every penny. | Positive |
| Very poor quality and completely disappointed. | Negative |
| Terrible experience. I will never buy this again. | Negative |

## 📈 Model Performance

The model is evaluated using the following metrics:

- Accuracy
- Precision
- Recall
- F1-score

*Actual evaluation results can be added here after model evaluation.*

## 👩‍💻 Author

**Tiranya Methyanie**

Computer Engineering Undergraduate

GitHub: https://github.com/Tiranya123

## 🏁 Conclusion

This project demonstrates how Machine Learning and Natural Language Processing can be used to analyze customer opinions from product reviews.

By combining TF-IDF feature extraction with Logistic Regression, the application provides an automated approach to classifying Amazon product reviews as positive or negative.

---

⭐ If you find this project interesting, feel free to explore the repository!