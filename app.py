import streamlit as st 

st.title("Programing  language...")
st.subheader("there will be some options of languages please select any one that you want to learn.")
st.write("please select any one from below: ")
st.text("please select any one from below: ")

lan = st.selectbox("language you wanna learn: ", ["options","python","java","c","c++"])

# st.write(f"your choice {lan} is amazing")

st.success(f"your choice {lan} is amazing")



#-------------------------------------------------------------------------------------------------------
#2nd chap

# from datetime import date
# st.title("AGE CALCULATOR")
# dob = st.date_input("please enter your date of birth")
# st.write(f"your dob is {dob}")

# date1 = date(2025,11,10)
# age = (date1 - dob) 
# st.write(f"your age is : {age}")
#--------------------------------------------------------------------------------------------------------

#3rd chap 

