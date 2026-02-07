import streamlit as st
from pipeline import run_pipeline
from dotenv import load_dotenv
import json
load_dotenv()

st.set_page_config(page_title="AI Agent Assessment", layout="wide")
st.title("Agent-Based Educational Content Generator")
st.markdown("Generator Agent → Reviewer Agent → Refinement (if needed)")

grade = st.number_input("Grade", min_value=1, max_value=10, value=4)
topic = st.text_input("Topic", value="Types of angles")

if st.button("Run Agents"):
    with st.spinner("Running agent pipeline..."):
        result = run_pipeline(grade, topic)

    st.subheader("🧠 Generator Output")
    # st.json(result["generated"])
    st.code(json.dumps(result["generated"], indent=2), language="json")
    
    st.subheader("🔍 Reviewer Feedback")
    st.code(json.dumps(result["review"], indent=2), language="json")

    if result["refined"]:
        st.subheader("♻️ Refined Output")
        st.code(json.dumps(result["refined"], indent=2), language="json")
