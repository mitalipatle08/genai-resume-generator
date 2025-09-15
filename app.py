
import streamlit as st
import openai
from prompts import resume_prompt, jd_prompt

# Load API key
openai.api_key = st.secrets["OPENAI_API_KEY"]

st.set_page_config(page_title="GenAI Resume & JD Generator", layout="wide")
st.title("Generative AI Resume & Job Description Generator")

# Tabs for Resume and JD
tab1, tab2 = st.tabs(["Resume Generator", "Job Description Generator"])

with tab1:
    st.header("Resume Generator")
    name = st.text_input("Your Name")
    role = st.text_input("Target Role", "Data Scientist")
    exp = st.number_input("Years of Experience", min_value=0, max_value=40, value=5)
    skills = st.text_area("Skills (comma separated)", "Python, SQL, Machine Learning, Generative AI")
    achievements = st.text_area("Key Achievements", "Built an ML pipeline, Developed GenAI app")

    if st.button("Generate Resume"):
        prompt = resume_prompt.format(name=name, role=role, exp=exp, skills=skills, achievements=achievements)
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "system", "content": "You are an expert resume writer."},
                      {"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=500
        )
        st.success("Generated Resume:")
        st.write(response["choices"][0]["message"]["content"])

with tab2:
    st.header("Job Description Generator")
    job_title = st.text_input("Job Title", "Data Scientist")
    responsibilities = st.text_area("Responsibilities", "Build ML models, Analyze data, Present insights")
    requirements = st.text_area("Requirements", "Python, SQL, ML, GenAI")

    if st.button("Generate JD"):
        prompt = jd_prompt.format(job_title=job_title, responsibilities=responsibilities, requirements=requirements)
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "system", "content": "You are an HR expert writing professional job descriptions."},
                      {"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=500
        )
        st.success("Generated Job Description:")
        st.write(response["choices"][0]["message"]["content"])

