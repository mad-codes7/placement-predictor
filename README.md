# Placement Predictor

This is a simple Machine Learning web app that predicts whether a student will get placed or not based on their **IQ** and **CGPA**.

I built this project to understand the complete ML workflow — from data preprocessing and model training to deployment using Streamlit.

🔗 **Live App:** [https://placement-predictor-mb.streamlit.app/](https://placement-predictor-mb.streamlit.app/)

---

## What this project does

* Takes **IQ** and **CGPA** as input
* Applies proper **data scaling** before prediction
* Predicts placement result:

  * ✅ Placement Ho Jaayega
  * ❌ Placement Nahi Ho Paayega
* Shows result instantly on the web interface

---

## Tech Stack Used

* Python
* NumPy
* scikit-learn
* Streamlit
* Pickle

---

## Machine Learning Details

* Algorithm used: **Logistic Regression**
* Preprocessing: **StandardScaler**
* Target variable: Placement (0 = Not Placed, 1 = Placed)
* Model trained and tested on student data

---

## Project Structure

```
├── app.py              # Streamlit app
├── model.pkl           # Trained model + scaler
├── requirements.txt    # Required libraries
└── README.md
```

---

## How to run this project locally

1. Clone the repository

```bash
git clone https://github.com/your-username/placement-predictor.git
cd placement-predictor
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the Streamlit app

```bash
streamlit run app.py
```

---

## Deployment

This project is deployed using **Streamlit Community Cloud**.
The app is publicly accessible and can be shared easily.

---

## What I learned from this project

* End-to-end ML pipeline (data → model → deployment)
* Importance of feature scaling during deployment
* How to use pickle correctly for saving models
* Building and deploying real ML apps using Streamlit

---

## Future Improvements

* Show prediction probability
* Improve UI design
* Add more input features
* Upload CSV for bulk prediction

---

## Author

**Madhur Biradar**

---

> This project helped me gain confidence in deploying Machine Learning models into real-world applications.
