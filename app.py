import streamlit as st
from utils.predictor import predict_news
from utils.charts import (
    create_probability_chart,
    create_confidence_gauge
)
from datetime import datetime
import streamlit.components.v1 as components

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="AI Fake News Detector",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------------
# LOAD CSS
# -------------------------------------------------------

def load_css():
    with open("assets/style.css") as css:
        st.markdown(
            f"<style>{css.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# -------------------------------------------------------
# SESSION STATE
# -------------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []


# -------------------------------------------------------
# SIDEBAR
# -------------------------------------------------------

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown("""
    <div class="sidebar-logo">
        🤖
    </div>

    <h2 style="text-align:center;margin-top:5px;">
        AI Fake News Detector
    </h2>

    <p style="text-align:center;color:gray;">
        Machine Learning Dashboard
    </p>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("📊 Model Performance")

    st.metric(
        "Accuracy",
        "99.53%"
    )

    st.metric(
        "Dataset",
        "44,898"
    )

    st.metric(
        "TF-IDF Features",
        "5,000"
    )

    st.metric(
        "Model",
        "Linear SVM"
    )

    st.markdown("---")

    st.subheader("🛠 Technology")

    st.write("• Python")
    st.write("• Scikit-learn")
    st.write("• Streamlit")
    st.write("• NLTK")
    st.write("• Plotly")

    st.markdown("---")

    if st.button("🗑 Clear Prediction History", use_container_width=True):
        st.session_state.history = []
        st.rerun()

# -------------------------------------------------------
# HEADER
# -------------------------------------------------------

st.markdown("""
<div class="hero">

<div class="hero-left">

<h1>📰 AI Fake News Detector</h1>

<p>
Detect misinformation using the power of
<b>Machine Learning</b>.
</p>

<div class="badge-row">

<span class="badge">🤖 ML Powered</span>

<span class="badge">🧠 NLP Technology</span>

<span class="badge">⚡ Instant Results</span>

</div>

</div>

</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------
# INTRODUCTION CARD
# -------------------------------------------------------

left, right = st.columns([2,1])
with left:

    with st.container(border=True):

        st.markdown("""
        <h2 style="text-align:center;color:#1E293B;">
        📝 Analyze News Article
        </h2>

        <p style="text-align:center;color:#64748B;font-size:17px;">
        Paste a complete news article below and our AI model will
        determine whether it is <b>Fake</b> or <b>Real</b>.
        </p>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        news_text = st.text_area(
            "",
            height=330,
            placeholder="""
📰 Paste your news article here...

Example:

The government announced...
            """
        )

        st.markdown(
            f"<p style='text-align:right;color:#64748B;'>Characters: {len(news_text)}</p>",
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        left_space, center_button, right_space = st.columns([1.2, 2, 1.2])

        with center_button:

            predict_btn = st.button(
                "🔍 Analyze News",
                type="primary",
                use_container_width=True
            )
        
with right:

        st.markdown("""
    <div class="overview-card">

    <h2>📊 Project Overview</h2>

    <div class="overview-box">
        <h4>🎯 Accuracy</h4>
        <h1>99.53%</h1>
    </div>

    <div class="overview-box">
        <h4>🧠 Model</h4>
        <h1>Linear SVM</h1>
    </div>

    <div class="overview-box">
        <h4>📚 Dataset</h4>
        <h1>44,898</h1>
    </div>

    <div class="overview-box">
        <h4>⚡ TF-IDF Features</h4>
        <h1>5,000</h1>
    </div>

    </div>
    """, unsafe_allow_html=True)


# -------------------------------------------------------
# NEWS INPUT
# -------------------------------------------------------
st.metric("Dataset", "44,898")




# -------------------------------------------------------
# PREDICTION
# -------------------------------------------------------

if predict_btn:

    if news_text.strip() == "":
        st.warning("⚠️ Please enter a news article.")

    else:

        with st.spinner("Analyzing news article..."):

            label, confidence = predict_news(news_text)

            st.session_state.history.append(
                {
                    "Time": datetime.now().strftime("%H:%M:%S"),
                    "Prediction": label,
                    "Confidence": round(confidence, 2)
                }
            )

        st.markdown('<div class="result-card">', unsafe_allow_html=True)


        if label == "Real News":
                result_box = '<div class="real-news">✅ VERIFIED AS REAL NEWS</div>'
        else:
                result_box = '<div class="fake-news">❌ DETECTED AS FAKE NEWS</div>'


        st.markdown(f"""
        <div class="result-card">

        <div class="result-title">
            Prediction Result
        </div>

        {result_box}

        <div class="result-grid">

        <div class="result-item">
        <h4>Confidence</h4>
        <p>{confidence:.2f}%</p>
        </div>

        <div class="result-item">
        <h4>Model</h4>
        <p>Linear SVM</p>   
        </div>

        <div class="result-item">
        <h4>Dataset</h4>
        <p>44,898</p>
        </div>

        <div class="result-item">
        <h4>TF-IDF</h4>
        <p>5000</p>
        </div>

        </div>

        </div>
            """, unsafe_allow_html=True)
        # Confidence Level
        if confidence >= 98:
            level = "🟢 Very High"
        elif confidence >= 90:
            level = "🟡 High"
        elif confidence >= 75:
            level = "🟠 Medium"
        else:
            level = "🔴 Low"

        st.markdown(
            f"""
<div class="info-box">

### 📊 Prediction Summary

**Confidence:** {confidence:.2f}%

**Confidence Level:** {level}

**Model Used:** Linear SVM

</div>
""",
            unsafe_allow_html=True
        )

        st.markdown("</div>", unsafe_allow_html=True)

        # Charts
        chart_col1, chart_col2 = st.columns(2, gap="large")

        with chart_col1:

            st.markdown("""
            <div class="chart-card">
            <div class="chart-title">📊 Prediction Probability</div>
            </div>
                """, unsafe_allow_html=True)

            st.plotly_chart(
            create_probability_chart(confidence),
            use_container_width=True,
            key="probability_chart"
            )

        with chart_col2:

             st.markdown("""
            <div class="chart-card">
             <div class="chart-title">🎯 Confidence Gauge</div>
            </div>
            """, unsafe_allow_html=True)

             st.plotly_chart(
             create_confidence_gauge(confidence),
             use_container_width=True,
             key="confidence_gauge"
             )

components.html(
    """
    <script>
        setTimeout(function() {
            const cards = window.parent.document.querySelectorAll('.result-card');
            if (cards.length > 0) {
                cards[0].scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        }, 300);
    </script>
    """,
    height=0,
)
# -------------------------------------------------------
# PREDICTION HISTORY
# -------------------------------------------------------

import pandas as pd

if st.session_state.history:

    st.markdown("## 📜 Prediction History")

    history_df = pd.DataFrame(st.session_state.history[::-1])

    # Dashboard Statistics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Predictions", len(history_df))

    with col2:
        real_count = (history_df["Prediction"] == "Real News").sum()
        st.metric("✅ Real News", real_count)

    with col3:
        fake_count = (history_df["Prediction"] == "Fake News").sum()
        st.metric("❌ Fake News", fake_count)

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

    csv = history_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download Prediction History",
        csv,
        file_name="prediction_history.csv",
        mime="text/csv",
        use_container_width=True
    )

# -------------------------------------------------------
# FOOTER
# -------------------------------------------------------

st.markdown("---")

st.markdown(
    '<div class="footer">Built with ❤️ using Streamlit | Fake News Detection Project</div>',
    unsafe_allow_html=True
)