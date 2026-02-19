import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title='Finance Dashboard', layout='wide')

st.title('💰 Personal Finance Dashboard - Expense Analysis')

upload = st.sidebar.file_uploader('Upload Expense CSV', type='csv')

if upload:
    df = pd.read_csv(upload)

    # Convert Date column to datetime safely
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    st.subheader('📊 Data Preview')
    st.dataframe(df)

    st.subheader('📈 Monthly Expense Trend')
    fig = px.line(df, x='Date', y='Amount')
    st.plotly_chart(fig, use_container_width=True)

    st.subheader('🧾 Category-wise Spend')
    fig2 = px.pie(df, values='Amount', names='Category')
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader('📌 Summary')
    st.metric("Total Spend", f"₹ {df['Amount'].sum():,.2f}")

else:
    st.info('Upload CSV to view dashboard')
