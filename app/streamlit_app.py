import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import os
import io

# Page configuration MUST be the first Streamlit command
st.set_page_config(
    page_title="SmartHire",
    page_icon="💼",
    layout="wide"
)

# -------------------------
# Safe Imports
# -------------------------
try:
    from src.parsing.resume_parser import extract_text
except Exception as e:
    st.error(f"❌ Error importing resume parser:\n\n{e}")
    st.stop()

try:
    from src.models.classifier import predict_category
except Exception as e:
    st.error(f"❌ Error importing classifier:\n\n{e}")
    st.stop()

try:
    from src.models.recommender import recommend_jobs
except Exception as e:
    st.error(f"❌ Error importing recommender:\n\n{e}")
    st.stop()

# =========================================================
# CUSTOM CSS
# =========================================================
st.markdown("""
<style>

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background-color: #F5F7FA;
    }

    /* Hide default streamlit chrome we don't need */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* ---------- Hero Banner ---------- */
    .hero-banner {
        background: linear-gradient(135deg, #2563EB 0%, #1E40AF 100%);
        border-radius: 20px;
        padding: 48px 40px;
        margin-bottom: 32px;
        box-shadow: 0 10px 30px rgba(37, 99, 235, 0.25);
        text-align: center;
    }

    .hero-title {
        color: #FFFFFF;
        font-size: 42px;
        font-weight: 800;
        margin-bottom: 8px;
        letter-spacing: -0.5px;
    }

    .hero-subtitle {
        color: #DBEAFE;
        font-size: 20px;
        font-weight: 600;
        margin-bottom: 12px;
    }

    .hero-desc {
        color: #EFF6FF;
        font-size: 15px;
        font-weight: 400;
        max-width: 620px;
        margin: 0 auto;
        line-height: 1.6;
    }

    /* ---------- Section Headers ---------- */
    .section-header {
        font-size: 22px;
        font-weight: 700;
        color: #1E293B;
        margin: 28px 0 14px 0;
        padding-left: 12px;
        border-left: 5px solid #2563EB;
    }

    /* ---------- Dashboard Cards ---------- */
    .metric-card {
        background: #FFFFFF;
        border: 1px solid #E5E7EB;
        border-radius: 16px;
        padding: 22px 20px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        height: 100%;
    }

    .metric-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 24px rgba(37, 99, 235, 0.15);
        border-color: #2563EB;
    }

    .metric-icon {
        font-size: 30px;
        margin-bottom: 6px;
    }

    .metric-label {
        color: #64748B;
        font-size: 13px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 6px;
    }

    .metric-value {
        color: #1E293B;
        font-size: 26px;
        font-weight: 800;
    }

    /* ---------- Best Recommendation Card ---------- */
    .best-rec-card {
        background: linear-gradient(135deg, #FFFFFF 0%, #EFF6FF 100%);
        border: 2px solid #2563EB;
        border-radius: 18px;
        padding: 28px 30px;
        box-shadow: 0 8px 24px rgba(37, 99, 235, 0.12);
        margin-bottom: 20px;
    }

    .best-rec-title {
        font-size: 18px;
        font-weight: 700;
        color: #1E40AF;
        margin-bottom: 14px;
    }

    .best-rec-job-title {
        font-size: 24px;
        font-weight: 800;
        color: #1E293B;
        margin-bottom: 4px;
    }

    .best-rec-detail {
        font-size: 14px;
        color: #475569;
        margin-bottom: 4px;
    }

    .match-badge {
        display: inline-block;
        background: linear-gradient(135deg, #2563EB, #1E40AF);
        color: #FFFFFF;
        font-weight: 700;
        font-size: 15px;
        padding: 6px 18px;
        border-radius: 999px;
        margin-top: 10px;
    }

    /* ---------- Resume Preview Container ---------- */
    .preview-container {
        background: #FFFFFF;
        border: 1px solid #E5E7EB;
        border-radius: 16px;
        padding: 20px 22px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }

    /* ---------- Buttons ---------- */
    .stButton>button, .stDownloadButton>button {
        background: linear-gradient(135deg, #2563EB, #1E40AF);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 22px;
        font-weight: 600;
        transition: all 0.2s ease;
        box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
    }

    .stButton>button:hover, .stDownloadButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 18px rgba(37, 99, 235, 0.35);
        background: linear-gradient(135deg, #1E40AF, #2563EB);
    }

    /* File uploader */
    [data-testid="stFileUploaderDropzone"] {
        border-radius: 14px;
        border: 2px dashed #93C5FD;
        background: #F8FAFF;
    }

    /* Slider */
    .stSlider [data-baseweb="slider"] {
        color: #2563EB;
    }

    /* Dataframe wrapper */
    [data-testid="stDataFrame"] {
        border-radius: 14px;
        overflow: hidden;
        border: 1px solid #E5E7EB;
    }

    /* Footer */
    .footer-container {
        margin-top: 48px;
        padding: 28px 20px;
        text-align: center;
        background: #FFFFFF;
        border-top: 1px solid #E5E7EB;
        border-radius: 16px 16px 0 0;
    }

    .footer-title {
        font-size: 17px;
        font-weight: 700;
        color: #1E293B;
    }

    .footer-sub {
        font-size: 13px;
        color: #64748B;
        margin-top: 4px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1E293B 0%, #0F172A 100%);
    }

    [data-testid="stSidebar"] * {
        color: #E2E8F0 !important;
    }

    .sidebar-logo {
        text-align: center;
        padding: 10px 0 20px 0;
        border-bottom: 1px solid rgba(255,255,255,0.1);
        margin-bottom: 16px;
    }

    .sidebar-logo-title {
        font-size: 22px;
        font-weight: 800;
        color: #FFFFFF !important;
    }

    .sidebar-section-title {
        font-size: 13px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #93C5FD !important;
        margin: 18px 0 8px 0;
    }

    .sidebar-feature {
        font-size: 14px;
        padding: 6px 0;
        color: #E2E8F0 !important;
    }

</style>
""", unsafe_allow_html=True)



    

    
# =========================================================
# HERO BANNER
# =========================================================
st.markdown("""
<div class="hero-banner">
    <div class="hero-title">💼 SmartHire AI</div>
    <div class="hero-subtitle">Resume-to-Job Matching & Career Guidance Platform</div>
    <div class="hero-desc">
        Upload your resume and discover the best career opportunities using Machine Learning.
    </div>
</div>
""", unsafe_allow_html=True)

