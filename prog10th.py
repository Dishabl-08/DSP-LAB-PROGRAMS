# streamlit_app.py
import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="GDPR vs DPDP Case Study", layout="wide")
st.title("📊 GDPR vs DPDP Act 2023 Case Study")

# -------------------- Comparative Chart --------------------
st.subheader("Comparative Chart: GDPR vs DPDP Act 2023")

data = {
    "Feature / Principle": [
        "Scope",
        "Personal Data Definition",
        "Consent",
        "Data Protection Officer (DPO)",
        "Data Subject Rights",
        "Data Breach Notification",
        "Penalties",
        "Cross-Border Data Transfer",
        "Children’s Data",
        "Data Protection by Design & Default"
    ],
    "GDPR (EU, 2018)": [
        "Applies to all organizations processing personal data of EU residents, including non-EU entities.",
        "Any information relating to an identifiable person (name, email, IP, location, etc.)",
        "Must be freely given, specific, informed, and revocable",
        "Mandatory for large-scale processing or sensitive data",
        "Access, rectification, erasure, portability, objection, restriction of processing",
        "Notify authorities within 72 hours; communicate to affected individuals if high risk",
        "Up to €20 million or 4% of global annual turnover, whichever is higher",
        "Allowed under adequacy decision or standard contractual clauses",
        "Parental consent required for under 16",
        "Mandatory for all systems and processes"
    ],
    "DPDP Act 2023 (India)": [
        "Applies to entities processing personal data of individuals in India, regardless of location",
        "Similar definition, including sensitive personal data (financial, health, biometric, etc.)",
        "Consent must be clear, free, informed, and explicit; revocable",
        "Mandatory for certain entities; ensures compliance with DPDP Act",
        "Access, correction, erasure, grievance redressal; emphasis on AI & profiling transparency",
        "Notify Data Protection Authority (DPA) and affected individuals promptly",
        "Up to ₹250 crore or 5% of total turnover; imprisonment possible for willful negligence",
        "Allowed under government/DP authority rules",
        "Parental consent required for under 18",
        "Emphasized, including AI/ML compliance"
    ]
}

df = pd.DataFrame(data)
st.dataframe(df)

# -------------------- DPO Roles --------------------
st.subheader("Role of Data Protection Officer (DPO)")

dpo_data = {
    "Responsibility": [
        "Compliance Oversight",
        "Point of Contact",
        "Risk Assessment & Mitigation",
        "Training & Awareness",
        "Reporting"
    ],
    "GDPR Role": [
        "Monitors GDPR compliance across the organization",
        "Liaises with data subjects & supervisory authorities",
        "Conducts DPIAs (Data Protection Impact Assessments)",
        "Educates staff on GDPR obligations",
        "Reports breaches & regulatory matters to authority"
    ],
    "DPDP Act Role": [
        "Monitors DPDP compliance, including internal policies and procedures",
        "Liaises with Data Protection Authority and individuals",
        "Conducts risk assessments for processing operations; ensures data minimization",
        "Educates staff on DPDP Act, sensitive data handling, AI ethics",
        "Reports breaches, audits, and non-compliance issues to DPA"
    ]
}

dpo_df = pd.DataFrame(dpo_data)
st.dataframe(dpo_df)

# -------------------- Mock Incident Report --------------------
st.subheader("Generate Mock Incident Report")

with st.form("incident_form"):
    org_name = st.text_input("Organization Name")
    dpo_name = st.text_input("DPO / Responsible Person")
    incident_type = st.selectbox("Type of Incident", ["Data Breach", "Unauthorized Access", "Data Loss", "Leak", "Other"])
    incident_datetime = st.date_input("Date of Incident", datetime.today())
    affected_data = st.text_area("Categories of Personal Data Affected")
    affected_count = st.number_input("Estimated Number of Individuals Affected", min_value=1, value=1)
    cause = st.text_area("Cause of Incident")
    actions_taken = st.text_area("Immediate Actions Taken")
    risk_level = st.selectbox("Risk Level", ["Low", "Medium", "High"])
    impact = st.text_area("Potential Impact")
    notified_authority = st.selectbox("Regulatory Authority Notified?", ["Yes", "No"])
    notified_individuals = st.selectbox("Affected Individuals Notified?", ["Yes", "No"])
    preventive_measures = st.text_area("Preventive Measures")
    closure_date = st.date_input("Incident Resolved Date", datetime.today())
    lessons_learned = st.text_area("Lessons Learned / Recommendations")
    
    submitted = st.form_submit_button("Generate Report")

if submitted:
    report = f"""
**Incident Report**

Organization Name: {org_name}
DPO / Responsible Person: {dpo_name}
Date of Report: {datetime.today().strftime('%Y-%m-%d')}
Incident Type: {incident_type}
Date & Time of Incident: {incident_datetime}

Affected Data:
{affected_data}
Estimated Number of Individuals Affected: {affected_count}

Cause of Incident:
{cause}

Immediate Actions Taken:
{actions_taken}

Risk Assessment:
- Likelihood: {risk_level}
- Potential Impact: {impact}

Notification:
- Regulatory Authority Notified: {notified_authority}
- Affected Individuals Notified: {notified_individuals}

Preventive Measures:
{preventive_measures}

Incident Closure:
- Date Resolved: {closure_date}
- Lessons Learned / Recommendations: {lessons_learned}

Reported By: {dpo_name}
Approved By DPO: {dpo_name}
"""
    st.markdown(report)
