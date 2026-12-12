import streamlit as st
st.title("Product Form")

st.sidebar.header("Enter Product Details")
product_name = st.sidebar.text_input("Product Name")
category = st.sidebar.selectbox(
    "category",["Electronics","Cloths","Books","Sports"]
)
price = st.sidebar.number_input("Price",min_value=0.0,step=1.0)
add_clicked = st.sidebar.button("Add Product", type="primary")

if add_clicked:
    if product_name.strip():
        st.success("Product added!")

        with st.container(border=True):
            st.subheader("Product Details")
            st.write(f"Product Name:{product_name}")
            st.write(f"category:{category}")
            st.write(f"Price:{price}")
    else:
        st.sidebar.Warning("Enter Product name before added.")