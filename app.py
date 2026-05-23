import streamlit as st
import pandas as pd
import os
import base64
import time
import matplotlib.pyplot as plt
from PIL import Image
import cv2
import numpy as np
import easyocr
from dotenv import load_dotenv
from gpt_engine import gpt_evaluate, extract_score

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="AI Examiner💗 ",
    page_icon="📒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# LOAD ENV
# =========================================================
load_dotenv()

# =========================================================
# EASY OCR
# =========================================================
reader = easyocr.Reader(['en'])

# =========================================================
# DATABASE
# =========================================================
DB_FILE = "database.csv"

DEFAULT_COLUMNS = [
    "Name",
    "RollNo",
    "Class",
    "Subject",
    "Score",
    "KeywordScore",
    "Words",
    "AI_Feedback"
]

# =========================================================
# DATABASE FUNCTIONS
# =========================================================
def load_db():

    if not os.path.exists(DB_FILE):

        df = pd.DataFrame(columns=DEFAULT_COLUMNS)
        df.to_csv(DB_FILE, index=False)

        return df

    if os.path.getsize(DB_FILE) == 0:

        df = pd.DataFrame(columns=DEFAULT_COLUMNS)
        df.to_csv(DB_FILE, index=False)

        return df

    try:

        df = pd.read_csv(DB_FILE)

        for col in DEFAULT_COLUMNS:

            if col not in df.columns:
                df[col] = ""

        return df

    except:

        df = pd.DataFrame(columns=DEFAULT_COLUMNS)
        df.to_csv(DB_FILE, index=False)

        return df


def save_db(df):

    df.to_csv(DB_FILE, index=False)

# =========================================================
# OCR PREPROCESSING
# =========================================================
def preprocess_image(image):

    img = np.array(image)

    gray = cv2.cvtColor(
        img,
        cv2.COLOR_RGB2GRAY
    )

    gray = cv2.GaussianBlur(
        gray,
        (5, 5),
        0
    )

    thresh = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    return thresh

# =========================================================
# OCR EXTRACTION
# =========================================================
def extract_text(image):

    processed = preprocess_image(image)

    result = reader.readtext(
        processed,
        detail=0,
        paragraph=True
    )

    return " ".join(result)

