import streamlit as st
import numpy as np
import pandas as pd
import joblib

# ── Page Config ──
st.set_page_config(page_title="🏠 House Price Predictor", layout="centered")
st.title("🏠 House Price Predictor")
st.markdown("Enter the house details below to get an estimated sale price.")

# ── Load Model ──
@st.cache_resource
def load_model():
    xgb_simple  = joblib.load('xgb_simple.pkl')
    top_features = joblib.load('top_features.pkl')
    return xgb_simple, top_features

try:
    xgb_simple, top_features = load_model()
except Exception as e:
    st.error(f"❌ Model files not found!\n\n`{e}`")
    st.stop()

# ── User Inputs ──
st.subheader("🏡 Enter House Details")

col1, col2 = st.columns(2)

with col1:
    OverallQual  = st.slider("Overall Quality (1-10)", 1, 10, 5)
    OverallCond  = st.slider("Overall Condition (1-10)", 1, 10, 5)
    GrLivArea    = st.number_input("Above Ground Living Area (sq ft)", 500, 6000, 1500)
    TotalBsmtSF  = st.number_input("Total Basement Area (sq ft)", 0, 3000, 800)
    FirstFlrSF   = st.number_input("1st Floor Area (sq ft)", 300, 4000, 1000)
    SecondFlrSF  = st.number_input("2nd Floor Area (sq ft)", 0, 2000, 0)
    LotArea      = st.number_input("Lot Area (sq ft)", 1000, 100000, 8000)
    GarageArea   = st.number_input("Garage Area (sq ft)", 0, 1500, 400)
    GarageCars   = st.selectbox("Garage Size (cars)", [0, 1, 2, 3, 4])
    LotFrontage  = st.number_input("Lot Frontage (linear ft)", 0, 300, 65)
    MasVnrArea   = st.number_input("Masonry Veneer Area (sq ft)", 0, 1500, 0)

with col2:
    FullBath     = st.selectbox("Full Bathrooms", [0, 1, 2, 3, 4])
    HalfBath     = st.selectbox("Half Bathrooms", [0, 1, 2])
    BsmtFullBath = st.selectbox("Basement Full Bathrooms", [0, 1, 2])
    BsmtHalfBath = st.selectbox("Basement Half Bathrooms", [0, 1])
    TotRmsAbvGrd = st.slider("Total Rooms Above Grade", 2, 14, 6)
    Fireplaces   = st.selectbox("Fireplaces", [0, 1, 2, 3])
    YearBuilt    = st.number_input("Year Built", 1870, 2025, 2000)
    YearRemodAdd = st.number_input("Year Remodeled", 1950, 2025, 2005)
    YrSold       = st.selectbox("Year Sold", [2006, 2007, 2008, 2009, 2010])

# ── Predict ──
if st.button("🔮 Predict Price", use_container_width=True):

    TotalSF   = TotalBsmtSF + FirstFlrSF + SecondFlrSF
    TotalBath = FullBath + 0.5*HalfBath + BsmtFullBath + 0.5*BsmtHalfBath
    Age       = YrSold - YearBuilt

    input_data = {
        'OverallQual':  OverallQual,
        'GrLivArea':    GrLivArea,
        'TotalBsmtSF':  TotalBsmtSF,
        '1stFlrSF':     FirstFlrSF,
        '2ndFlrSF':     SecondFlrSF,
        'GarageArea':   GarageArea,
        'GarageCars':   GarageCars,
        'YearBuilt':    YearBuilt,
        'YearRemodAdd': YearRemodAdd,
        'FullBath':     FullBath,
        'TotRmsAbvGrd': TotRmsAbvGrd,
        'Fireplaces':   Fireplaces,
        'OverallCond':  OverallCond,
        'LotArea':      LotArea,
        'YrSold':       YrSold,
        'LotFrontage':  LotFrontage,
        'MasVnrArea':   MasVnrArea,
        'TotalSF':      TotalSF,
        'TotalBath':    TotalBath,
        'Age':          Age,
    }

    input_df   = pd.DataFrame([input_data])[top_features]
    pred_log   = xgb_simple.predict(input_df)[0]
    pred_price = np.expm1(pred_log)

    st.success(f"### 💰 Estimated Sale Price: **${pred_price:,.0f}**")

    with st.expander("📊 See input summary"):
        st.write(f"Total Square Footage : **{TotalSF:,} sq ft**")
        st.write(f"Total Bathrooms      : **{TotalBath}**")
        st.write(f"House Age at Sale    : **{Age} years**")