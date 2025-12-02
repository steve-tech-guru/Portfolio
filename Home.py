import streamlit as st

# --- CUSTOM CSS FOR SPACING AND TEXT STYLING ---
st.markdown("""
    <style>
        /* Subheader styling */
        .centered-subheader {
            text-align: center;
            font-size: 40px;  /* Bigger than normal subheader */
            font-weight: 700;
            margin-bottom: 20px;
        }

        /* Smaller title / tagline styling */
        .centered-title-lite {
            text-align: center;
            font-size: 18px;
            font-weight: 500;
            margin-top: -10px;
            margin-bottom: 40px;
        }

        /* Paragraph styling */
        .paragraph {
            font-size: 16px;
            line-height: 1.8;
            text-align: justify;
            margin-bottom: 30px;
        }

        /* Core values section */
        .core-values {
            font-size: 18px;
            font-weight: 600;
            line-height: 1.8;
            text-align: center;
            margin-top: 40px;
        }

        /* Column content spacing */
        .column-content {
            padding: 0 20px;
        }
    </style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.markdown("<div class='centered-subheader'>Steve Onsare Website</div>", unsafe_allow_html=True)
st.markdown("<div class='centered-title-lite'>Tech explorer & problem solver</div>", unsafe_allow_html=True)

# --- TWO COLUMNS ---
col1, col2 = st.columns([1, 1])

# --- LEFT COLUMN (IMAGE) ---
with col1:
    st.markdown("<div class='column-content'>", unsafe_allow_html=True)
    st.image("https://images.pexels.com/photos/1851243/pexels-photo-1851243.jpeg", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# --- RIGHT COLUMN (ABOUT ME) ---
with col2:
    st.markdown("<div class='column-content'>", unsafe_allow_html=True)
    st.markdown("<div class='paragraph'>I am Steve, a passionate tech enthusiast who enjoys building small projects and experimenting with new ideas. I love exploring nature, swimming, and meeting new people, as I find inspiration in experiences and connections around me. Combining my curiosity and creativity, I aim to learn continuously, solve problems, and create projects that make life a little easier and more enjoyable for others.</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# --- CORE VALUES SECTION ---
st.markdown("<div class='core-values'>I value curiosity, creativity, and integrity. I believe in learning constantly, building with purpose, and connecting genuinely with people to make a meaningful impact.</div>", unsafe_allow_html=True)

# --- ADD SPACING AT THE BOTTOM ---
st.markdown("<div style='margin-bottom:50px'></div>", unsafe_allow_html=True)
