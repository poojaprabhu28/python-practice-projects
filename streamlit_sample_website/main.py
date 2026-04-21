import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Simple Data Dashboard")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

# Anytime the user interacts with the page
# and makes a state change like uplaoding a file
# the entire python code is re-run/re-executed

if uploaded_file is not None:
    #st.write("File uploaded...")

    # read the file in pandas dataframe and write the pandas dataframe
    df = pd.read_csv(uploaded_file)

    st.subheader("Data Preview")
    st.write(df.head())     # gets first 5 rows

    st.subheader("Data Summary")
    st.write(df.describe())     # displays data summary like avg, max etc.

    st.subheader("Filter Data")
    columns = df.columns.tolist()  # gives columns in python list
    selected_column = st.selectbox("Select column to filter by", columns)  # gives a dropdown list widget
    unique_values = df[selected_column].unique()
    selected_value = st.selectbox("Select Value", unique_values)

    # goes into dataframe and grabs all the rows where the 
    # dataframe at the selected column is equal to the selected value
    filtered_df = df[df[selected_column] == selected_value]
    st.write(filtered_df)

    # plot it
    st.subheader("Plot Data")
    x_column = st.selectbox("Select X Axis coulmn", columns)
    y_column = st.selectbox("Select Y Axis column", columns)

    # display a button whic generates a line chart
    if st.button("Generate Plot"):
        #st.line_chart(filtered_df.set_index(x_column)[y_column])
        st.line_chart(filtered_df.set_index(x_column)[y_column])    # author's code
        #st.line_chart(filtered_df, x=x_column, y=y_column)

else:
    st.write("Waiting on file upload...")

