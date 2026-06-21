import streamlit as st
from streamlit_extras.let_it_rain import rain
from streamlit_lottie import st_lottie


st.title("This is my blogpost 🥳")

st.header("Introduction")
st.subheader("this is subheader!")

st.markdown(""" 
  My name is Jane. I am a student. I am Grade XX. I live in cityname, Canada. My hobbies.....
            
  100 words about yourself ..
            
  I have a cat named Rose.....          

""")

# button is click
if st.button("send ballons"):
   st.balloons()

if st.button('snowflake'):
   st.snow()

if st.button('click me'):
   rain(
      emoji='🍿',
      font_size=100,
      falling_speed=5,
      animation_length=1

   )

