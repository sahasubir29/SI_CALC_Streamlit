import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Simple Interest Calculator",
    page_icon="💰",
    layout="centered"
)

st.title("💰 Simple Interest Calculator")
st.write("Calculate Simple Interest and Maturity Amount")

# User Inputs
principal_amount = st.number_input(
    "Enter Principal Amount (₹)",
    min_value=0.0,
    value=10000.0,
    step=100.0
)

rate = st.number_input(
    "Enter Rate of Interest (%)",
    min_value=0.0,
    value=7.5,
    step=0.1
)

time_year = st.number_input(
    "Enter Time (Years)",
    min_value=0,
    value=1,
    step=1
)

time_month = st.number_input(
    "Enter Additional Months",
    min_value=0,
    max_value=11,
    value=0,
    step=1
)

# Calculate Button
if st.button("Calculate"):
    time = time_year + (time_month / 12)

    simple_interest = (principal_amount * rate * time) / 100
    maturity_amount = principal_amount + simple_interest

    st.success("Calculation Completed!")

    st.metric("Simple Interest", f"₹{simple_interest:,.2f}")
    st.metric("Maturity Amount", f"₹{maturity_amount:,.2f}")

    st.write("### Calculation Summary")
    st.write(f"**Principal Amount:** ₹{principal_amount:,.2f}")
    st.write(f"**Rate of Interest:** {rate}%")
    st.write(f"**Time:** {time_year} Year(s) {time_month} Month(s)")