
LIVE DEMO --https://badal-singh.streamlit.app/

This project is designed to predict the likelihood of a patient having heart disease using machine learning techniques. The dataset used contains various health indicators and patient information to train and evaluate predictive models.

Heart Disease Prediction System Using Machine Learning Overview This project aims to develop an intelligent system to predict the likelihood of a patient having heart disease using various clinical and demographic parameters. The model is trained on a historical dataset of heart disease patients and leverages machine learning algorithms to identify patterns and risk factors associated with heart disease. The goal is to support early diagnosis and aid healthcare professionals in timely intervention.

Dataset The project uses the Cleveland Heart Disease dataset sourced from the UCI Machine Learning Repository and/or similar datasets publicly available on platforms like Kaggle. It contains records of patients with and without heart disease and several medical features.

Key Features: Age

Sex

Chest Pain Type

Resting Blood Pressure

Serum Cholesterol

Fasting Blood Sugar

Resting Electrocardiographic Results

Maximum Heart Rate Achieved

Exercise-Induced Angina

ST Depression Induced by Exercise Relative to Rest

Slope of the Peak Exercise ST Segment

Number of Major Vessels Colored by Fluoroscopy

Thalassemia

Project Modules

Data Preprocessing: Loading and cleaning the dataset.
Handling missing values.

Encoding categorical variables.

Feature selection using Recursive Feature Elimination or other techniques.

Data normalization or scaling.

Exploratory Data Analysis (EDA) Visualization of distribution of features.
Understanding relationships and correlations between features.

Identifying key factors influencing heart disease.

Model Training and Evaluation Splitting dataset into training and testing sets.
Training multiple machine learning models such as Logistic Regression, Decision Tree, Random Forest, K-Nearest Neighbors (KNN), Support Vector Machine (SVM), and Artificial Neural Networks (ANN).

Evaluating models using metrics such as Accuracy, Precision, Recall, F1-Score, and ROC-AUC.

Selecting the best-performing model for deployment.

Prediction Interface Building a user-friendly interface (e.g., web application using Flask or Streamlit) for inputting patient data.
Validating inputs on the client side.

Displaying prediction results with risk probability.

Optional: Recommending nearby doctors or medical advice based on prediction.

Installation and Usage Requirements Python 3.7+

pandas

numpy

scikit-learn

matplotlib

seaborn

Flask or Streamlit (for web interface)

Jupyter Notebook (optional)

Setup Instructions Clone the repository:

text git clone https://github.com/yourusername/heart-disease-prediction.git cd heart-disease-prediction Install dependencies:

text pip install -r requirements.txt Run data preprocessing and exploratory data analysis notebooks/scripts.

Train the model by running the training script or notebook.

Launch the web application:

text flask run or

text streamlit run app.py Input patient parameters on the web interface and obtain heart disease risk predictions.

Model Performance The selected model achieves an accuracy of around 85-90% on test data.

Performance is assessed through a confusion matrix, ROC curve, and classification reports.

Ensemble and deep learning models can further improve prediction accuracy.

Future Enhancements Integration with real-time patient monitoring devices.

Deployment on cloud platforms for scalable access.

Expanding the dataset for better generalisation.

Incorporating other clinical parameters and imaging data.

This detailed README covers the background, dataset, key procedures, usage, and future work for a heart disease prediction machine learning project. It can be customised according to your specific implementation and tools used
