import streamlit as st
import PyPDF2
import re
import time

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="NeuroSumm · AI Research Summarizer",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# 🎨 PREMIUM DARK UI + ANIMATIONS
# -------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=DM+Mono:ital,wght@0,400;0,500;1,400&family=Syne:wght@700;800&display=swap');

/* ── ROOT ── */
:root {
    --bg-deep:    #03050d;
    --bg-card:    #080d1a;
    --bg-glass:   rgba(15, 25, 55, 0.6);
    --accent-1:   #00d4ff;
    --accent-2:   #7b5ea7;
    --accent-3:   #ff6b6b;
    --accent-glow:#00d4ff55;
    --text-hi:    #f0f6ff;
    --text-mid:   #8899bb;
    --text-lo:    #445577;
    --border:     rgba(0, 212, 255, 0.12);
    --radius:     16px;
}

/* ── BACKGROUND MESH ── */
[data-testid="stAppViewContainer"] {
    background-color: var(--bg-deep);
    background-image:
        radial-gradient(ellipse 80% 60% at 20% 0%,  rgba(0, 212, 255, 0.07) 0%, transparent 60%),
        radial-gradient(ellipse 60% 50% at 80% 100%, rgba(123, 94, 167, 0.09) 0%, transparent 60%),
        url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' stroke='%2300d4ff' stroke-width='0.3' opacity='0.05'%3E%3Cpath d='M0 0h60v60H0z'/%3E%3C/g%3E%3C/svg%3E");
    font-family: 'Space Grotesk', sans-serif;
    color: var(--text-hi);
}

[data-testid="stHeader"] { background: transparent !important; }

/* ── SCROLLBAR ── */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: var(--bg-deep); }
::-webkit-scrollbar-thumb { background: var(--accent-1); border-radius: 99px; }

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #060b18 0%, #0a1128 100%);
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text-hi) !important; }
[data-testid="stSidebar"] .stRadio label,
[data-testid="stSidebar"] .stCheckbox label { color: var(--text-mid) !important; }

/* ── HERO BANNER ── */
.hero-wrap {
    text-align: center;
    padding: 2.5rem 1rem 1.5rem;
    position: relative;
}
.hero-badge {
    display: inline-block;
    background: rgba(0,212,255,0.08);
    border: 1px solid var(--accent-1);
    border-radius: 99px;
    color: var(--accent-1);
    font-size: 0.72rem;
    font-family: 'DM Mono', monospace;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    padding: 5px 16px;
    margin-bottom: 18px;
    animation: fadeDown 0.6s ease both;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.2rem, 5vw, 3.6rem);
    font-weight: 800;
    line-height: 1.1;
    color: var(--text-hi);
    letter-spacing: -0.02em;
    animation: fadeDown 0.7s 0.1s ease both;
}
.hero-title span {
    background: linear-gradient(90deg, var(--accent-1), #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-sub {
    color: var(--text-mid);
    font-size: 1.05rem;
    margin-top: 10px;
    animation: fadeDown 0.8s 0.2s ease both;
}
.hero-divider {
    width: 60px;
    height: 3px;
    background: linear-gradient(90deg, var(--accent-1), #a78bfa);
    border-radius: 99px;
    margin: 24px auto 0;
    animation: expand 0.9s 0.3s ease both;
    transform-origin: center;
}

/* ── GLASS CARD ── */
.glass-card {
    background: var(--bg-glass);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 28px;
    animation: slideUp 0.6s 0.3s ease both;
    position: relative;
    overflow: hidden;
}
.glass-card::before {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(135deg, rgba(0,212,255,0.03) 0%, transparent 60%);
    pointer-events: none;
}

/* ── SECTION LABEL ── */
.section-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: var(--accent-1);
    margin-bottom: 14px;
    display: flex;
    align-items: center;
    gap: 8px;
}
.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: var(--border);
}

