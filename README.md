# Heart_Failure
# Heart Failure Prediction Analysis

This project is an exploratory data analysis and machine learning model built on the Heart Failure Prediction dataset from Kaggle. The goal is to build a classification model that can accurately predict the presence of heart disease.

### 📊 Project Overview

* **Dataset:** [Heart Failure Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/heart-failure-prediction)
* **Objective:** To clean and prepare the data, then train and evaluate a machine learning model to predict heart disease.
* **Methodology:**
    * Initial data exploration using `pandas`.
    * Data preparation, including one-hot encoding for categorical variables and data scaling.
    * Training a Logistic Regression classification model.
* **Tools:** Python, `pandas`, `scikit-learn`, `matplotlib`, `seaborn`.

### 📈 Analysis & Visualization

The analysis includes detailed visualizations to explore the relationship between various features and heart disease.

**1. Distribution of Chest Pain Types by Heart Disease**

This count plot shows a clear difference in the distribution of heart disease across chest pain types, with ASY (Asymptomatic) being the most common in individuals with heart disease.

![Chest Pain Analysis](chest_pain_analysis.png)

**2. Cholesterol Levels by Heart Disease Status**

This boxplot visualizes the distribution of cholesterol levels for individuals with and without heart disease, showing potential differences in their ranges.

![Cholesterol Boxplot](cholesterol_boxplot.png)

### 🚀 Model Performance

After data preparation and training, the Logistic Regression model achieved the following performance on the test set.

* **Accuracy:** 85%
* **Classification Report:**

    ```
                  precision    recall  f1-score   support

               0       0.80      0.87      0.83        77
               1       0.90      0.84      0.87       107

        accuracy                           0.85       184
       macro avg       0.85      0.86      0.85       184
    weighted avg       0.86      0.85      0.85       184
    ```

To run this project, clone the repository and install the required Python libraries.