# =========================================================
# BACKGROUND + UI
# =========================================================
def set_bg(image_file):

    with open(image_file, "rb") as f:

        encoded = base64.b64encode(
            f.read()
        ).decode()

    st.markdown(f"""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

    * {{
        font-family: 'Poppins', sans-serif;
    }}

    html, body, [class*="css"] {{
        color: white;
    }}

    .stApp {{
        background-image: url("data:image/png;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    .stApp::before {{
        content: "";
        position: fixed;
        width: 100%;
        height: 100%;
        background: linear-gradient(
            rgba(2,6,23,0.95),
            rgba(5,10,25,0.97)
        );
        z-index: 0;
    }}

    .block-container {{
        position: relative;
        z-index: 1;
        padding-top: 1rem;
    }}

    /* ================= SIDEBAR ================= */

    section[data-testid="stSidebar"] {{

        background: linear-gradient(
            180deg,
            rgba(2,6,23,0.96),
            rgba(15,23,42,0.96)
        );

        border-right: 1px solid rgba(0,255,255,0.15);

        backdrop-filter: blur(18px);

        box-shadow:
            0 0 25px rgba(0,255,255,0.08);

        padding-top: 20px;
    }}

    section[data-testid="stSidebar"] h1 {{

        color: #00e5ff;

        font-size: 34px;

        font-weight: 700;

        text-align: center;

        text-shadow:
            0 0 10px #00e5ff,
            0 0 25px #00ffff;

        animation: glowText 2s infinite alternate;
    }}

    div[role="radiogroup"] > label {{

        background: rgba(255,255,255,0.05);

        border-radius: 18px;

        padding: 14px;

        margin-bottom: 18px;

        transition: 0.3s ease;

        border: 1px solid rgba(255,255,255,0.08);
    }}

    div[role="radiogroup"] > label:hover {{

        transform: translateX(6px);

        background: rgba(0,229,255,0.12);

        box-shadow:
            0 0 20px rgba(0,255,255,0.25);
    }}

    .sidebar-card {{

        background: rgba(255,255,255,0.06);

        border-radius: 20px;

        padding: 18px;

        margin-top: 25px;

        border: 1px solid rgba(255,255,255,0.08);

        box-shadow:
            0 0 18px rgba(0,255,255,0.08);
    }}

    /* ================= TITLE ================= */

    .top-line {{

        width: 100%;

        height: 5px;

        border-radius: 20px;

        margin-bottom: 25px;

        background: linear-gradient(
            90deg,
            #00e5ff,
            #2563eb,
            #00ffff
        );

        box-shadow:
            0 0 20px #00e5ff;
    }}

    .title {{

        font-size: 62px;

        font-weight: 700;

        text-align: center;

        color: white;

        text-shadow:
            0 0 10px #00e5ff,
            0 0 30px #00e5ff,
            0 0 50px #00ffff;
    }}

    .subtitle {{

        text-align: center;

        font-size: 18px;

        color: #dbeafe;

        margin-bottom: 35px;
    }}

    /* ================= GLASS ================= */

    .glass {{

        background: rgba(255,255,255,0.07);

        backdrop-filter: blur(18px);

        border: 1px solid rgba(255,255,255,0.12);

        border-radius: 24px;

        padding: 25px;

        margin-bottom: 25px;

        box-shadow:
            0 8px 32px rgba(0,255,255,0.12);

        transition: 0.4s ease;
    }}

    .glass:hover {{

        transform: translateY(-5px);

        box-shadow:
            0 0 40px rgba(0,255,255,0.3);
    }}

    /* ================= BUTTON ================= */

    div.stButton > button {{

        width: 100%;

        border: none;

        border-radius: 16px;

        padding: 15px;

        font-size: 18px;

        font-weight: 600;

        color: white;

        background: linear-gradient(
            135deg,
            #00e5ff,
            #2563eb
        );

        transition: 0.3s ease;

        box-shadow:
            0 0 25px rgba(0,255,255,0.25);
    }}

    div.stButton > button:hover {{

        transform: scale(1.03);

        box-shadow:
            0 0 40px rgba(0,255,255,0.6);
    }}

    /* ================= METRICS ================= */

    [data-testid="metric-container"] {{

        background: rgba(255,255,255,0.08);

        border-radius: 18px;

        padding: 16px;

        border: 1px solid rgba(255,255,255,0.12);

        box-shadow:
            0 0 20px rgba(0,255,255,0.12);
    }}

    [data-testid="stMetricValue"] {{

        color: #00e5ff;
    }}

    @keyframes glowText {{

        from {{
            text-shadow: 0 0 10px #00e5ff;
        }}

        to {{
            text-shadow:
                0 0 20px #00ffff,
                0 0 40px #00e5ff;
        }}
    }}

    </style>
    """, unsafe_allow_html=True)

# =========================================================
# BACKGROUND
# =========================================================
set_bg("assets/bg.png")

# =========================================================
# SIDEBAR
# =========================================================
st.sidebar.markdown("""
# 🤍 AI Examiner📔
### ⚡ Smart Evaluation System
""")

page = st.sidebar.radio(
    "📂 Navigation",
    [
        "🏠 Dashboard",
        "📊 Analytics",
        "📜 Student History",
        "ℹ️ About"
    ]
)

st.sidebar.markdown("""
<div class="sidebar-card">

<h3 style="color:#00e5ff;text-align:center;">
🤖 AI STATUS
</h3>

<p style="text-align:center;">
Gemini AI + OCR Active
</p>

</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div class="sidebar-card">

<h3 style="color:#00e5ff;text-align:center;">
📊 SYSTEM
</h3>

<p style="text-align:center;">
Industrial AI Dashboard
</p>

</div>
""", unsafe_allow_html=True)

