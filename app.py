import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Disaster Intelligence",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================
# CUSTOM CSS
# =====================================

st.markdown("""
<style>

.stApp {
    background: #0b1220;
    color: #f1f5f9;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

.hero {
    background: linear-gradient(120deg, #142b4a, #173d68);
    padding: 35px;
    border-radius: 18px;
    border: 1px solid #284d75;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
}

.hero p {
    color: #cbd5e1;
    font-size: 16px;
}

.section {
    color: #60a5fa;
    font-size: 23px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

div[data-testid="stForm"] {
    background: #111e31;
    padding: 25px;
    border: 1px solid #263c58;
    border-radius: 16px;
}

div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #2563eb, #0ea5e9);
    color: white;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-weight: 700;
    width: 100%;
}

.result-card {
    background: #132b42;
    border: 1px solid #2563eb;
    padding: 30px;
    border-radius: 16px;
    text-align: center;
    margin-top: 20px;
}

.result-card h2 {
    color: #60a5fa;
}

.result-card h1 {
    color: white;
    font-size: 35px;
}

.metric-card {
    background: #14243a;
    border: 1px solid #263c58;
    border-radius: 14px;
    padding: 20px;
    text-align: center;
}

footer {
    visibility: hidden;
}
div[data-testid="stWidgetLabel"] label {
    color: #FFFFFF;
    font-size: 16px;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# LOAD TRAINED MODEL
# =====================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "disaster_severity_model.pkl"


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    model = load_model()

except Exception as e:
    st.error(f"Model loading error: {e}")
    st.stop()


# =====================================
# HEADER
# =====================================

st.markdown("""
<div class="hero">

<h1>🌍 Disaster Intelligence</h1>

<p>Disaster Event Severity Prediction Platform</p>

<p>
Machine Learning Powered Disaster Classification
and Severity Analytics
</p>

</div>
""", unsafe_allow_html=True)


# =====================================
# INTRODUCTION
# =====================================

st.markdown("""
### Welcome to Disaster Intelligence

Enter disaster event information to predict
whether the event is classified as a Major
or Non-Major Disaster.
""")


# =====================================
# INPUT FORM
# =====================================

with st.form("disaster_form"):

    # DISASTER INFORMATION

    st.markdown(
        '<div class="section">🌪️ Disaster Information</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        disaster_type = st.selectbox(
            "Disaster Type",
            ["Flood", "Earthquake", "Cyclone",
             "Wildfire", "Landslide"]
        )

    with col2:

        location = st.text_input(
            "Location",
            placeholder="Enter disaster location"
        )

    # LOCATION INFORMATION

    st.markdown(
        '<div class="section">📍 Geographic Information</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        latitude = st.number_input(
            "Latitude",
            min_value=-90.0,
            max_value=90.0,
            value=17.385
        )

    with col2:

        longitude = st.number_input(
            "Longitude",
            min_value=-180.0,
            max_value=180.0,
            value=78.4867
        )

    # IMPACT INFORMATION

    st.markdown(
        '<div class="section">📊 Disaster Impact Information</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        affected_population = st.number_input(
            "Affected Population",
            min_value=0,
            value=1000
        )

        estimated_economic_loss_usd = st.number_input(
            "Estimated Economic Loss (USD)",
            min_value=0.0,
            value=100000.0
        )

    with col2:

        infrastructure_damage_index = st.number_input(
            "Infrastructure Damage Index",
            min_value=0.0,
            max_value=1.0,
            value=0.5
        )

        response_time_hours = st.number_input(
            "Response Time (Hours)",
            min_value=0.0,
            value=5.0
        )

    # RESPONSE INFORMATION

    st.markdown(
        '<div class="section">🚑 Emergency Response Information</div>',
        unsafe_allow_html=True
    )

    aid_provided = st.selectbox(
        "Aid Provided",
        ["Yes", "No"]
    )

    # DATE INFORMATION

    st.markdown(
        '<div class="section">📅 Disaster Date Information</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        year = st.number_input(
            "Year",
            min_value=2000,
            max_value=2100,
            value=2026
        )

    with col2:

        month = st.number_input(
            "Month",
            min_value=1,
            max_value=12,
            value=1
        )

    with col3:

        day = st.number_input(
            "Day",
            min_value=1,
            max_value=31,
            value=1
        )

    st.markdown("<br>", unsafe_allow_html=True)

    submitted = st.form_submit_button(
        "🌍 PREDICT DISASTER SEVERITY"
    )


# =====================================
# PREDICTION
# =====================================

if submitted:

    input_data = pd.DataFrame([{

        "disaster_type": disaster_type,
        "location": location,
        "latitude": latitude,
        "longitude": longitude,
        "affected_population": affected_population,
        "estimated_economic_loss_usd": estimated_economic_loss_usd,
        "response_time_hours": response_time_hours,
        "aid_provided": aid_provided,
        "infrastructure_damage_index": infrastructure_damage_index,
        "year": year,
        "month": month,
        "day": day

    }])

    try:

        prediction = model.predict(input_data)[0]

        probabilities = model.predict_proba(input_data)[0]

        classes = list(model.classes_)

        predicted_probability = probabilities[
            classes.index(prediction)
        ] * 100

        st.markdown("---")

        st.markdown(
            '<div class="section">📊 Prediction Results</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:

            if prediction == 1:

                st.error("⚠️ Major Disaster")

                result_text = "MAJOR DISASTER"

            else:

                st.success("✅ Non-Major Disaster")

                result_text = "NON-MAJOR DISASTER"

            st.markdown(
                f"""
                <div class="result-card">
                    <h2>Predicted Disaster Category</h2>
                    <h1>{result_text}</h1>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:

            st.markdown(
                f"""
                <div class="metric-card">
                    <h3>Prediction Confidence</h3>
                    <h1>{predicted_probability:.2f}%</h1>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.progress(
                float(predicted_probability / 100)
            )

            st.caption(
                "Model probability assigned to the predicted class."
            )

        with st.expander("View Disaster Input Summary"):

            st.dataframe(
                input_data,
                use_container_width=True
            )

    except Exception as e:

        st.error(f"Prediction error: {e}")


# =====================================
# FOOTER
# =====================================

st.markdown("---")

st.markdown("""
<center>

**DISASTER INTELLIGENCE**

Machine Learning | Disaster Analytics | Streamlit

Developed as an End-to-End Machine Learning Project

</center>
""", unsafe_allow_html=True)