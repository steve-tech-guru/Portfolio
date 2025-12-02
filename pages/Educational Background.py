import streamlit as st

st.title("Educational Background")

# --- CUSTOM CSS ---
st.markdown("""
    <style>
        .main-container {
            width: 75%;
            margin-left: auto;
            margin-right: auto;
        }

        .edu-card {
            border: 2px solid #000000;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 40px;
        }

        .edu-tag {
            font-size: 40px;
            font-weight: 700;
            text-align: center;
            padding: 10px;
            border-radius: 5px;
            background-color: #f0f0f0;
            margin-bottom: 15px;
        }

        .edu-title {
            font-size: 22px;
            font-weight: 600;
            margin-bottom: 10px;
            text-align: center;
        }

        .edu-desc {
            font-size: 16px;
            line-height: 1.7;
            text-align: justify;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-container'>", unsafe_allow_html=True)

# --- ENTRY 1 ---
st.markdown("""
<div class='edu-card'>
    <div class='edu-tag'>1</div>
    <div class='edu-title'>Masomo Primary School</div>
    <div class='edu-desc'>
        Completed primary education (2006 - 2012), laying the foundation for strong literacy, numeracy, and problem-solving skills. 
        Actively participated in extracurricular activities such as debates and sports.
    </div>
</div>
""", unsafe_allow_html=True)

# --- ENTRY 2 ---
st.markdown("""
<div class='edu-card'>
    <div class='edu-tag'>2</div>
    <div class='edu-title'>Elimu High School</div>
    <div class='edu-desc'>
        Attended high school (2012 - 2016) with strong academic performance. Focused on STEM subjects including mathematics, physics, and computer science. 
        Participated in school clubs, coding competitions, and community volunteering projects.
    </div>
</div>
""", unsafe_allow_html=True)

# --- ENTRY 3 ---
st.markdown("""
<div class='edu-card'>
    <div class='edu-tag'>3</div>
    <div class='edu-title'>AI with Python Bootcamp</div>
    <div class='edu-desc'>
        Attended and completed a two-month intensive AI with Python bootcamp. Learned practical skills in machine learning, data analysis, and Python programming. 
        Completed hands-on projects including building predictive models and dashboards.
    </div>
</div>
""", unsafe_allow_html=True)

# --- ENTRY 4 ---
st.markdown("""
<div class='edu-card'>
    <div class='edu-tag'>4</div>
    <div class='edu-title'>University of XYZ</div>
    <div class='edu-desc'>
        Bachelor of Science in Data Analysis (2018 - 2022). Gained advanced skills in data cleaning, visualization, and statistical analysis. 
        Completed projects involving real-world datasets and internships focusing on tech problem solving.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