# -------------------------
# Upload Resume
# -------------------------
st.markdown('<div class="section-header">📤 Upload Resume</div>', unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Upload your Resume",
    type=["pdf", "docx", "txt"]
)

# -------------------------
# Process Resume
# -------------------------
if uploaded_file is not None:

    os.makedirs("temp", exist_ok=True)

    file_path = os.path.join("temp", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("✅ Resume Uploaded Successfully!")

    # -------------------------
    # Extract Text
    # -------------------------
    try:
        resume_text = extract_text(file_path)

    except Exception as e:
        st.error(f"Resume Parsing Error:\n\n{e}")
        st.stop()

    # -------------------------
    # Predict Category
    # -------------------------
    try:

        category = predict_category(resume_text)

    except Exception as e:

        st.error(f"Classifier Error:\n\n{e}")
        category = "Unknown"

    # -------------------------
    # Recommend Jobs
    # -------------------------
    try:

        recommended_jobs = recommend_jobs(resume_text)

        # -----------------------------
        # Filter + Search (same row)
        # -----------------------------
        st.markdown('<div class="section-header">🎛️ Filter & Search</div>', unsafe_allow_html=True)

        filt_col1, filt_col2 = st.columns(2)

        with filt_col1:
            min_score = st.slider(
                "🎯 Minimum Match Score (%)",
                min_value=0,
                max_value=100,
                value=40,
                step=5
            )

        recommended_jobs = recommended_jobs[
            recommended_jobs["Match Score"] >= min_score
        ]

        with filt_col2:
            search_job = st.text_input(
                "🔍 Search Job Title",
                placeholder="Example: Python, Data, Engineer..."
            )

        if search_job:
            recommended_jobs = recommended_jobs[
                recommended_jobs["title"]
                .str.contains(search_job, case=False, na=False)
            ]

        # Dashboard Metrics
        jobs_found = len(recommended_jobs)
        if jobs_found > 0:
            highest_match = recommended_jobs["Match Score"].max()
            average_match = recommended_jobs["Match Score"].mean()
        else:
            highest_match = 0
            average_match = 0

        # -----------------------------
        # Dashboard Cards
        # -----------------------------
        st.markdown('<div class="section-header">📊 Resume Analysis Dashboard</div>', unsafe_allow_html=True)

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">🎯</div>
                <div class="metric-label">Resume Category</div>
                <div class="metric-value" style="font-size:18px;">{category}</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">⭐</div>
                <div class="metric-label">Highest Match</div>
                <div class="metric-value">{highest_match:.2f}%</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">📈</div>
                <div class="metric-label">Average Match</div>
                <div class="metric-value">{average_match:.2f}%</div>
            </div>
            """, unsafe_allow_html=True)

        with col4:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">💼</div>
                <div class="metric-label">Jobs Found</div>
                <div class="metric-value">{jobs_found}</div>
            </div>
            """, unsafe_allow_html=True)

        # -----------------------------
        # Best Recommendation Card
        # -----------------------------
        st.markdown('<div class="section-header">🏆 Best Recommendation</div>', unsafe_allow_html=True)

        if jobs_found > 0:
            best_job = recommended_jobs.sort_values("Match Score", ascending=False).iloc[0]

            def _get(row, *keys, default="N/A"):
                for k in keys:
                    if k in row and row[k] not in (None, ""):
                        return row[k]
                return default

            job_title = _get(best_job, "title", "Title")
            company = _get(best_job, "company", "Company")
            location = _get(best_job, "location", "Location")
            salary = _get(best_job, "salary", "Salary")
            experience = _get(best_job, "experience", "Experience")
            best_score = best_job["Match Score"]

            st.markdown(f"""
            <div class="best-rec-card">
                <div class="best-rec-title">🏆 Best Recommendation</div>
                <div class="best-rec-job-title">{job_title}</div>
                <div class="best-rec-detail">🏢 Company: {company}</div>
                <div class="best-rec-detail">📍 Location: {location}</div>
                <div class="best-rec-detail">💰 Salary: {salary}</div>
                <div class="best-rec-detail">🧑‍💻 Experience: {experience}</div>
                <div class="match-badge">✅ {best_score:.2f}% Match</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.warning("No jobs found for the selected match score.")

        # -----------------------------
        # Recommendation Table
        # -----------------------------
        st.markdown('<div class="section-header">💼 Top Job Recommendations</div>', unsafe_allow_html=True)

        if jobs_found == 0:
            st.warning("No jobs found for the selected match score.")
        else:
            st.dataframe(
                recommended_jobs.style.format({
                    "Match Score": "{:.2f}%"
                }),
                use_container_width=True,
                hide_index=True
            )
            st.write("")
            csv = recommended_jobs.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="📥 Download Recommended Jobs (CSV)",
                data=csv,
                file_name="recommended_jobs.csv",
                mime="text/csv"
            )

    except Exception as e:

        st.error(f"Recommendation Error:\n\n{e}")

    # -------------------------
    # Resume Preview
    # -------------------------
    st.markdown('<div class="section-header">📄 Resume Preview</div>', unsafe_allow_html=True)

    st.markdown('<div class="preview-container">', unsafe_allow_html=True)
    st.text_area(
        "Extracted Resume Text",
        resume_text,
        height=300
    )
    st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# FOOTER
# =========================================================
st.markdown("""
<div class="footer-container">
    <div class="footer-title">💼 SmartHire AI</div>
    <div class="footer-sub">Machine Learning Resume-to-Job Matching System</div>
    <div class="footer-sub">Developed by crew</div>
</div>
""", unsafe_allow_html=True)