# =========================================================
# SUBJECTS
# =========================================================
subjects = [
    "Maths",
    "Science",
    "English",
    "Physics",
    "Chemistry",
    "Biology",
    "Computer Science",
    "History",
    "Geography"
]

# =========================================================
# DASHBOARD
# =========================================================
if page == "🏠 Dashboard":

    st.markdown("""
    <div class="top-line"></div>

    <div class="title">
    🧠 AI EXAMINER ❤️
    </div>

    <div class="subtitle">
    Smart OCR • AI Evaluation • Student Analytics
    </div>
    """, unsafe_allow_html=True)

    left, space, right = st.columns([5,0.3,5])

    with left:

        st.markdown('<div class="glass">', unsafe_allow_html=True)

        st.subheader("👨‍🎓 Student Information")

        c1, c2 = st.columns(2)

        with c1:
            name = st.text_input("Student Name")

        with c2:
            roll_no = st.text_input("Roll Number")

        c3, c4 = st.columns(2)

        with c3:
            student_class = st.selectbox(
                "Class",
                [
                    "6th",
                    "7th",
                    "8th",
                    "9th",
                    "10th",
                    "11th",
                    "12th"
                ]
            )

        with c4:
            subject = st.selectbox(
                "Subject",
                subjects
            )

        q_file = st.file_uploader(
            "📄 Upload Question Image",
            type=["png", "jpg", "jpeg"]
        )

        st.markdown('</div>', unsafe_allow_html=True)

    with right:

        st.markdown('<div class="glass">', unsafe_allow_html=True)

        st.subheader("✍️ Upload Answer Sheet")

        a_file = st.file_uploader(
            "📄 Upload Answer Image",
            type=["png", "jpg", "jpeg"]
        )

        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    b1, b2, b3 = st.columns([1,2,1])

    with b2:
        evaluate_btn = st.button(
            "🚀 Evaluate with AI"
        )

    if evaluate_btn:

        if not name or not roll_no or not q_file or not a_file:

            st.error("⚠️ Please fill all fields")

        else:

            loading = st.empty()

            for i in range(3):

                loading.markdown(f"""
                <h2 style="
                    text-align:center;
                    color:#00e5ff;
                ">
                🤖 AI ENGINE ANALYZING{'.'*(i+1)}
                </h2>
                """, unsafe_allow_html=True)

                time.sleep(0.7)

            loading.empty()

            question_img = Image.open(q_file)
            answer_img = Image.open(a_file)

            with st.spinner(
                "🧠 Extracting Text..."
            ):

                question_text = extract_text(question_img)
                answer_text = extract_text(answer_img)

            with st.spinner(
                "🤖 Gemini AI Evaluating..."
            ):

                gpt_result = gpt_evaluate(
                    question_text,
                    answer_text,
                    subject
                )

            score = extract_score(gpt_result)

            keyword_score = len(
                set(question_text.lower().split()).intersection(
                    set(answer_text.lower().split())
                )
            )

            words = len(answer_text.split())

            df = load_db()

            new_data = pd.DataFrame([{
                "Name": name,
                "RollNo": roll_no,
                "Class": student_class,
                "Subject": subject,
                "Score": score,
                "KeywordScore": keyword_score,
                "Words": words,
                "AI_Feedback": gpt_result
            }])

            df = pd.concat(
                [df, new_data],
                ignore_index=True
            )

            save_db(df)

            st.markdown("""
            <div class="glass">
            <h1 style="
                text-align:center;
                color:#00e5ff;
            ">
            📊 STUDENT AI REPORT
            </h1>
            </div>
            """, unsafe_allow_html=True)

            left2, gap, right2 = st.columns([5,0.3,5])

            with left2:

                st.markdown('<div class="glass">', unsafe_allow_html=True)

                st.subheader("📄 Question Image")
                st.image(question_img, width='stretch')

                st.markdown("<br>", unsafe_allow_html=True)

                st.subheader("✍️ Answer Image")
                st.image(answer_img, width='stretch')

                st.markdown('</div>', unsafe_allow_html=True)

            with right2:

                st.markdown('<div class="glass">', unsafe_allow_html=True)

                st.subheader("📘 Extracted Question")
                st.write(question_text)

                st.markdown("<br>", unsafe_allow_html=True)

                st.subheader("📝 Extracted Answer")
                st.write(answer_text)

                st.markdown("<br>", unsafe_allow_html=True)

                st.subheader("🤖 Gemini AI Feedback")
                st.write(gpt_result)

                st.markdown('</div>', unsafe_allow_html=True)

            st.markdown("<br><br>", unsafe_allow_html=True)

            m1, m2, m3 = st.columns(3)

            with m1:
                st.metric(
                    "⭐ Final Score",
                    f"{score}/10"
                )

            with m2:
                st.metric(
                    "🔑 Keywords",
                    keyword_score
                )

            with m3:
                st.metric(
                    "📝 Words",
                    words
                )

