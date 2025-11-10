# -----------------------------------------------
# Mini Project: House Price Prediction using Linear Regression + Web Frontend
# -----------------------------------------------

from flask import Flask, render_template_string, request
from sklearn.linear_model import LinearRegression
import numpy as np
import pandas as pd
import pickle
import os

# ------------------ TRAIN MODEL ------------------

# Dataset (Area vs Price)
data = {
    'Area_sqft': [1000,1200,1500,1800,2000,2200,2500,2700,3000,3500],
    'Price_Lakhs': [50,55,65,70,80,85,95,100,110,125]
}
df = pd.DataFrame(data)

# Features and labels
X = df[['Area_sqft']]
Y = df['Price_Lakhs']

# Train Linear Regression model
model = LinearRegression()
model.fit(X, Y)

# Save model for reuse
pickle.dump(model, open('model.pkl', 'wb'))

# ------------------ FLASK APP ------------------

app = Flask(__name__)
model = pickle.load(open('model.pkl', 'rb'))

# HTML + CSS Template (using Flask render_template_string)
HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>House Price Prediction</title>
    <style>
        body {
            background: linear-gradient(135deg, #8EC5FC 0%, #E0C3FC 100%);
            font-family: 'Poppins', sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }
        .container {
            background: white;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            padding: 40px;
            text-align: center;
            width: 350px;
        }
        h1 {
            color: #4A148C;
        }
        input {
            width: 90%;
            padding: 10px;
            margin-top: 15px;
            border: 2px solid #4A148C;
            border-radius: 10px;
            outline: none;
            text-align: center;
        }
        button {
            background-color: #4A148C;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 10px;
            margin-top: 20px;
            cursor: pointer;
            transition: 0.3s;
        }
        button:hover {
            background-color: #7B1FA2;
        }
        .result {
            margin-top: 25px;
            padding: 15px;
            background: #E1BEE7;
            border-radius: 10px;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🏠 House Price Prediction</h1>
        <p>Enter the area (in sq.ft) to predict the price</p>
        <form action="/predict" method="POST">
            <input type="number" name="area" placeholder="Enter Area (sq.ft)" required>
            <button type="submit">Predict</button>
        </form>
        {% if prediction_text %}
        <div class="result">{{ prediction_text }}</div>
        {% endif %}
    </div>
</body>
</html>
"""

# Home route
@app.route('/')
def home():
    return render_template_string(HTML_PAGE)

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    try:
        area = float(request.form['area'])
        input_data = np.array([[area]])
        prediction = model.predict(input_data)
        price = round(prediction[0], 2)
        return render_template_string(HTML_PAGE, prediction_text=f'Predicted Price: ₹{price} Lakhs')
    except:
        return render_template_string(HTML_PAGE, prediction_text="Error: Invalid input!")

# Run app
if __name__ == '__main__':
    print("🚀 Starting Flask Server... open http://127.0.0.1:5000/")
    app.run(debug=True)
