
import streamlit as st
from textblob import TextBlob
from datetime import datetime
import pandas as pd

# --- Page Configuration ---
st.set_page_config(
    page_title="E-commerce Review Intelligence System",
    page_icon="🔍",
    layout="wide"
)

# --- Initialize Session State ---
if 'review_input' not in st.session_state:
    st.session_state.review_input = ""

def clear_text():
    st.session_state.review_input = ""

# --- Professional Dark Styling with Advanced UI ---
st.markdown("""
    <style>

    /* Main Background */
    header[data-testid="stHeader"], .stApp, [data-testid="stAppViewContainer"] {
        background-color: #0e1117 !important;
    }

    /* Smooth Fade Animation */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(15px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .block-container {
        animation: fadeIn 1s ease;
    }

    /* Text Area Styling */
    .stTextArea textarea {
        background-color: #161b22 !important;
        color: #ffffff !important;
        caret-color: white !important;
        border-radius: 14px !important;
        border: 1px solid #30363d !important;
        font-size: 16px !important;
    }

    /* Animated Gradient Title */
    @keyframes colorChange {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .main-title {
        background: linear-gradient(-45deg, #58a6ff, #7ee0fb, #1f6feb, #ffffff);
        background-size: 400% 400%;
        animation: colorChange 2s ease infinite;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        font-weight: 800;
        font-size: 3.2rem;
    }

    /* Typing Subtitle */
    .typing-text {
        text-align: center;
        color: #7ee0fb;
        font-size: 18px;
        margin-top: -10px;
        animation: fadeIn 2s ease;
    }

    /* Highlight Features Title */
    .feature-title {
        background: linear-gradient(90deg, #58a6ff, #7ee0fb);
        padding: 10px;
        border-radius: 10px;
        color: white;
        font-weight: bold;
        text-align: center;
        margin-bottom: 15px;
        box-shadow: 0px 0px 10px rgba(88,166,255,0.4);
    }

    /* General Text */
    h3, p, label, span {
        color: #e0e0e0 !important;
    }

    /* Metric Cards */
    div[data-testid="stMetric"] {
        background: rgba(28, 33, 40, 0.75);
        padding: 20px;
        border-radius: 18px;
        border: 1px solid #30363d;
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        transition: 0.3s ease;
    }

    /* Hover Effect */
    div[data-testid="stMetric"]:hover {
        transform: translateY(-5px) scale(1.02);
        border: 1px solid #58a6ff;
        box-shadow: 0px 0px 20px rgba(88,166,255,0.4);
    }

    /* Buttons */
    button[kind="primary"], button[kind="secondary"] {
        background: linear-gradient(135deg, #1f6feb 0%, #111d2b 100%) !important;
        color: white !important;
        width: 100%;
        border-radius: 12px !important;
        height: 3.5em;
        font-weight: bold !important;
        border: none !important;
    }

    button[kind="primary"]:hover,
    button[kind="secondary"]:hover {
        box-shadow: 0px 0px 15px rgba(88,166,255,0.5);
        transform: scale(1.02);
    }

    /* Progress Bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #58a6ff, #7ee0fb);
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #11161d !important;
    }

    /* PROFESSIONAL TABLE DESIGN */
    div[data-testid="stDataFrame"] {
        border-radius: 18px;
        overflow: hidden;
        border: 1px solid #30363d;
        box-shadow: 0px 0px 25px rgba(0,0,0,0.35);
    }

    .stDataFrame table {
        border-collapse: collapse !important;
        width: 100%;
        font-size: 15px;
    }

    .stDataFrame thead tr th {
        background: linear-gradient(90deg, #1f6feb, #58a6ff) !important;
        color: white !important;
        font-size: 16px !important;
        text-align: center !important;
        padding: 14px !important;
        border: none !important;
    }

    .stDataFrame tbody tr {
        background-color: #161b22 !important;
        transition: 0.3s ease;
    }

    .stDataFrame tbody tr:nth-child(even) {
        background-color: #1c2128 !important;
    }

    .stDataFrame tbody tr:hover {
        background-color: #263244 !important;
        transform: scale(1.01);
    }

    .stDataFrame tbody td {
        color: #e6edf3 !important;
        padding: 12px !important;
        border-bottom: 1px solid #30363d !important;
        text-align: center !important;
    }

    </style>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:

    st.success("System Status: Online")

    st.markdown("---")

    st.markdown("""
    <div class='feature-title'>
    🔍 Features
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    ✔ Sentiment Detection  
    ✔ Fake Review Detection  
    ✔ Quality Issue Analysis  
    ✔ AI Polarity Score  
    ✔ Dynamic Interface  
    ✔ Multiple Review Analysis
    """)

    st.markdown("---")

    st.info("Version 2.6")

# --- Main Layout ---
left_spacer, center_content, right_spacer = st.columns([1, 5, 1])

with center_content:

    # --- Title ---
    st.markdown(
        "<h1 class='main-title'>E-commerce Review Intelligence System</h1>",
        unsafe_allow_html=True
    )

    # --- Subtitle ---
    st.markdown("""
        <div class='typing-text'>
        AI-powered Sentiment • Fake Review • Quality Detection
        </div>
    """, unsafe_allow_html=True)

    # --- Input Section ---
    st.subheader("📝 Customer Reviews")

    st.markdown(
        "Enter multiple reviews below (one review per line):"
    )

    user_review = st.text_area(
        "Paste the customer feedback here:",
        value=st.session_state.review_input,
        key="review_input",
        height=250
    )

    # --- Buttons ---
    col_btn1, col_btn2 = st.columns(2)

    with col_btn1:
        analyze_clicked = st.button("Analyze Reviews", type="primary")

    with col_btn2:
        st.button("Clear Input", on_click=clear_text, type="secondary")

    # --- Analysis ---
    if analyze_clicked:

        if not user_review.strip():
            st.error("Please enter reviews to analyze.")

        else:

            reviews = [
                review.strip()
                for review in user_review.split("\n")
                if review.strip()
            ]

            results = []
            total_polarity = 0 # Added to track overall polarity

            for review in reviews:

                blob = TextBlob(review)
                polarity = blob.sentiment.polarity
                total_polarity += polarity

                exclamation_count = review.count('!')

                # --- Sentiment Logic ---
                if exclamation_count > 10 or polarity < -0.18:
                    sentiment = "Negative 🔴"

                elif polarity > 0.18:
                    sentiment = "Positive 🔵"

                else:
                    sentiment = "Mixed/Neutral ⚪"

                # --- Authenticity Logic ---
                words = review.lower().split()

                word_count = len(words)

                unique_ratio = (
                    len(set(words)) / word_count
                    if word_count > 0 else 0
                )

                is_fake = (
                    (word_count < 6) or
                    (unique_ratio < 0.45 and word_count > 12) or
                    (exclamation_count > 4)
                )

                auth_status = (
                    "Authentic ✅"
                    if not is_fake else
                    "Suspected Fake 🚩"
                )

                # --- Issue Category ---
                quality_list = [
                    'broken',
                    'cheap',
                    'terrible',
                    'quality',
                    'faulty',
                    'waste'
                ]

                issue_found = (
                    "Quality Issue ⚠️"
                    if any(word in review.lower()
                           for word in quality_list)
                    else
                    "General Feedback 💬"
                )

                # --- Store Results ---
                results.append({
                    "Review": review,
                    "Sentiment": sentiment,
                    "Authenticity": auth_status,
                    "Category": issue_found,
                    "Polarity Score": round(polarity, 2)
                })

            # --- Convert to DataFrame ---
            df = pd.DataFrame(results)

            # --- Results Section ---
            st.markdown("## 📊 Review Analysis Table")

            st.dataframe(
                df,
                use_container_width=True,
                height=350
            )

            # --- Overall Summary ---
            st.markdown("## 🧠 Overall AI Insights")

            positive_count = (
                df["Sentiment"]
                .str.contains("Positive")
                .sum()
            )

            negative_count = (
                df["Sentiment"]
                .str.contains("Negative")
                .sum()
            )

            neutral_count = (
                df["Sentiment"]
                .str.contains("Mixed")
                .sum()
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Positive Reviews", positive_count)

            with col2:
                st.metric("Negative Reviews", negative_count)

            with col3:
                st.metric("Neutral Reviews", neutral_count)
        

    # --- Footer ---
    st.markdown("""
        <div style='text-align:center; color:#484f58;'>
        Engine: AI Analysis v2.6 | Dynamic Premium Interface
        </div>
    """, unsafe_allow_html=True)