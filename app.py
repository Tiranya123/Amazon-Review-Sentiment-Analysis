import streamlit as st
import joblib
import re

st.set_page_config(
    page_title="Amazon Review Sentiment Analyzer",
    page_icon="🛍️",
    layout="centered"
)

model = joblib.load("models/sentiment_model.pkl")
tfidf = joblib.load("models/tfidf_vectorizer.pkl")


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"<.*?>", " ", text)
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


st.title("🛍️ Amazon Product Review Analyzer")

st.write(
    "Analyze customer reviews using Machine Learning "
    "and discover whether customers feel positive or negative."
)

st.divider()

st.subheader("Enter Your Product Review")

review = st.text_area(
    "Write your Amazon product review below:",
    placeholder="Example: This product is amazing. I absolutely love it!",
    height=150
)

if st.button("Analyze Review", use_container_width=True):

    if review.strip():

        cleaned_review = clean_text(review)

        if not cleaned_review:
            st.warning("Please enter a valid review.")

        else:
            review_features = tfidf.transform([cleaned_review])
            prediction = model.predict(review_features)[0]

            st.divider()
            st.subheader("Sentiment Analysis Result")

            if prediction == "positive":
                st.success("😊 Positive Review")
            else:
                st.error("😞 Negative Review")

            st.write("Original Review:")
            st.info(review)

    else:
        st.warning("Please enter a review first.")

st.divider()

st.caption(
    "Powered by Python, Scikit-learn, TF-IDF and Logistic Regression."
)