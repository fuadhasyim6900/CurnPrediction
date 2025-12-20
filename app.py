import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler
from sklearn.svm import SVC

# ======================
# PAGE CONFIG
# ======================
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📉",
    layout="wide"
)

# ======================
# HEADER
# ======================
st.markdown(
    """
    <h1 style="text-align:center;">📉 Customer Churn Prediction</h1>
    <p style="text-align:center; color:gray;">
    Predict whether a customer will churn using Machine Learning (SVM)
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# ======================
# LOAD DATA
# ======================
@st.cache_data
def load_data():
    df = pd.read_csv("customer_churn_dataset-testing-master.csv")
    df.columns = df.columns.str.replace(" ", "_").str.lower()
    return df

df = load_data()

# ======================
# PREPROCESSING
# ======================
le = LabelEncoder()
df["gender"] = le.fit_transform(df["gender"])

cat_cols = ["subscription_type", "contract_length"]
ohe = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
encoded = ohe.fit_transform(df[cat_cols])

encoded_df = pd.DataFrame(
    encoded,
    columns=ohe.get_feature_names_out(cat_cols)
)

df = pd.concat([df.drop(columns=cat_cols), encoded_df], axis=1)

X = df.drop(columns=["churn", "customerid"])
y = df["churn"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ======================
# TRAIN MODEL
# ======================
@st.cache_resource
def train_model():
    model = SVC(
        kernel="rbf",
        class_weight="balanced",
        probability=True,
        random_state=42
    )
    model.fit(X_scaled, y)
    return model

model = train_model()

# ======================
# SIDEBAR INPUT
# ======================
st.sidebar.header("🧾 Customer Profile")

age = st.sidebar.slider("Age", 18, 100, 30)
tenure = st.sidebar.slider("Tenure (months)", 0, 120, 12)
usage_frequency = st.sidebar.slider("Usage Frequency", 0, 100, 10)
support_calls = st.sidebar.slider("Support Calls", 0, 50, 1)
payment_delay = st.sidebar.slider("Payment Delay (days)", 0, 60, 0)
total_spend = st.sidebar.number_input("Total Spend ($)", 0.0, 100000.0, 1000.0, step=100.0)
last_interaction = st.sidebar.slider("Last Interaction (days)", 0, 365, 30)

gender = st.sidebar.selectbox("Gender", ["Female", "Male"])
subscription = st.sidebar.selectbox("Subscription Type", ohe.categories_[0])
contract = st.sidebar.selectbox("Contract Length", ohe.categories_[1])

# ======================
# INPUT DATA
# ======================
input_data = {
    "age": age,
    "tenure": tenure,
    "usage_frequency": usage_frequency,
    "support_calls": support_calls,
    "payment_delay": payment_delay,
    "total_spend": total_spend,
    "last_interaction": last_interaction,
    "gender": 1 if gender == "Male" else 0
}

# One-hot default = 0
for col in encoded_df.columns:
    input_data[col] = 0

input_data[f"subscription_type_{subscription}"] = 1
input_data[f"contract_length_{contract}"] = 1

input_df = pd.DataFrame([input_data])
input_df = input_df.reindex(columns=X.columns, fill_value=0)
input_scaled = scaler.transform(input_df)

# ======================
# PREDICTION
# ======================
st.divider()

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("🔮 Prediction Result")

    if st.button("🚀 Predict Churn"):
        pred = model.predict(input_scaled)[0]
        prob = model.predict_proba(input_scaled)[0][1]

        confidence = max(prob, 1 - prob)

        if pred == 1:
            st.error("⚠️ **Customer is likely to CHURN**")
            st.progress(prob)
        else:
            st.success("✅ **Customer is likely to STAY**")
            st.progress(1 - prob)

        st.metric("Churn Probability", f"{prob*100:.2f}%")
        st.metric("Prediction Confidence", f"{confidence*100:.2f}%")

with col2:
    st.subheader("📊 Business Interpretation")

    if "pred" in locals():
        if pred == 1:
            st.markdown(
                """
                **Recommended Actions:**
                - Offer retention incentives
                - Improve customer support
                - Review pricing or subscription plan
                """
            )
        else:
            st.markdown(
                """
                **Insights:**
                - Customer shows strong engagement
                - Low churn risk
                - Maintain service quality
                """
            )

st.divider()

st.caption(
    "Built with ❤️ using Streamlit & Support Vector Machine (SVM) | Portfolio Project"
)