# =========================================================
# ANALYTICS
# =========================================================
elif page == "📊 Analytics":

    st.markdown("""
    <div class="top-line"></div>

    <div class="title">
    📊 ANALYTICS
    </div>
    """, unsafe_allow_html=True)

    df = load_db()

    if not df.empty:

        m1, m2, m3 = st.columns(3)

        with m1:
            st.metric(
                "👨‍🎓 Total Students",
                len(df)
            )

        with m2:
            st.metric(
                "⭐ Average Score",
                round(df["Score"].mean(), 2)
            )

        with m3:
            st.metric(
                "🏆 Highest Score",
                df["Score"].max()
            )

        c1, gap, c2 = st.columns([5,0.3,5])

        with c1:

            st.markdown('<div class="glass">', unsafe_allow_html=True)

            fig, ax = plt.subplots(figsize=(6,4))

            ax.plot(
                df.index,
                df["Score"],
                marker='o',
                linewidth=3
            )

            st.pyplot(fig)

            st.markdown('</div>', unsafe_allow_html=True)

        with c2:

            st.markdown('<div class="glass">', unsafe_allow_html=True)

            fig2, ax2 = plt.subplots(figsize=(5,5))

            subject_counts = df[
                "Subject"
            ].value_counts()

            ax2.pie(
                subject_counts,
                labels=subject_counts.index,
                autopct="%1.1f%%"
            )

            st.pyplot(fig2)

            st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# HISTORY
# =========================================================
elif page == "📜 Student History":

    st.markdown("""
    <div class="top-line"></div>

    <div class="title">
    📜 STUDENT HISTORY
    </div>
    """, unsafe_allow_html=True)

    df = load_db()

    if df.empty:

        st.warning("No records found")

    else:

        for index, row in df.iterrows():

            with st.expander(
                f"👨‍🎓 {row['Name']} | {row['Subject']}"
            ):

                st.write(f"🎫 Roll No: {row['RollNo']}")
                st.write(f"🏫 Class: {row['Class']}")
                st.write(f"⭐ Score: {row['Score']}/10")
                st.write(f"🔑 Keyword Score: {row['KeywordScore']}")
                st.write(f"📝 Words: {row['Words']}")

                st.markdown("### 🤖 AI Report")

                st.info(row["AI_Feedback"])

# =========================================================
# ABOUT
# =========================================================
elif page == "ℹ️ About":

    st.markdown("""
    <div class="top-line"></div>

    <div class="title">
    ℹ️ ABOUT
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    ### 🚀 Features

    - AI OCR Extraction
    - Gemini AI Evaluation
    - Student Analytics
    - Modern Industrial UI
    - AI Performance Reports
    - OCR Visual Pipeline
    - Analytics Dashboard

    ### 🧠 Technologies

    - Streamlit
    - EasyOCR
    - OpenCV
    - Gemini AI
    - Pandas
    - Matplotlib
    """)