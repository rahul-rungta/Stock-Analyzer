import streamlit as st
import pandas as pd
import sklearn 
import pickle

cars24=pd.read_csv('cars24-car-price.csv')

st.title('Car Resale Price Prediction')
st.dataframe(cars24.head())

st.subheader('Please input variables:')

with open('car_pred_model','rb') as f:
    model=pickle.load(f)

col1,col2=st.columns(2)

fuel_type=col1.selectbox('Please enter the fuel type',['Diesel','Petrol','CNG','LPG','Electric'])
seller_type=col1.selectbox('Please select Seller',['Individual','Trustmark Dealer','Dealer'])
engine=col1.slider('Set the engine power',500,5000,step=100)
trns_type=col2.selectbox('Select transmission type',['Automatic','Manual'])
seats=col2.selectbox('Number of Seats',[4,5,7,9,11])

encode_dict={
    "fuel_type":{'Diesel':1,'Petrol':2,'CNG':3,'LPG':4,'Electric':5},
    "seller_type":{'Individual':1, 'Dealer':2,'Trustmark Dealer':3},
    "trns_type":{'Automatic':1,'Manual':2}
}


if st.button('Get Price'):
    encoded_fuel_type=encode_dict['fuel_type'][fuel_type]
    encoded_seller=encode_dict['seller_type'][seller_type]
    encoded_trns_type=encode_dict['trns_type'][trns_type]
    input_car=[2012.0,encoded_seller,120000,encoded_fuel_type,encoded_trns_type,19.7,engine,46.3,seats ]
    price=model.predict([input_car])[0]
    st.header(round(price,2))
 