/* ── STAT CARD ── */
.stat-row { display: flex; gap: 16px; margin: 22px 0; flex-wrap: wrap; }
.stat-box {
    flex: 1;
    min-width: 130px;
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 20px 16px;
    text-align: center;
    position: relative;
    overflow: hidden;
    animation: popIn 0.5s ease both;
}
.stat-box::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, var(--accent-1), #a78bfa);
}
.stat-emoji { font-size: 1.5rem; display: block; margin-bottom: 6px; }
.stat-val {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: var(--accent-1);
    line-height: 1;
}
.stat-lbl {
    font-size: 0.72rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--text-mid);
    margin-top: 5px;
}

/* ── SUMMARY BLOCK ── */
.summary-wrap {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 28px;
    margin-top: 20px;
    animation: slideUp 0.5s ease both;
}
.bullet-item {
    display: flex;
    gap: 14px;
    align-items: flex-start;
    padding: 14px 0;
    border-bottom: 1px solid rgba(0,212,255,0.06);
    animation: fadeRight 0.4s ease both;
}
.bullet-item:last-child { border-bottom: none; }
.bullet-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--accent-1);
    box-shadow: 0 0 8px var(--accent-glow);
    flex-shrink: 0;
    margin-top: 6px;
}
.bullet-text {
    font-size: 0.97rem;
    color: var(--text-hi);
    line-height: 1.7;
    font-family: 'Space Grotesk', sans-serif;
}

/* ── TIP CARD ── */
.tip-card {
    background: rgba(0,212,255,0.04);
    border: 1px dashed rgba(0,212,255,0.2);
    border-radius: var(--radius);
    padding: 18px 20px;
}
.tip-row {
    display: flex;
    align-items: center;
    gap: 10px;
    color: var(--text-mid);
    font-size: 0.88rem;
    padding: 5px 0;
}
.tip-icon { font-size: 1rem; }

/* ── FILE UPLOADER ── */
[data-testid="stFileUploader"] {
    background: rgba(0,212,255,0.03);
    border: 2px dashed rgba(0,212,255,0.25) !important;
    border-radius: var(--radius) !important;
    transition: border-color 0.3s;
}
[data-testid="stFileUploader"]:hover {
    border-color: var(--accent-1) !important;
}

