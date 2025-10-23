import streamlit as st
import yfinance as yf

st.title('Stock Analyzer App')

col1,col2,col3=st.columns(3)

with col1:  
    ticker_symbol=st.text_input('Enter the ticker symbol:','MSFT')
with col2:
    start_date=st.date_input('Please enter start date','2025-01-01')
with col3:
    end_date=st.date_input('Please enter end date','2025-09-30')

ticker=yf.Ticker(ticker_symbol)

ticker_df=ticker.history(interval='1d',start=start_date,end=end_date)

st.dataframe(ticker_df.head())

st.subheader('Price Closing')
st.line_chart(ticker_df,y='Close')

st.subheader('Volume Movement')
st.line_chart(ticker_df,y='Volume')