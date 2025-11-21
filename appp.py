import streamlit as st
import pandas as pd

# Simulated prediction function (replace with real model prediction if available)
def predict_heart_disease(input_df):
    age = input_df['age'].iloc[0]
    cp = input_df['cp'].iloc[0]
    chol = input_df['chol'].iloc[0]
    exang = input_df['exang'].iloc[0]
    height = input_df['height'].iloc[0]
    weight = input_df['weight'].iloc[0]

    # Example logic considering height and weight (can be replaced with real ML model)
    bmi = weight / ((height / 100) ** 2)
    
    if age > 60 and cp == 3 and bmi > 30:
        return 1, 0.90
    elif age > 50 and chol > 300:
        return 1, 0.70
    else:
        score = (age / 100) + (cp / 3) + (exang * 0.2) + (bmi / 100)
        return 0, min(0.99, max(0.01, score / 4))


st.title("Heart Disease Prediction")

# Background image CSS with the given image link
page_bg_img = """
<style>
.stApp {
    background-image: url("https://static.vecteezy.com/system/resources/thumbnails/038/959/449/small/ai-generated-heart-disease-awareness-a-visual-exploration-of-cardiovascular-health-photo.jpeg");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}
</style>
"""

st.markdown(page_bg_img, unsafe_allow_html=True)

# Input fields for user
age = st.number_input("Age", min_value=20, max_value=100, value=50)
cp = st.selectbox("Chest Pain Type (0-3)", options=[0, 1, 2, 3])
chol = st.number_input("Serum Cholesterol (mg/dl)", min_value=100, max_value=600, value=200)
exang = st.selectbox("Exercise Induced Angina", options=[0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
height = st.number_input("Height (cm)", min_value=100, max_value=250, value=170)
weight = st.number_input("Weight (kg)", min_value=30, max_value=200, value=70)

# Prepare input data
input_data = pd.DataFrame({
    'age': [age],
    'cp': [cp],
    'chol': [chol],
    'exang': [exang],
    'height': [height],
    'weight': [weight]
})

if st.button("Predict"):
    prediction, probability = predict_heart_disease(input_data)
    if prediction == 1:
        st.error(f"High risk of heart disease detected with probability {probability:.2f}")
    else:
        st.success(f"Low risk of heart disease with probability {probability:.2f}")
