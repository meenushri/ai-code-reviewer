import streamlit as st
import os
from dotenv import load_dotenv
from reviewer import review_code, get_code_stats

load_dotenv()

st.set_page_config(
    page_title="AI Code Reviewer",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
    .main-header {
        font-size: 2.8rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(90deg, #00d2ff, #7b2ff7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        text-align: center;
        color: #888;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .review-box {
        background: #1e1e2e;
        color: #cdd6f4;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #7b2ff7;
        font-family: monospace;
        white-space: pre-wrap;
        font-size: 0.9rem;
        line-height: 1.6;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-header">🤖 AI Code Reviewer</p>',
            unsafe_allow_html=True)
st.markdown('<p class="subtitle">Paste your code → AI reviews bugs, security & performance instantly</p>',
            unsafe_allow_html=True)

# ── SIDEBAR ──────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")

    api_key = st.text_input(
        "🔑 Gemini API Key",
        type="password",
        value=os.getenv("GOOGLE_API_KEY", ""),
        help="Get free key at aistudio.google.com"
    )

    st.divider()

    language = st.selectbox(
        "💻 Programming Language",
        ["Python", "JavaScript", "Java",
         "C++", "C", "TypeScript",
         "HTML/CSS", "SQL", "Other"]
    )

    st.divider()

    review_type = st.radio(
        "🔍 Review Type",
        options=[
            ("🔍 Full Review", "full"),
            ("🐛 Bug Detection", "bugs"),
            ("💡 Improvements", "improvements"),
            ("🔐 Security Check", "security"),
            ("⚡ Performance", "performance")
        ],
        format_func=lambda x: x[0]
    )

    st.divider()

    if st.button("📝 Load Sample Buggy Code",
                 use_container_width=True):
        st.session_state.sample_code = """\
def divide_numbers(a, b):
    result = a / b
    return result

numbers = [1, 2, 3, 4, 5]
print(numbers[10])

password = "admin123"
query = "SELECT * FROM users WHERE password = " + password
print(divide_numbers(10, 0))
"""

# ── MAIN LAYOUT ──────────────────────────────────────────
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.header("📝 Your Code")

    default_code = st.session_state.get('sample_code', '')

    code_input = st.text_area(
        "Paste your code here",
        value=default_code,
        height=400,
        placeholder="# Paste your code here...",
        label_visibility="collapsed"
    )

    if code_input.strip():
        stats = get_code_stats(code_input)
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Lines", stats['total_lines'])
        c2.metric("Code Lines", stats['code_lines'])
        c3.metric("Comments",   stats['comment_lines'])
        c4.metric("Characters", stats['characters'])

    review_labels = {
        "full":         "🔍 Start Full Review",
        "bugs":         "🐛 Find Bugs",
        "improvements": "💡 Suggest Improvements",
        "security":     "🔐 Check Security",
        "performance":  "⚡ Analyze Performance"
    }

    selected_type  = review_type[1]
    button_label   = review_labels.get(selected_type, "🔍 Review Code")

    if st.button(button_label, type="primary",
                 use_container_width=True):
        if not code_input.strip():
            st.error("⚠️ Please paste some code first!")
        elif not api_key:
            st.error("⚠️ Please enter your Gemini API key!")
        else:
            with st.spinner("🤖 AI is reviewing your code..."):
                result = review_code(
                    code=code_input,
                    language=language,
                    review_type=selected_type,
                    api_key=api_key
                )
                st.session_state.review_result = result

with col2:
    st.header("🤖 AI Review Results")

    if "review_result" in st.session_state:
        st.markdown(
            f'<div class="review-box">'
            f'{st.session_state.review_result}'
            f'</div>',
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        st.download_button(
            label="📥 Download Review Report",
            data=st.session_state.review_result,
            file_name="code_review_report.txt",
            mime="text/plain",
            use_container_width=True
        )

        if st.button("🗑️ Clear Results",
                     use_container_width=True):
            del st.session_state.review_result
            st.rerun()
    else:
        st.markdown("""
        <div style="
            text-align: center;
            padding: 4rem 2rem;
            color: #888;
            border: 2px dashed #444;
            border-radius: 12px;
            margin-top: 1rem;">
            <h2>🤖</h2>
            <h3>Ready to Review!</h3>
            <p>1️⃣ Paste your code on the left<br>
               2️⃣ Select review type in sidebar<br>
               3️⃣ Click the Review button!</p>
        </div>
        """, unsafe_allow_html=True)

# ── FOOTER ───────────────────────────────────────────────
st.divider()
st.markdown("""
<div style="text-align:center; color:#666; font-size:0.85rem;">
    Built with ❤️ using Python + Streamlit + Google Gemini AI
</div>
""", unsafe_allow_html=True)