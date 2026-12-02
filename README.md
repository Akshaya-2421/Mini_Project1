#  House Price Prediction Using Machine Learning

##  Project Overview

House Price Prediction is a machine learning-based web application developed to predict the price of a house based on its features and location.

In this project, I developed an interactive dashboard using Python Flask, HTML and CSS. Users can enter house details such as the number of bedrooms, bathrooms, living area, lot area, floors, waterfront, view, condition, year built, renovation year, city and country.

After entering all the required details, users can click the **Predict Price** button to get the estimated house price.

The main aim of this project is to understand how machine learning can be used to predict house prices and how a trained model can be integrated into a web application.

##  Project Objectives

- To predict house prices using machine learning.
- To understand the relationship between house features and their prices.
- To accept user inputs through an interactive web dashboard.
- To integrate a trained machine learning model with Flask.
- To display the predicted house price in a user-friendly format.

##  Technologies Used

- **Python** – Backend programming.
- **Machine Learning** – House price prediction.
- **Flask** – Web application development.
- **Pandas** – Data handling and preprocessing.
- **NumPy** – Numerical operations.
- **Scikit-learn** – Machine learning model support.
- **HTML** – Dashboard structure.
- **CSS** – Dashboard styling and design.
- **Pickle** – Saving and loading the trained model.

##  Input Features

The application accepts 14 inputs:

| No. | Feature |
|---|---|
| 1 | Bedrooms |
| 2 | Bathrooms |
| 3 | Sqft Living |
| 4 | Sqft Lot |
| 5 | Floors |
| 6 | Waterfront |
| 7 | View |
| 8 | Condition |
| 9 | Sqft Above |
| 10 | Sqft Basement |
| 11 | Year Built |
| 12 | Year Renovated |
| 13 | City |
| 14 | Country |

City and country values are encoded into numerical values before prediction.

- City: Encoded from 0 to 43.
- Country: USA = 0.

##  How the Project Works

1. The user opens the House Price Prediction dashboard.
2. The user enters all 14 house details.
3. The Flask application collects the input values.
4. The categorical values are represented using the numerical encoding used during training.
5. The input values are converted into a Pandas DataFrame.
6. The trained machine learning model loads the input and generates a prediction.
7. The predicted house price is displayed on the dashboard.

##  Project Structure

```text
House-Price-Prediction/
│
├── app.py
│
├── Mini_Project.pkl
│
├── requirements.txt
│
└── templates/
    └── index.html
```

##  Installation and Execution

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Open the project folder**

```bash
cd House-Price-Prediction
```

**Step 3: Install the required libraries**

```bash
pip install -r requirements.txt
```

**Step 4: Run the Flask application**

```bash
python app.py
```

**Step 5: Open the dashboard**

Open the following URL in your browser:

```text
http://127.0.0.1:5000/
```

Enter the house details and click Predict Price to get the estimated result.

##  Dashboard Features

- Simple and user-friendly interface.
- Attractive background and colour combinations.
- Two-column layout for entering house details.
- Dropdown selection for city and country.
- Input validation using HTML form fields.
- Green prediction button.
- Separate section to display the predicted house price.
- Flask integration for real-time predictions.

##  Project Outcome

Through this project, I learned how to integrate a trained machine learning model with a Flask web application. I also gained practical experience in handling user inputs, working with Pandas DataFrames, encoding categorical data and displaying machine learning predictions through an interactive dashboard.

##  Future Improvements

- Improve prediction accuracy through model evaluation and tuning.
- Add more location-based features.
- Improve dashboard responsiveness.
- Deploy the application online so users can access it from anywhere.

---

**Project:** House Price Prediction Using Machine Learning  
**Developed by:** Akshaya
