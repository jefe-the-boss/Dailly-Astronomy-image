import streamlit as st
import functions

title, explanation = functions.sync_data()
image = 'image_today.jpg'

st.title(title)
st.image(image)
st.write(explanation)
