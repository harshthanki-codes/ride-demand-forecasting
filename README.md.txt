🚖 Ride Demand Forecasting ML Pipeline

Hi! 👋
This project is something I built out of curiosity about how companies like OLA or Uber manage to predict ride demand so accurately across different locations and time periods.
It’s an end-to-end machine learning pipeline that predicts hourly ride demand using synthetic data I generated myself, followed by data analysis, model training, and deployment using FastAPI.

📍 Project Overview

Ride-hailing platforms rely heavily on demand forecasting to optimize driver allocation, pricing, and reduce customer wait times.
In this project, I tried to replicate a simplified version of that system — building everything from scratch, including the dataset, feature engineering, and model deployment.
⚙️ Tech Stack

Languages & Tools:
Python, Pandas, NumPy, Scikit-Learn, XGBoost, Matplotlib, Seaborn, FastAPI, Uvicorn, Joblib

🧩 Project Structure
ride-demand-forecasting-ml-pipeline/
│── data/
│   └── ride_demand.csv
│
│── notebooks/
│   ├── EDA.ipynb
│   └── Model_Training.ipynb
│
│── saved_models/
│   └── demand_model.pkl
│
│── src/
│   ├── generate_data.py
│   └── api.py
│
│── requirements.txt
│── README.md

📊 Dataset

Since no real ride-demand data is publicly available, I generated a synthetic dataset for a 3-month period (January–March 2023).
Each record represents an hour of demand for one of five locations.

Feature	Description
timestamp	Hourly time interval
location	Region code (A–E)
weather	sunny / rainy / cloudy
demand	Number of ride requests

There are around 2,160 rows in total (24 hours × 90 days).

🔍 Exploratory Data Analysis (EDA)

I explored how demand fluctuates by hour, day, location, and weather.
Some quick insights:

Demand peaks around morning (9 AM) and evening (6 PM) hours.

Rainy weather tends to increase ride requests.

Some locations consistently show higher demand than others.

The EDA plots are available inside notebooks/EDA.ipynb.

🧠 Feature Engineering

To make the data suitable for time-series style forecasting, I created:

Lag features: lag_1, lag_2, lag_3

Rolling averages: rolling_3, rolling_6

Time-based features: hour, day

Categorical encoding: one-hot encoded location and weather

🤖 Model Training

I used an XGBoost Regressor — a strong and efficient boosting algorithm for tabular data.

Hyperparameters used:

n_estimators = 300
learning_rate = 0.1
max_depth = 6
subsample = 0.8
colsample_bytree = 0.8


After training, the model achieved:

Metric	Score
MAE	~7–10
RMSE	~10–15

The final model is saved in the saved_models folder as demand_model.pkl.

🌐 API Deployment

Once the model was ready, I deployed it using FastAPI so that predictions can be made via HTTP requests — just like a real-world production system.

How to run the API locally:

uvicorn src.api:app --reload


Then open your browser at:
👉 http://127.0.0.1:8000/docs

You’ll see an interactive Swagger UI where you can test predictions.

Sample input:

{
  "lag_1": 100,
  "lag_2": 120,
  "lag_3": 95,
  "rolling_3": 103,
  "rolling_6": 110,
  "hour": 15,
  "day": 2,
  "location_B": 1,
  "location_C": 0,
  "location_D": 0,
  "location_E": 0,
  "weather_rainy": 0,
  "weather_sunny": 1
}


Sample output:

{
  "predicted_demand": 83.15
}

💼 Business Use-Case

This type of system could help companies like OLA or Uber to:

Forecast ride demand in advance

Assign drivers efficiently across areas

Adjust surge pricing dynamically

Improve customer satisfaction by reducing waiting times

🚀 How to Run This Project

1️⃣ Clone the repo

git clone <your_repo_url>
cd ride-demand-forecasting-ml-pipeline


2️⃣ Create a virtual environment

python -m venv venv
venv\Scripts\activate


3️⃣ Install dependencies

pip install -r requirements.txt


4️⃣ Generate dataset

python src/generate_data.py


5️⃣ Train the model
Run the notebook: notebooks/Model_Training.ipynb

6️⃣ Start the API

uvicorn src.api:app --reload

💬 Reflections

This project helped me understand the full lifecycle of an ML project — from designing a dataset to deploying an API.
It also gave me hands-on experience with FastAPI, feature engineering, and model evaluation — skills that are essential in real-world data science roles.

👨‍💻 Author

Harsh Thanki
Master of Computer Applications (MCA) — Alliance University
Minor in Data Science & AI/ML — IIT Mandi
📧 harsh.h.thanki@gmail.com