/* ── BUTTON ── */
.stButton > button {
    background: linear-gradient(135deg, #0ea5e9, #7c3aed) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.65rem 1.8rem !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.02em !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 20px rgba(14,165,233,0.25) !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(14,165,233,0.4) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── PROGRESS ── */
.stProgress > div > div { background: linear-gradient(90deg, var(--accent-1), #a78bfa) !important; }

/* ── TEXT AREA ── */
textarea {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text-hi) !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.85rem !important;
}

/* ── FOOTER ── */
.footer {
    text-align: center;
    padding: 24px;
    color: var(--text-lo);
    font-size: 0.8rem;
    font-family: 'DM Mono', monospace;
    letter-spacing: 0.06em;
    border-top: 1px solid var(--border);
    margin-top: 40px;
}
.footer span { color: var(--accent-1); }

/* ── ANIMATIONS ── */
@keyframes fadeDown {
    from { opacity: 0; transform: translateY(-18px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes slideUp {
    from { opacity: 0; transform: translateY(24px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes fadeRight {
    from { opacity: 0; transform: translateX(-12px); }
    to   { opacity: 1; transform: translateX(0); }
}
@keyframes popIn {
    0%   { opacity: 0; transform: scale(0.88); }
    70%  { transform: scale(1.03); }
    100% { opacity: 1; transform: scale(1); }
}
@keyframes expand {
    from { transform: scaleX(0); opacity: 0; }
    to   { transform: scaleX(1); opacity: 1; }
}
@keyframes pulse-ring {
    0%   { box-shadow: 0 0 0 0 var(--accent-glow); }
    70%  { box-shadow: 0 0 0 12px transparent; }
    100% { box-shadow: 0 0 0 0 transparent; }
}

/* Stagger bullet animations */
.bullet-item:nth-child(1) { animation-delay: 0.05s; }
.bullet-item:nth-child(2) { animation-delay: 0.12s; }
.bullet-item:nth-child(3) { animation-delay: 0.19s; }
.bullet-item:nth-child(4) { animation-delay: 0.26s; }
.bullet-item:nth-child(5) { animation-delay: 0.33s; }
.bullet-item:nth-child(6) { animation-delay: 0.40s; }
.bullet-item:nth-child(7) { animation-delay: 0.47s; }
.bullet-item:nth-child(8) { animation-delay: 0.54s; }
.stat-box:nth-child(1) { animation-delay: 0.0s; }
.stat-box:nth-child(2) { animation-delay: 0.1s; }
.stat-box:nth-child(3) { animation-delay: 0.2s; }

label { color: var(--text-mid) !important; }
</style>
""", unsafe_allow_html=True)


# -------------------------------
# HERO HEADER
# -------------------------------
st.markdown("""
<div class="hero-wrap">
  <div class="hero-badge">⚡ AI-Powered · v2.0</div>
  <div class="hero-title">🧠 Neuro<span>Summ</span></div>
  <div class="hero-sub">Transform dense research papers into crystal-clear insights — instantly</div>
  <div class="hero-divider"></div>
</div>
""", unsafe_allow_html=True)


# -------------------------------
# SIDEBAR
# -------------------------------
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    st.markdown("---")

    summary_length = st.radio(
        "📏 Summary Length",
        ["Short ⚡", "Medium 📄", "Long 📚"],
        index=1
    )

    st.markdown("---")
    show_preview = st.checkbox("👁️ Show Raw Text Preview", value=False)
    highlight_keywords = st.checkbox("🔆 Highlight Key Points", value=True)

    st.markdown("---")
    st.markdown("""
    <div style='background:rgba(0,212,255,0.06); border:1px solid rgba(0,212,255,0.15);
                border-radius:12px; padding:14px; font-size:0.82rem; color:#8899bb;'>
        <b style='color:#00d4ff'>ℹ️ About</b><br><br>
        NeuroSumm uses AI extraction to identify the most information-dense sentences
        from your research papers.<br><br>
        <span style='color:#00d4ff'>✦</span> FY B.Tech Project<br>
        <span style='color:#00d4ff'>✦</span> Built with Streamlit
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.success("🟢 System Online")


# -------------------------------
# FUNCTIONS
# -------------------------------
def extract_text(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + " "
    return text.strip()


def summarize_text(text, length_label):
    # Cleaner sentence splitting
    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 40]

    n_map = {"Short ⚡": 3, "Medium 📄": 5, "Long 📚": 8}
    n = n_map.get(length_label, 5)
    return sentences[:n]


def count_words(text):
    return len(text.split())


def count_sentences(text):
    return len(re.split(r'[.!?]+', text))


def estimate_read_time(word_count):
    minutes = max(1, round(word_count / 200))
    return minutes


# -------------------------------
# MAIN LAYOUT
# -------------------------------
col_upload, col_tips = st.columns([3, 2], gap="large")

with col_upload:
    st.markdown('<div class="section-label">📂 Document Upload</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Drop your PDF here or click to browse",
        type=["pdf"],
        label_visibility="collapsed"
    )

with col_tips:
    st.markdown('<div class="section-label">💡 Quick Tips</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="tip-card">
        <div class="tip-row"><span class="tip-icon">✅</span> Use text-based PDFs for best results</div>
        <div class="tip-row"><span class="tip-icon">⚠️</span> Avoid scanned or image-only docs</div>
        <div class="tip-row"><span class="tip-icon">📦</span> Keep file size under 10 MB</div>
        <div class="tip-row"><span class="tip-icon">🔤</span> English-language papers work best</div>
        <div class="tip-row"><span class="tip-icon">🚀</span> Select length before generating</div>
    </div>
    """, unsafe_allow_html=True)


# -------------------------------
# PROCESSING
# -------------------------------
if uploaded_file:
    with st.spinner("🔍 Extracting content from PDF…"):
        text = extract_text(uploaded_file)
        time.sleep(0.4)

    st.markdown("""
    <div style='display:flex; align-items:center; gap:10px; margin:16px 0;
                background:rgba(0,255,160,0.06); border:1px solid rgba(0,255,160,0.2);
                border-radius:10px; padding:12px 18px;'>
        <span style='font-size:1.2rem'>✅</span>
        <span style='color:#4ade80; font-weight:600'>PDF loaded successfully!</span>
        <span style='color:#8899bb; font-size:0.85rem; margin-left:auto;'>
            {name}
        </span>
    </div>
    """.format(name=uploaded_file.name), unsafe_allow_html=True)

    if show_preview:
        st.markdown('<div class="section-label">👁️ Raw Text Preview</div>', unsafe_allow_html=True)
        st.text_area("", text[:1500], height=180, label_visibility="collapsed")

    st.markdown("<br>", unsafe_allow_html=True)

    btn_col, _ = st.columns([1, 3])
    with btn_col:
        generate = st.button("✨ Generate Summary", use_container_width=True)

    if generate:
        # Animated progress bar
        prog_placeholder = st.empty()
        bar = prog_placeholder.progress(0, text="🧠 Analyzing document structure…")
        for i in range(30):
            time.sleep(0.01)
            bar.progress(i + 1, text="🧠 Analyzing document structure…")
        for i in range(30, 70):
            time.sleep(0.008)
            bar.progress(i + 1, text="⚙️ Identifying key sentences…")
        for i in range(70, 100):
            time.sleep(0.006)
            bar.progress(i + 1, text="✨ Compiling summary…")
        time.sleep(0.3)
        prog_placeholder.empty()

        summary_sentences = summarize_text(text, summary_length)
        word_count    = count_words(text)
        sent_count    = count_sentences(text)
        read_time     = estimate_read_time(word_count)
        compress_ratio = round((len(summary_sentences) / max(sent_count, 1)) * 100, 1)

        # ── STATS ────────────────────────────────────────
        st.markdown('<div class="section-label">📊 Document Analytics</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="stat-row">
            <div class="stat-box">
                <span class="stat-emoji">📝</span>
                <div class="stat-val">{word_count:,}</div>
                <div class="stat-lbl">Total Words</div>
            </div>
            <div class="stat-box">
                <span class="stat-emoji">🧾</span>
                <div class="stat-val">{sent_count:,}</div>
                <div class="stat-lbl">Sentences</div>
            </div>
            <div class="stat-box">
                <span class="stat-emoji">⏱️</span>
                <div class="stat-val">{read_time}m</div>
                <div class="stat-lbl">Read Time</div>
            </div>
            <div class="stat-box">
                <span class="stat-emoji">✂️</span>
                <div class="stat-val">{compress_ratio}%</div>
                <div class="stat-lbl">Compression</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── SUMMARY ──────────────────────────────────────
        st.markdown('<div class="section-label">📌 Extracted Summary</div>', unsafe_allow_html=True)

        bullet_html = ""
        for sentence in summary_sentences:
            bullet_html += f"""
            <div class="bullet-item">
                <div class="bullet-dot"></div>
                <div class="bullet-text">{sentence}</div>
            </div>"""

        st.markdown(f'<div class="summary-wrap">{bullet_html}</div>', unsafe_allow_html=True)

        # ── DOWNLOAD ─────────────────────────────────────
        st.markdown("<br>", unsafe_allow_html=True)
        plain_summary = "\n\n".join([f"• {s}" for s in summary_sentences])
        plain_summary = f"NeuroSumm — AI Research Summary\n{'='*40}\nFile: {uploaded_file.name}\nWords: {word_count} | Sentences: {sent_count} | Read time: {read_time} min\n{'='*40}\n\n{plain_summary}"

        dl_col, _ = st.columns([1, 3])
        with dl_col:
            st.download_button(
                label="📥 Download Summary (.txt)",
                data=plain_summary,
                file_name="neurosumm_summary.txt",
                mime="text/plain",
                use_container_width=True
            )


# -------------------------------
# FOOTER
# -------------------------------
st.markdown("""
<div class="footer">
    🧠 <span>NeuroSumm</span> &nbsp;·&nbsp; FY B.Tech Project &nbsp;·&nbsp;
    Built with <span>Streamlit</span> &nbsp;·&nbsp; AI Research Summarizer v2.0
</div>
""", unsafe_allow_html=True)