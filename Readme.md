# Modal Media Intelligence Suite

Domain: Entertainment and Media

The Modal Media Intelligence Suite is an end-to-end machine learning project that predicts a song's expected stream performance and commercial popularity using audio features and platform-level metadata.

## Project Overview
Music streaming platforms receive massive daily content uploads, making it difficult to identify which tracks will break out commercially. This project was built to provide a practical, data-driven framework for forecasting song success.

## The Problem Statement

### 1. Content Overload and the "Needle in a Haystack"
Platforms like Spotify and Apple Music host millions of songs, but only a small fraction go viral. The scale of content makes manual hit discovery unreliable and slow.

### 2. The Failure of Traditional Metrics
In a trend-driven market, relying only on artist reputation or marketing budget is no longer enough to predict success. Teams need objective signals tied to measurable features.

### 3. Limitations of Existing Predictive Systems
Many current systems depend heavily on historical behavior logs and collaborative filtering, which introduces major issues:
- Cold Start Problem for new artists and tracks with little engagement history.
- Bias toward established artists with stronger reach and budget.
- Over-reliance on external popularity effects rather than core audio characteristics.

## Data-Driven Evolution
The initial direction focused on pure audio features such as danceability, energy, acousticness, and tempo. During EDA, results showed that platform visibility variables (playlist and chart presence) often carry the strongest predictive signal. The final framework combines:
- Audio traits
- Platform visibility metadata

## Technical Implementation
- Language: Python
- Core libraries: pandas, NumPy, scikit-learn, XGBoost, joblib, Streamlit
- Dataset source: Spotify API-based dataset
- Data processing: cleaning, missing-value handling, scaling, multicollinearity checks
- Models evaluated: Linear Regression, Random Forest Regressor, XGBoost Regressor
- Validation style: train-test evaluation and cross-validation

## Current Workspace Structure

```bash
.
├── app.py
├── Readme.md
├── requirements.txt
├── images/
├── model/
├── notebook/
│   └── Vaidik_Raval_ML_Train.ipynb
├── Pages/
│   ├── EDA_Insights.py
│   ├── Model Training Information.py
│   ├── Prediction Tool.py
│   └── Project_Summary.py
└── song-popularity-app/
    ├── app.py
    ├── README.md
    ├── requirements.txt
    └── utils.py
```

## Streamlit Application Modules
- Home page with project context and problem framing
- EDA insights with visual interpretation for stakeholders
- Model training information with metric summaries
- Forecast page for user-driven stream prediction
- Project summary page for business and technical wrap-up

## Business Value
- Supports A&R teams in identifying high-potential tracks earlier
- Helps marketing teams prioritize playlist and platform strategy
- Improves release planning with data-backed forecasting signals

## Future Scope
- Add an interactive chatbot assistant where users ask questions and receive model-driven answers.
- Generate a popularity score-style forecast with explanations of key feature influence.
- Expand with additional sources such as short-video trend signals and social velocity metrics.

## Author
- Name: Vaidik Raval
- Bio: Software developer with a passion for AI/ML development and cloud technologies.
- GitHub: https://github.com/Vaidik-Raval
- LinkedIn: https://www.linkedin.com/in/vaidik-raval/

## Getting Started

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the Streamlit app:

```bash
streamlit run app.py
```



