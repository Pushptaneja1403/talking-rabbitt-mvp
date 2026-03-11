import streamlit as st
import pandas as pd

st.title("Talking Rabbitt – Conversational Analytics")

uploaded_file = st.file_uploader("Upload Sales CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df)

    question = st.text_input("Ask a question about your data")

    if question:
        if "highest revenue" in question.lower():
            result = df.groupby("Region")["Revenue"].sum()
            region = result.idxmax()
            st.write(f"Region with highest revenue: {region}")
            st.bar_chart(result)

        elif "total revenue" in question.lower():
            total = df["Revenue"].sum()
            st.write(f"Total revenue is {total}")

        elif "revenue trend" in question.lower():
            st.line_chart(df["Revenue"])