import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Price Predictor")

@st.cache_data
def get_data():
    df = pd.read_csv('Bengaluru_House_Data.csv')
    # Minimal cleaning for speed
    df = df.dropna()
    df['bhk'] = df['size'].apply(lambda x: int(x.split(' ')[0]))
    return df

st.title("🔍 House Price Predictor")

try:
    df = get_data()
    locations = sorted(df['location'].unique()[:50])
    
    loc = st.selectbox("Select Location", locations)
    sqft = st.number_input("Square Feet", value=1200)
    bhk = st.slider("BHK", 1, 5, 2)
    bath = st.slider("Bathrooms", 1, 5, 2)

    if st.button("Calculate Price"):
        # Quick model for this demo
        loc_df = df[df['location'] == loc]
        if len(loc_df) > 2:
            model = LinearRegression()
            model.fit(loc_df[['bath', 'bhk']], loc_df['price']) # Simplified
            pred = model.predict([[bath, bhk]])[0]
            st.success(f"Estimated Price: ₹{pred:.2f} Lakhs")
        else:
            st.warning("Not enough data for this location.")
except Exception as e:
    st.error("Please ensure the CSV file is in the main folder.")