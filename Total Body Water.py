#Build an app for Total Body Water in Women & Men (Watson formula)

#https://www.msdmanuals.com/professional/pages-with-widgets/clinical-calculators
"""Take arguments for
    gender
    age
    height
    weight
to determine total body water using two formaulas for men and women
"""
import streamlit as st

#calculate total body water (tbw)
def calculate_tbw (height, weight, age, gender):
    #alternative forumlas depending on gender
    tbw_female = (0.1069 * height)+(0.2466 * weight)-2.097
    tbw_male =  2.447 - (0.09156 * age) + (0.1074 * height) + (0.3362 * weight)
    
    if gender == "Female":
        tbw = tbw_female
    elif gender == "Male":
        tbw = tbw_male
    else:
        raise ValueError(
            "Invalid gender. Please specify 'Male' for male or 'Female' for female."
        )
    
    return int(tbw)

#build web app in streamlit with arguments need for the formula from above
def main():
    
    st.title("Total Body Water Calculator")

    gender = st.selectbox ("Gender", ["", "Male", "Female"])
    age = st.number_input ("Age", step = 1)
    height = st.number_input ("Height", step = 1)
    weight = st.number_input ("Weight", step = 1)
    try:
            tbw = calculate_tbw(age, gender, weight, height)
    except Exception as e:
        st.write(f"Awaiting appropriate inputs")
    else:
        st.write(f"Total Body Water: { tbw }")
        

if__name__== "__main__":
    main()