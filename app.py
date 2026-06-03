import streamlit as st

from src.data_loader import load_data
from src.preprocess import preprocess_data
from src.train_model import train_model
from src.evaluate import evaluate_model
from src.visualization import plot_orders

st.title("Number of Orders Prediction System")

df = load_data()

df = preprocess_data(df)

st.subheader("Dataset Preview")

st.dataframe(df.head())

# Train model
model = train_model(df)

X = df[[

    'order_dow',
    'order_hour_of_day',
    'days_since_prior_order'

]]

y = df['order_number']

rmse, r2 = evaluate_model(
    model,
    X,
    y
)

st.subheader("Model Performance")

st.write("RMSE:", rmse)

st.write("R2 Score:", r2)

# Graph
fig = plot_orders(df)

st.pyplot(fig)

st.subheader("Predict Orders")

dow = st.number_input(
    "Day of Week (0-6)"
)

hour = st.number_input(
    "Hour of Day (0-23)"
)

days = st.number_input(
    "Days Since Last Order"
)

if st.button("Predict"):

    prediction = model.predict([[

        dow,
        hour,
        days

    ]])

    st.success(

        f"Predicted Order Number: {int(prediction[0])}"

    )
