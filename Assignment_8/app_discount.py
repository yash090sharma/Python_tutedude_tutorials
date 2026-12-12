import streamlit as st
st.title("Discount App")

text_product_price = st.text_input("Enter Price:")
text_discount_percentage = st.slider(label='Discount %',min_value=0,max_value=50)
if st.button(label='Click'):
    try:
        price = float(text_product_price)
        discount = float(text_discount_percentage)
        if price>0:
            final_price = price*(1-(discount*0.01))
            st.success(final_price)
            comparison_data = { "Orginal Price": price,
                               "Discounted Price": final_price
                               }
            st.table(comparison_data)
        else:
            st.error("Price cannot be negative.")

        

    except ValueError:
        st.error("Enter a valid value.")

    


    

