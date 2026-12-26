from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

HERE = Path(__file__).parent
FEATURES = ["recency", "history", "mens", "womens", "newbie", "zip_code", "channel"]


@st.cache_resource
def load_model():
    return joblib.load(HERE / "model.joblib")


@st.cache_data
def load_curve():
    return pd.read_csv(HERE / "curve.csv", index_col="% emailed")


def score(customers, bundle):
    X = pd.get_dummies(customers[FEATURES], columns=["zip_code", "channel"], dtype=float)
    X = X.reindex(columns=bundle["columns"], fill_value=0)
    # class transformation: uplift = 2 * P(z = 1) - 1
    return 2 * bundle["model"].predict_proba(X)[:, 1] - 1


st.title("Email Targeting: Women's Campaign")
st.write("Choose how many customers to email, ranked by the uplift model.")

upload = st.file_uploader("Customer CSV (optional, a sample is used otherwise)", type="csv")
customers = pd.read_csv(upload if upload else HERE / "sample_customers.csv")

missing = [c for c in FEATURES if c not in customers.columns]
if missing:
    st.error(f"Missing columns: {', '.join(missing)}")
    st.stop()

share = st.slider("Share of customers to email (%)", 10, 100, 50, step=10)
value = st.number_input("Value per extra visit ($, assumed)", 0.0, value=1.00, step=0.10)
cost = st.number_input("Cost per email ($, assumed)", 0.0, value=0.03, step=0.01)

curve = load_curve()
n = len(customers)
n_email = round(n * share / 100)
extra = curve.loc[share, "ClassTransform"] * n / 1000
random_extra = curve.loc[share, "Random"] * n / 1000
profit = extra * value - n_email * cost

col1, col2, col3 = st.columns(3)
col1.metric("Customers to email", f"{n_email:,}")
col2.metric("Estimated extra visits", f"{extra:,.0f}", f"{extra - random_extra:+,.0f} vs random")
col3.metric("Estimated profit", f"${profit:,.0f}")

st.subheader("Extra visits per 1,000 customers (test set)")
st.line_chart(curve[["ClassTransform", "Random"]])
st.caption("Estimates assume your customers resemble those in the Hillstrom experiment.")

customers["uplift_score"] = score(customers, load_model())
targets = customers.nlargest(n_email, "uplift_score")
st.dataframe(targets.head(20))
st.download_button("Download target list", targets.to_csv(index=False),
                   "target_list.csv", "text/csv")
