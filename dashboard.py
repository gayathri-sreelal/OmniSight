import streamlit as st
import os

st.set_page_config(page_title="OmniSight AI", layout="wide")
st.title("🔍 OmniSight AI")
st.subheader("Multimodal UI Self-Healing & RPA Agent")
st.write("An intelligent automation system that detects UI issues and suggests automated recovery fixes.")

st.divider()

# Execution Overview
reports_dir = "analysis_reports"
report_files = [f for f in os.listdir(reports_dir) if f.endswith(".txt")] if os.path.exists(reports_dir) else []

bug_count = 0
for rf in report_files:
    with open(os.path.join(reports_dir, rf), "r", encoding="utf-8") as f:
        if "Bug detected: True" in f.read():
            bug_count += 1

col1, col2, col3 = st.columns(3)
col1.metric("Total Screenshots Analyzed", len(report_files))
col2.metric("Issues Detected", bug_count)
col3.metric("Clean Pages", len(report_files) - bug_count)

st.divider()
st.subheader("📋 Analysis Reports")

for rf in report_files:
    with open(os.path.join(reports_dir, rf), "r", encoding="utf-8") as f:
        content = f.read()
    with st.expander(rf.replace("_report.txt", "")):
        st.text(content)