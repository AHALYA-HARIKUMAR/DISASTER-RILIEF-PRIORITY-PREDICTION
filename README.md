# 🌍 Disaster Priority Prediction System

## 📌 Overview

The Disaster Priority Prediction System is a Machine Learning project developed to identify and classify disaster affected regions based on the urgency of rescue and resource allocation. The main objective of this project is to support faster decision making during disaster situations by predicting the priority level of affected areas.

The system classifies regions into three categories:

* 🟢 Low Priority
* 🟡 Medium Priority
* 🔴 Immediate Rescue Required

By analyzing disaster related data, the model helps determine which regions require immediate attention and emergency response.

---

# 🎯 Objective

The primary objective of this project is to build a predictive Machine Learning model that can accurately classify disaster affected regions according to their rescue priority level.

### The project aims to:

* 🚑 Improve disaster response planning
* 📊 Assist emergency management teams in decision making
* ⏱️ Reduce response time during critical situations
* 🤖 Analyze disaster related patterns using Machine Learning techniques

---

# 📂 Dataset Challenges

The dataset contained several real world data issues that required preprocessing before model training.

### Preprocessing techniques performed:

* 🧹 Handling Missing Values
  The dataset contained null and incomplete values which were treated using suitable preprocessing methods.

* 📉 Outlier Treatment
  Outliers were identified and treated to improve model stability and prediction performance.

* ⚖️ Handling Imbalanced Data
  The dataset was imbalanced across the target classes. SMOTE was used to balance the dataset and improve model learning.

---

# 🤖 Machine Learning Models Used

Multiple classification algorithms were implemented and compared to identify the best performing model.

### Models used in this project:

* K Nearest Neighbors KNN
* Naive Bayes
* Support Vector Machine SVM
* Decision Tree Classifier
* Random Forest Classifier

---

# 🏆 Best Performing Model

After comparing the performance of all models, the Decision Tree Classifier achieved the highest accuracy and was selected as the final model for prediction.

---

# ⚙️ Hyperparameter Tuning

To improve model performance, hyperparameter tuning was performed using GridSearchCV.

### Parameters optimized:

* Criterion
* Max Depth
* Min Samples Split
* Min Samples Leaf
* Max Features

This helped improve the overall efficiency and accuracy of the Decision Tree model.

---

# 📈 Model Evaluation

The model performance was evaluated using multiple evaluation metrics.

* 📊 Confusion Matrix
  Used to compare actual and predicted class values.

* 📝 Classification Report
  Used to evaluate Precision Recall and F1 Score for each class.

* 🎯 Accuracy Score
  The final model achieved an accuracy of 68 percent.

---

# 💻 Streamlit Interface

A simple Streamlit interface was created to allow users to interact with the model and visualize prediction results easily.

### Features of the interface:

* User friendly input system
* Real time prediction display
* Easy interaction with the trained model

---

# 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit Learn
* Matplotlib
* Seaborn
* Streamlit

---

# 📚 Key Learnings

* Worked with real world datasets containing missing values and outliers
* Learned techniques for handling imbalanced datasets using SMOTE
* Compared multiple Machine Learning classification models
* Performed hyperparameter tuning using GridSearchCV
* Understood the complete Machine Learning workflow from preprocessing to prediction

---

# 🚀 Future Improvements

* Improve prediction accuracy using advanced Machine Learning and Deep Learning models
* Use real time disaster datasets for live prediction
* Add interactive visual dashboards for better analysis
* Enhance the Streamlit interface with more features

---
