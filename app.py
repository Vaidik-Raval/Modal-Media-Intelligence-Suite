import streamlit as st

# Page config
st.set_page_config(
   page_title="Modal Media Intelligence Suite",
    layout="wide"
)

# Centered Title
st.markdown("<h1 style='text-align: center; color: #4A4A4A;'>Modal Media Intelligence Suite</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>A predictive ML framework for commercial music intelligence</p>", unsafe_allow_html=True)
st.write("")


# Author section
with st.container():
    st.markdown("### 👤 Author")
    st.markdown("""
   - **Name:** Vaidik Raval  
   - **Bio:** Software developer with a passion for AI/ML development and cloud technologies.  
   - **GitHub:** [Vaidik-Raval](https://github.com/Vaidik-Raval)  
   - **LinkedIn:** [vaidik-raval](https://www.linkedin.com/in/vaidik-raval/)  
   - **Project Goal:** Build practical, data-driven solutions for media intelligence and forecasting.
    """)

# Problem Statement
st.markdown("---")
st.markdown("### 🧩 The Problem Statement")
st.markdown("""
#### 1. Content Overload and the "Needle in a Haystack"
Music streaming platforms like Spotify and Apple Music host millions of tracks, but only a very small percentage of these become viral or achieve commercial popularity. The music streaming industry faces a massive influx of daily content, making it increasingly difficult to predict which tracks will succeed commercially.

#### 2. The Failure of Traditional Metrics
In today's fast-paced, trend-driven digital market, relying solely on an artist's past reputation or their marketing budget is no longer sufficient to guarantee or predict a hit. The industry needs objective, data-driven methods to understand what actually drives a song's popularity.

#### 3. Limitations of Existing Predictive Systems
Current systems on major streaming platforms primarily rely on historical metadata, user interaction logs, and collaborative filtering to predict a track's success. This creates critical flaws:

- **The Cold Start Problem:** Current models struggle to predict the success of newly released tracks by unknown artists because they require historical engagement data.
- **Bias Toward Established Artists:** Predictions are often skewed by artist reputation, marketing budget, and social media presence, overlooking the song's acoustic quality.
- **Over-reliance on External Factors:** Existing systems depend too much on non-musical data instead of isolating pure audio features like tempo, energy, and danceability.
""")

st.markdown("### Solution Approach")
st.markdown("""
To solve these challenges, the Modal Media Intelligence Suite combines both **audio intelligence** and **platform-level visibility signals** in one predictive framework.

The platform is designed to:
- Forecast stream performance for songs using objective input features.
- Reduce cold-start bias for new tracks by using content and metadata signals.
- Generate actionable insights for A&R and marketing teams.
- Support data-driven release planning, playlist strategy, and artist scouting.
""")

# Project Workflow
st.markdown("---")
st.markdown("### 🔍 Project Workflow")
st.markdown("""
We followed the complete data science lifecycle:

1. **Understanding the Dataset**  
   - Explored each feature, cleaned, and converted necessary columns.

2. **EDA (Exploratory Data Analysis)**  
   - Used graphs and charts to derive deep insights.
   - Tackled questions relevant to marketing and A&R teams.
   - Identified that platform visibility signals are stronger predictors than standalone audio traits.

3. **Model Building**  
   - Trained multiple regression models: `Linear Regression`, `Random Forest`, and `XGBoost`.
   - Compared performance using both raw and log-transformed data.

4. **Evaluation**  
   - Used metrics like MAE, MSE, R², and Cross-Validation scores.
   - Chose the best performing model for deployment.

5. **Deployment**  
   - Built this frontend using **Streamlit**.
   - Added prediction capability and summarized insights.
""")

# Final Message
st.markdown("---")
st.success("Use the sidebar to navigate through EDA insights, model training, forecasting, and the final project summary.")