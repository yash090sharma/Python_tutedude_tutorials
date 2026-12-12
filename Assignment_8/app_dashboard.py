import streamlit as st
st.title("Simple Sales Dashboard")
st.header("Welcome to the Sales Dashboard!")
month = st.selectbox(label='Months',options=["January","February","March","April"],index=None)

sales = {"January":1200,
         "February":1500,
         "March":900,
         "April":2000
         }

click = st.button("Show",type='primary')
if click:
    st.metric(label='sales',value=sales[month])

    st.bar_chart(list(sales.values()))