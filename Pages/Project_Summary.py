import streamlit as st

st.set_page_config(page_title="Modal Media Intelligence Suite: Project Summary", layout="wide")
st.title("Modal Media Intelligence Suite: Project Summary")

st.markdown("""
## Domain: Entertainment and Media

## Project Overview
The music streaming industry faces a massive influx of daily content, making it increasingly difficult to predict which tracks will succeed commercially. The **Modal Media Intelligence Suite** is a predictive machine learning framework designed to forecast a song's commercial popularity and estimate its stream counts.

---

## The Problem & Evolution

Historically, identifying hits relies heavily on an artist's past reputation or marketing budget, creating a **Cold Start** problem for new artists.

### Initial Approach
The project initially set out to remove this bias by predicting success based entirely on high-dimensional audio features such as danceability, energy, acousticness, and tempo.

### Data-Driven Pivot
During Exploratory Data Analysis (EDA), the data revealed a critical shift in strategy. While inherent audio traits carry moderate importance, playlist presence and platform visibility (especially on Spotify and Apple) hold the highest predictive power for a song's success.

The project evolved to incorporate both:
- Pure audio features
- Platform-level metadata

---

## Technical Implementation

The system was built using Python, leveraging pandas and NumPy for data manipulation, and scikit-learn and XGBoost for machine learning.

### Data Processing
- Primary dataset collected using the Spotify API.
- Cleaned data and handled missing values.
- Scaled numerical features and resolved multicollinearity.

### Predictive Modeling
- Tested multiple supervised regression models:
	- Linear Regression
	- Random Forest Regressor
	- XGBoost Regressor
- Evaluated with and without cross-validation.

### Best Performance
A Random Forest model applied after log transformation delivered the strongest results.

---

## Future Scope
- Add an interactive chatbot-style assistant where users can ask questions about a song and receive model-driven answers.
- The chatbot can generate a popularity score estimate and explain which features most influenced that score.

This project demonstrates how combining machine learning with platform intelligence can support smarter, faster decision-making in modern media strategy.
""")
