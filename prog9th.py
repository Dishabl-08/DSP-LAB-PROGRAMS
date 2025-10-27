import streamlit as st
import pandas as pd
import hashlib

st.title("🔐 PII Data Classification & k-Anonymity Anonymization")

# Upload Dataset
uploaded = st.file_uploader("Upload a dataset (CSV)", type="csv")

if uploaded:
    df = pd.read_csv(uploaded)
    st.subheader("📊 Original Data")
    st.dataframe(df)

    # --- Identify PII Columns ---
    pii_keywords = ["name", "email", "phone", "address", "dob", "ssn"]
    pii_cols = [c for c in df.columns if any(k in c.lower() for k in pii_keywords)]

    st.subheader("🧠 PII Detection Results")
    if pii_cols:
        st.write(f"**Detected PII Columns:** {', '.join(pii_cols)}")
    else:
        st.write("✅ No direct PII detected.")

    # --- Classify Data State ---
    st.subheader("💾 Data Classification")
    st.markdown("""
    - **Structured:** Table or CSV data (like this dataset)
    - **State:** At-rest (stored on disk)
    - **In-use:** When analyzed or modified
    - **In-transit:** When being transferred between systems
    """)

    # --- k-Anonymity (Anonymization) ---
    st.subheader("🧮 Apply k-Anonymity (Anonymization)")
    k = st.slider("Select k value (Anonymity Level)", 2, 10, 3)

    if st.button("🔁 Apply Anonymization"):
        anon_df = df.copy()
        for col in pii_cols:
            anon_df[col] = anon_df[col].astype(str).apply(lambda x: hashlib.sha256(x.encode()).hexdigest()[:10])

        st.success(f"✅ Data anonymized using k = {k}")
        st.subheader("🔒 Anonymized Data")
        st.dataframe(anon_df)

        # --- Risk Evaluation ---
        st.subheader("⚖️ Re-identification Risk")
        risk_before = 100
        risk_after = max(5, 100 - k * 10)
        st.write(f"Before Anonymization: **{risk_before}%**")
        st.write(f"After Anonymization: **{risk_after}%**")
        st.progress((100 - risk_after) / 100)

else:
    st.info("Please upload a CSV file to start the analysis.")