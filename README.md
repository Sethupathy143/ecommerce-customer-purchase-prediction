# E-Commerce Customer Purchase Prediction

## Project Overview

E-Commerce Customer Purchase Prediction is a Machine Learning classification project that predicts whether an online customer will purchase a product based on their browsing activity and customer information.

The project uses different classification algorithms to understand customer purchasing behaviour and identify the best-performing prediction model.

A Streamlit web application is also developed to allow users to enter customer details and receive purchase predictions.

## Project Objectives

- Analyze e-commerce customer behaviour.
- Explore and understand customer purchasing patterns.
- Perform data preprocessing and exploratory data analysis.
- Train and compare multiple Machine Learning classification models.
- Evaluate model performance using classification metrics.
- Select and save the best-performing model.
- Build an interactive Streamlit application for customer purchase prediction.

## Dataset Information

**Dataset:** `ecommerce_customer_data.csv`

- Total records: 1,200
- Total columns: 13
- Target variable: `Purchase`
- Prediction classes: Yes / No
- Dataset type: Synthetic dataset created for educational and project practice.

### Dataset Features

| Column | Description |
|---|---|
| CustomerID | Unique customer identifier |
| Age | Customer age |
| Gender | Customer gender |
| DeviceType | Device used for browsing |
| TrafficSource | Source of website traffic |
| PagesViewed | Number of pages viewed |
| BrowsingMinutes | Time spent browsing |
| ProductsViewed | Number of products viewed |
| CartItems | Number of items added to cart |
| PreviousOrders | Number of previous orders |
| DiscountUsed | Whether a discount was used |
| Membership | Customer membership information |
| Purchase | Purchase outcome (Yes/No) |

## Machine Learning Algorithms

Three classification algorithms were implemented:

### 1. Logistic Regression
A supervised Machine Learning algorithm used for classification. It estimates the probability of a customer making a purchase.

### 2. Decision Tree Classifier
A tree-based classification algorithm that makes predictions using decision rules.

### 3. Random Forest Classifier
An ensemble learning algorithm that combines multiple decision trees to improve prediction performance.

## Project Workflow

1. Import required Python libraries.
2. Load the dataset using Pandas.
3. Perform initial data exploration.
4. Check missing values and duplicate records.
5. Perform Exploratory Data Analysis (EDA).
6. Separate input features and target variable.
7. Split the dataset into training and testing sets.
8. Perform data preprocessing.
9. Train Logistic Regression, Decision Tree, and Random Forest models.
10. Evaluate model performance.
11. Compare classification results.
12. Select the best-performing model.
13. Save the trained model using Joblib.
14. Perform customer purchase prediction.
15. Develop a Streamlit web application.

## Data Preprocessing

The following preprocessing techniques were used:

- **SimpleImputer:** Handles missing values.
- **Median Imputation:** Used for numerical features.
- **Most Frequent Imputation:** Used for categorical features.
- **StandardScaler:** Scales numerical features.
- **OneHotEncoder:** Converts categorical features into numerical representations.
- **ColumnTransformer:** Applies different preprocessing techniques to different columns.
- **Pipeline:** Combines preprocessing and model training into one workflow.

### Train-Test Split

- Training data: 80%
- Testing data: 20%
- Random state: 42
- Stratification: Used to maintain class proportions.

## Model Evaluation Results

The three classification models were evaluated using Accuracy, Precision, Recall, and F1 Score.

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 65.83% | 66.06% | 61.54% | 63.72% |
| Random Forest | 64.58% | 67.02% | 53.85% | 59.72% |
| Decision Tree | 56.25% | 57.14% | 41.03% | 47.76% |

### Best Performing Model

**Logistic Regression**

- Accuracy: 65.83%
- Precision: 66.06%
- Recall: 61.54%
- F1 Score: 63.72%

Logistic Regression achieved the highest accuracy and F1 Score among the three evaluated models. Therefore, it was selected as the best-performing model for this project.

## Evaluation Metrics

- **Accuracy:** Measures the overall percentage of correct predictions.
- **Precision:** Measures how many predicted purchases were actually purchases.
- **Recall:** Measures how many actual purchases were correctly identified.
- **F1 Score:** Represents the balance between Precision and Recall.
- **Confusion Matrix:** Shows the comparison between actual and predicted classes.

## Technologies and Libraries Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
MLProject-correction/
│
├── ecommerce_customer_data.csv
├── new_ml.ipynb
├── prediction.py
├── app.py
├── best_purchase_model.pkl
├── best_model_name.txt
├── requirements.txt
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| `ecommerce_customer_data.csv` | Customer dataset |
| `new_ml.ipynb` | Machine Learning implementation and evaluation |
| `prediction.py` | Predicts customer purchase using the saved model |
| `app.py` | Streamlit web application |
| `best_purchase_model.pkl` | Saved trained Machine Learning pipeline |
| `best_model_name.txt` | Stores the selected model name |
| `requirements.txt` | Required Python libraries |
| `README.md` | Project documentation |

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Sethupathy143/ecommerce-customer-purchase-prediction.git
```

### Step 2: Open the Project Folder

```bash
cd ecommerce-customer-purchase-prediction
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

## How to Run the Project

### Run the Prediction Script

```bash
python prediction.py
```

### Run the Streamlit Web Application

```bash
streamlit run app.py
```

After running the Streamlit command, open the local URL displayed in your terminal to use the application.

## Application Features

- Interactive customer information input.
- Customer purchase prediction.
- Predicts Yes or No.
- Uses the saved Machine Learning pipeline.
- Simple and user-friendly Streamlit interface.

## Future Improvements

- Improve model performance through further experimentation.
- Explore additional customer behaviour features.
- Test the model on more representative real-world data.
- Deploy the Streamlit application online.

## Conclusion

This project demonstrates how Machine Learning classification algorithms can be applied to predict e-commerce customer purchase behaviour.

By comparing Logistic Regression, Decision Tree, and Random Forest, Logistic Regression was selected as the best-performing model based on the evaluation results.

The trained model was saved using Joblib and integrated into an interactive Streamlit application.

## Author

**Sethupathy R**

GitHub: [@Sethupathy143](https://github.com/Sethupathy143)

**Project:** E-Commerce Customer Purchase Prediction