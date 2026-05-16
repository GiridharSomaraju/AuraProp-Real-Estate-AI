import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Market Analysis")

st.title("📊 Bangalore Market Analysis")

@st.cache_data
def get_data():
    return pd.read_csv('Bengaluru_House_Data.csv').dropna()

df = get_data()

st.subheader("BHK Distribution")
fig = px.pie(df, names='size', title="Property Types in Bangalore")
st.plotly_chart(fig)

st.subheader("Price vs Area Type")
fig2 = px.box(df, x='area_type', y='price', title="Price Distribution by Area Type")
st.plotly_chart(fig2)