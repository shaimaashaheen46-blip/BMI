import streamlit as st
st.set_page_config(page_title="BMI calculator" , page_icon=" ⚖️ ")
st.title("⚖️ Health BMI Calculator")
st.write("Enter ur details to calculate ur Body index (BMI),")
col1, col2 = st.columns(2)
with col1:
    weight = st.number_input("weight (kg):" , min_value = 1.0,value = 70.0)
with col2:
    height = st.number_input("Height (cm):", min_value = 50.0,value = 170.0) / 100
if st.button("Calculate BMI"):
    if height > 0:
        bmi = weight / (height ** 2)
        st.divider()
        st.subheader(f"Your BMI is: {bmi:.2f}")
        if bmi < 18.5:
            st.warning("category:Underweight")
        elif 18.5 <= bmi < 25:
            st.success("category:Normal weight(Healthy)✅")
        elif 25 <= bmi < 30:
            st.warning("category:Overweight")
        else:
            st.error("category:Obesity")
        st.info("Note: BMI is a general indicator and doesnt account for muscle")
    else:
        st.error("Height must be greater than 0")














