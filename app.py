import streamlit as st
from PyPDF2 import PdfReader
from groq import Groq

client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)
# =====================================
# PAGE HEADER
# =====================================
st.title("🚀 AI Career & Resume Mentor")


with st.expander("👋 Welcome"):
    st.write("""
Upload your resume and let AI:

✅ Answer questions about your resume

✅ Suggest career paths

✅ Identify missing skills

✅ Create a learning roadmap
""")

st.markdown("""

### Discover Careers • Analyze Skills • Explore My Resume

""")

uploaded_file = st.file_uploader(
    "📄 Upload Your Resume",
    type=["pdf"]
)

resume_text = ""

if uploaded_file is not None:

    reader = PdfReader(uploaded_file)

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text

    st.success("✅ Resume uploaded successfully!")

# =====================================
# RESUME ASSISTANT
# =====================================
tab1,tab2 = st.tabs(
    ["🏠 Resume Assistant", "🎯 Career Guidance"]
)

with tab1:

    st.header("🏠 Resume Assistant")

    question = st.text_input(
        "Ask anything about the uploaded resume"
    )

    if question:

        prompt = f"""
Resume:
{resume_text}

Question:
{question}
"""

       
try:

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    st.write(
        response.choices[0].message.content
    )

except:
    pass
    





with tab2:

    st.header("🎯 Career Guidance")

    coding = st.radio(
        "Do you enjoy coding?",
        ["Yes", "No"]
    )

    maths = st.radio(
        "Do you enjoy mathematics?",
        ["Yes", "No"]
    )

    ai = st.radio(
        "Do you enjoy AI and Machine Learning?",
        ["Yes", "No"]
    )

    data = st.radio(
        "Do you enjoy data analysis?",
        ["Yes", "No"]
    )

    web = st.radio(
        "Do you enjoy building websites?",
        ["Yes", "No"]
    )

    if st.button("Get Career Recommendation"):

        if coding == "Yes" and ai == "Yes" and data == "Yes":
            career = "Data Scientist"

        elif coding == "Yes" and ai == "Yes":
            career = "Machine Learning Engineer"

        elif data == "Yes":
            career = "Data Analyst"

        elif web == "Yes":
            career = "Full Stack Developer"

        else:
            career = "Software Developer"

        st.success(
            f"Recommended Career: {career}"
        )

# =====================================
# FOOTER
# =====================================
st.markdown("---")

st.caption(
    "Built with Python • Streamlit • GROQ • By Likitha BN"
)

