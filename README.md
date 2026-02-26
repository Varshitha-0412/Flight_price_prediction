# ✈️ Flight Price Prediction App

## 📌 Overview
This project predicts flight ticket prices based on multiple features such as airline, source, destination, stops, departure/arrival times, duration, and route information.  
It includes:
- Data preprocessing and feature engineering
- Model training and evaluation
- Saving the best model/pipeline
- Deployment using **Streamlit** for interactive predictions

---

## 🛠️ Tech Stack
- **Python 3.13**
- **Pandas / NumPy** for data manipulation
- **Matplotlib / Seaborn** for visualization
- **Scikit-learn** for ML models and pipelines
- **Joblib** for saving models
- **Streamlit** for deployment

---

## 📂 Project Structure
├── Data_Train.xls  
 # Training dataset
├── training_script.py  
 # Data preprocessing + model training
 ├── best_model.pkl          # Saved ML pipeline/model 
 ├── streamlit_app.py        # Streamlit app for predictions
 ├── requirements.txt        # Dependencies
 └── README.md               # Documentation

---

## ⚙️ Steps

### 1. Data Preprocessing
- Converted `Date_of_Journey` into `Day` and `Month`
- Extracted hours/minutes from `Dep_Time` and `Arrival_Time`
- Cleaned `Duration` into `Duration_Hours` and `Duration_Minutes`
- Converted `Total_Stops` into numeric values
- Split `Route` into `Route_1` … `Route_5`
- Label encoded categorical features (`Airline`, `Destination`, etc.)

### 2. Model Training
- Trained multiple models:
  - Linear Regression
  - SVM
  - Random Forest
  - KNN
  - Decision Tree
- Compared performance using **MAE, MSE, R²**
- Selected the best model (Random Forest performed best)

### 3. Saving Model
- Used `joblib.dump()` to save the trained model or pipeline:
```python
joblib.dump(best_model, "best_model.pkl")
4. Streamlit Deployment
- Built a UI with input widgets:
- Dropdowns for categorical features (Airline, Source, Destination, Route, Additional_Info)
- Number inputs for numeric features (Stops, Day, Month, Hours, Minutes)
- Constructed input_data as a DataFrame
- Loaded the saved pipeline/model and predicted price:
pipeline = joblib.load("best_model.pkl")
prediction = pipeline.predict(input_data)[0]
▶️ Running the App
- Install dependencies:
pip install -r requirements.txt
- Run Streamlit:
streamlit run streamlit_app.py
- Open the app in your browser at:
http://localhost:8501
🚀 Future Improvements
- Retrain without Route_1 … Route_5 for simpler user input
- Add better feature engineering (seasonality, holidays, demand trends)
- Deploy on cloud (Heroku, Streamlit Cloud, or Azure)

👨‍💻 Author
Developed by me
B.Tech in Computer Science (AI & ML), specializing in ML workflows and Streamlit deployment.

