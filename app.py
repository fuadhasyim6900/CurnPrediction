from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

import theme as ui

BASE = Path(__file__).parent / "model"
CODE_URL = "https://github.com/fuadhasyim6900/CurnPrediction"

ui.setup("Customer Churn Prediction", "📉")


@st.cache_resource(show_spinner="Loading model...")
def load_artifacts():
    names = ["svm_churn_model", "scaler", "feature_columns"]
    return [joblib.load(BASE / f"{name}.pkl") for name in names]


model, scaler, feature_columns = load_artifacts()

ui.hero(
    "Customer Churn Prediction",
    "Describe a subscriber to see whether the model expects them to stay or cancel.",
    [("64,374", "customers in the dataset"), ("0.96", "recall for churners on test data"), ("SVM", "RBF kernel classifier")],
)

left, right = st.columns([1.75, 1], gap="medium")

with left:
    with ui.card("customer"):
        ui.section("Customer and plan")
        a, b = st.columns(2, gap="medium")
        gender = a.radio("Gender", ["Female", "Male"], horizontal=True)
        age = b.slider("Age", 18, 65, 42)
        plan = a.selectbox("Subscription", ["Basic", "Standard", "Premium"])
        contract = b.selectbox("Contract", ["Monthly", "Quarterly", "Annual"])
        tenure = a.slider("Months subscribed", 1, 60, 33)
        spend = b.number_input("Total spend ($)", 100, 1_000, 534, step=50)

    with ui.card("behaviour"):
        ui.section("Recent behavior")
        a, b = st.columns(2, gap="medium")
        usage = a.slider("Usage frequency", 1, 30, 15)
        calls = b.slider("Support calls", 0, 10, 4)
        delay = a.slider("Payment delay (days)", 0, 30, 12)
        last = b.slider("Days since last interaction", 1, 30, 15)
        ui.note("Every slider covers the range found in the training data.")

customer = {
    "age": age, "gender": int(gender == "Male"), "tenure": tenure, "usage_frequency": usage,
    "support_calls": calls, "payment_delay": delay, "total_spend": spend, "last_interaction": last,
    f"subscription_type_{plan}": 1, f"contract_length_{contract}": 1,
}

with right, ui.card("result"):
    ui.section("Result")
    if st.button("Check churn risk", type="primary", use_container_width=True):
        row = pd.DataFrame([customer]).reindex(columns=feature_columns, fill_value=0)
        scaled = pd.DataFrame(scaler.transform(row), columns=feature_columns)
        if not hasattr(model, "feature_names_in_"):
            scaled = scaled.to_numpy()
        st.session_state.result = (
            customer, int(model.predict(scaled)[0]), float(model.predict_proba(scaled)[0, 1]),
        )

    saved = st.session_state.get("result")
    if saved and saved[0] == customer:
        _, label, risk = saved
        if label != int(risk >= 0.5):
            kind, title, text = "mid", "Too close to call", "This customer sits right on the model's decision line."
            steps = ["Review this customer manually", "Watch payment delays and support calls"]
        elif label == 1:
            kind, title, text = "no", "Likely to cancel", "The model expects this customer to churn."
            steps = ["Offer a retention incentive", "Follow up on recent support calls", "Review the plan and its price"]
        else:
            kind, title, text = "ok", "Likely to stay", "The model expects this customer to remain."
            steps = ["Keep the current service level", "Consider offering a longer contract"]
        ui.result(kind, title, text)
        ui.score("Churn probability", risk, kind)
        ui.actions(steps)
    elif saved:
        ui.idle("Profile changed", "Select Check churn risk again to update the result.")
    else:
        ui.idle("No result yet", "Complete the profile, then select Check churn risk.")
    ui.note("Portfolio demo. Not a real customer assessment.")

ui.footer(CODE_URL)
