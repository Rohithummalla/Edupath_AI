
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

from src.recommender import recommend_courses
from src.roadmap import build_roadmap
from src.i18n import TEXT

# ==========================================================
# PAGE CONFIG
# ==========================================================
st.set_page_config(
    page_title="EduPath AI | Career Intelligence",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================================================
# THEME
# ==========================================================
with st.sidebar:
    st.markdown("""
    <div style="padding:10px 0 18px">
        <div style="font-size:26px;font-weight:800;color:white">
            🎓 EduPath <span style="color:#a5b4fc">AI</span>
        </div>
        <div style="font-size:11px;letter-spacing:2px;color:#c7d2fe">
            CAREER INTELLIGENCE
        </div>
    </div>
    """, unsafe_allow_html=True)

    dark_mode = st.toggle("🌙 Dark mode", value=False)

if dark_mode:
    BG = "#0b1220"
    PANEL = "#111c2e"
    TEXT_COLOR = "#e8eefb"
    MUTED = "#9aa9c2"
    BORDER = "#263650"
    PLOT_TEMPLATE = "plotly_dark"
else:
    BG = "#f5f7fc"
    PANEL = "#ffffff"
    TEXT_COLOR = "#172033"
    MUTED = "#66748b"
    BORDER = "#e6ebf4"
    PLOT_TEMPLATE = "plotly_white"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html,body,[class*="css"] {{
    font-family:Inter,sans-serif;
}}

.stApp {{
    background:{BG};
    color:{TEXT_COLOR};
}}

.block-container {{
    max-width:1600px;
    padding-top:1.4rem;
    padding-bottom:3rem;
}}

[data-testid="stSidebar"] {{
    background:linear-gradient(180deg,#111827,#25235a);
}}

[data-testid="stSidebar"] * {{
    color:white;
}}

[data-testid="stSidebar"] [data-baseweb="select"] *,
[data-testid="stSidebar"] input {{
    color:#172033 !important;
}}

.hero {{
    background:linear-gradient(110deg,#4338ca,#6366f1,#0891b2);
    border-radius:22px;
    padding:30px;
    margin-bottom:22px;
    color:white;
    box-shadow:0 15px 40px rgba(79,70,229,.18);
    position:relative;
    overflow:hidden;
}}

.hero h1 {{
    color:white !important;
    font-size:clamp(28px,3vw,42px);
    font-weight:800;
}}

.hero p {{
    color:#e0e7ff !important;
}}

.hero:after {{
    content:"✦";
    position:absolute;
    right:25px;
    top:-30px;
    font-size:160px;
    color:rgba(255,255,255,.08);
}}

div[data-testid="stMetric"] {{
    background:{PANEL};
    border:1px solid {BORDER};
    border-radius:16px;
    padding:18px;
    box-shadow:0 5px 18px rgba(15,23,42,.04);
    transition:transform .2s ease, box-shadow .2s ease;
}}

div[data-testid="stMetric"]:hover {{
    transform:translateY(-4px);
    box-shadow:0 12px 26px rgba(79,70,229,.12);
}}

div[data-testid="stMetricLabel"] {{
    color:{MUTED};
    font-weight:700;
}}

div[data-testid="stMetricValue"] {{
    color:{TEXT_COLOR};
    font-weight:800;
}}

div[data-testid="stPlotlyChart"] {{
    background:{PANEL};
    border:1px solid {BORDER};
    border-radius:16px;
    padding:8px;
}}

div[data-testid="stDataFrame"] {{
    border:1px solid {BORDER};
    border-radius:14px;
}}

div.stButton>button,
div[data-testid="stDownloadButton"] button {{
    background:linear-gradient(100deg,#5b5ce2,#2563eb);
    color:white;
    border:0;
    border-radius:11px;
    font-weight:700;
    transition:all .2s ease;
}}

div.stButton>button:hover,
div[data-testid="stDownloadButton"] button:hover {{
    transform:translateY(-2px);
    color:white;
    box-shadow:0 8px 20px rgba(79,70,229,.25);
}}

.section-label {{
    color:#6366f1;
    font-size:12px;
    font-weight:800;
    letter-spacing:2px;
    text-transform:uppercase;
}}

hr {{
    border-color:{BORDER};
}}
</style>
""", unsafe_allow_html=True)

# ==========================================================
# LOAD DATA
# ==========================================================
@st.cache_data
def load_courses():
    df = pd.read_csv("data/courses.csv")

    for col in ["estimated_fee", "suggested_min_marks"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


@st.cache_data
def load_students():
    path = Path("data/student_samples.csv")

    if path.exists():
        return pd.read_csv(path)

    return pd.DataFrame()


courses = load_courses()
students = load_students()

# ==========================================================
# SIDEBAR PROFILE
# ==========================================================
with st.sidebar:

    st.divider()

    language = st.selectbox(
        "Language / భాష",
        ["English", "తెలుగు"]
    )

    T = TEXT["te"] if language == "తెలుగు" else TEXT["en"]

    st.markdown("### 👤 Student Profile")

    education = st.selectbox(
        T["education"],
        ["After 10th", "After Intermediate"]
    )

    stream = st.selectbox(
        T["stream"],
        ["Any", "MPC", "BiPC", "CEC", "HEC",
         "Vocational", "Not sure"]
    )

    marks = st.slider(T["marks"], 0, 100, 75)

    interests = st.multiselect(
        T["interests"],
        [
            "Technology", "Healthcare", "Business",
            "Arts", "Agriculture", "Design",
            "Government jobs", "Hands-on work"
        ]
    )

    budget = st.number_input(
        T["budget"],
        min_value=0,
        value=50000,
        step=5000
    )

    state = st.selectbox(
        T["state"],
        ["Telangana", "Andhra Pradesh", "Either"]
    )

    profile = {
        "education_level": education,
        "stream": stream,
        "marks": marks,
        "interests": interests,
        "budget": budget,
        "state": state,
    }

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Recommendations",
            "Compare Courses",
            "Career Roadmap",
            "Analytics"
        ]
    )

# ==========================================================
# HERO
# ==========================================================
st.markdown(f"""
<div class="hero">
    <div style="letter-spacing:2px;font-size:12px;font-weight:800">
        PERSONALIZED EDUCATION & CAREER PLATFORM
    </div>
    <h1>Welcome to EduPath AI 👋</h1>
    <p>{T["subtitle"]}</p>
    <p>Explore courses, compare pathways, and plan your future.</p>
</div>
""", unsafe_allow_html=True)

# ==========================================================
# HELPERS
# ==========================================================
def money(value):
    if pd.isna(value):
        return "—"
    return f"₹{value:,.0f}"


def style_chart(fig, height=350):
    fig.update_layout(
        template=PLOT_TEMPLATE,
        height=height,
        font=dict(color=TEXT_COLOR, family="Inter"),
        paper_bgcolor=PANEL,
        plot_bgcolor=PANEL,
        margin=dict(l=15, r=15, t=45, b=15),
        transition=dict(duration=450),
        legend_title_text=""
    )
    return fig


# ==========================================================
# DASHBOARD
# ==========================================================
if page == "Dashboard":

    st.markdown(
        '<div class="section-label">Your workspace at a glance</div>',
        unsafe_allow_html=True
    )

    st.header("📊 Dashboard Overview")

    total_courses = len(courses)

    avg_fee = courses["estimated_fee"].mean()
    median_fee = courses["estimated_fee"].median()
    avg_marks = courses["suggested_min_marks"].mean()

    # KPI CARDS
    k1, k2, k3, k4 = st.columns(4)

    k1.metric("📚 Total Courses", f"{total_courses:,}")
    k2.metric("💰 Average Fee", money(avg_fee))
    k3.metric("💳 Median Fee", money(median_fee))
    k4.metric("🎯 Average Marks", f"{avg_marks:.1f}%")

    st.divider()

    # FILTERS
    with st.container(border=True):

        st.subheader("🔎 Explore Courses")

        f1, f2, f3 = st.columns(3)

        education_options = sorted(
            courses["education_level"].dropna().unique()
        )

        stream_options = sorted(
            courses["stream"].dropna().unique()
        )

        with f1:
            education_filter = st.multiselect(
                "Education Level",
                education_options,
                default=education_options
            )

        with f2:
            stream_filter = st.multiselect(
                "Stream",
                stream_options,
                default=stream_options
            )

        with f3:
            max_fee = int(courses["estimated_fee"].max())

            fee_filter = st.slider(
                "Maximum Course Fee",
                0,
                max(max_fee, 1),
                max(max_fee, 1)
            )

    filtered = courses[
        courses["education_level"].isin(education_filter)
        & courses["stream"].isin(stream_filter)
        & (courses["estimated_fee"].fillna(0) <= fee_filter)
    ].copy()

    if filtered.empty:
        st.warning("No courses match your filters.")
        st.stop()

    # CHARTS
    col1, col2 = st.columns([1.4, 1])

    with col1:
        st.subheader("💰 Course Fee Analysis")

        fee_data = filtered.sort_values("estimated_fee")

        fig = px.bar(
            fee_data,
            x="estimated_fee",
            y="course_name",
            color="education_level",
            orientation="h",
            hover_data=["stream", "duration"],
            labels={
                "estimated_fee": "Course Fee (₹)",
                "course_name": "Course"
            },
            color_discrete_sequence=[
                "#6366f1", "#06b6d4", "#f59e0b"
            ]
        )

        style_chart(fig, max(350, len(fee_data) * 28))

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("🎓 Education Distribution")

        stage_counts = (
            filtered["education_level"]
            .value_counts()
            .reset_index()
        )

        stage_counts.columns = ["education_level", "count"]

        fig = px.pie(
            stage_counts,
            names="education_level",
            values="count",
            hole=0.65,
            color_discrete_sequence=[
                "#6366f1", "#06b6d4", "#f59e0b"
            ]
        )

        fig.update_traces(textinfo="label+percent")

        style_chart(fig, 380)

        st.plotly_chart(fig, use_container_width=True)

    # SECOND ROW
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📚 Courses by Stream")

        stream_counts = filtered["stream"].value_counts().reset_index()
        stream_counts.columns = ["stream", "count"]

        fig = px.bar(
            stream_counts,
            x="stream",
            y="count",
            color="stream",
            text="count"
        )

        fig.update_layout(showlegend=False)

        style_chart(fig)

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("📈 Marks vs Course Fee")

        scatter_data = filtered.dropna(
            subset=["suggested_min_marks", "estimated_fee"]
        )

        fig = px.scatter(
            scatter_data,
            x="suggested_min_marks",
            y="estimated_fee",
            color="stream",
            size="estimated_fee",
            hover_name="course_name"
        )

        style_chart(fig)

        st.plotly_chart(fig, use_container_width=True)

    # COURSE EXPLORER
    st.subheader("📋 Course Explorer")

    search = st.text_input("Search courses")

    table = filtered.copy()

    if search:
        table = table[
            table["course_name"].str.contains(
                search, case=False, na=False
            )
        ]

    st.dataframe(
        table,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇️ Download Courses CSV",
        table.to_csv(index=False).encode("utf-8"),
        "edupath_courses.csv",
        "text/csv"
    )

# ==========================================================
# RECOMMENDATIONS
# ==========================================================
elif page == "Recommendations":

    st.header("🎯 Personalized Recommendations")

    st.write(
        "Find courses based on your marks, interests, "
        "education level, and budget."
    )

    if st.button("✨ Generate Recommendations", type="primary"):

        try:
            st.session_state["recommendations"] = (
                recommend_courses(profile, courses)
            )
        except Exception as error:
            st.error(f"Recommendation error: {error}")

    results = st.session_state.get("recommendations")

    if results is not None:

        if not isinstance(results, pd.DataFrame):
            results = pd.DataFrame(results)

        st.success(f"{len(results)} recommendations found.")

        if not results.empty:

            top = results.iloc[0]

            with st.container(border=True):
                st.subheader("⭐ Top Recommendation")
                st.markdown(
                    f"### {top.get('course_name', 'Recommended Course')}"
                )

                if "estimated_fee" in results:
                    st.caption(
                        f"Estimated Fee: {money(top.get('estimated_fee'))}"
                    )

                if "explanation" in results:
                    st.write(top.get("explanation", ""))

            st.dataframe(
                results,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "⬇️ Download Recommendations",
                results.to_csv(index=False).encode("utf-8"),
                "edupath_recommendations.csv"
            )

        st.caption(
            "Recommendation score is a heuristic match, "
            "not admission probability."
        )

# ==========================================================
# COURSE COMPARISON
# ==========================================================
elif page == "Compare Courses":

    st.header("⚖️ Course Comparison")

    selected = st.multiselect(
        "Select up to 4 courses",
        courses["course_name"].dropna().unique(),
        max_selections=4
    )

    if selected:

        comparison = courses[
            courses["course_name"].isin(selected)
        ]

        st.dataframe(
            comparison.set_index("course_name").T,
            use_container_width=True
        )

        fig = px.bar(
            comparison,
            x="course_name",
            y="estimated_fee",
            color="stream",
            text_auto=".2s",
            title="Course Fee Comparison"
        )

        style_chart(fig)

        st.plotly_chart(fig, use_container_width=True)

        if "suggested_min_marks" in comparison:

            fig = px.bar(
                comparison,
                x="course_name",
                y="suggested_min_marks",
                color="education_level",
                title="Suggested Marks Comparison"
            )

            style_chart(fig)

            st.plotly_chart(fig, use_container_width=True)

# ==========================================================
# CAREER ROADMAP
# ==========================================================
elif page == "Career Roadmap":

    st.header("🧭 Career Roadmap")

    pathway = st.selectbox(
        "Choose your career pathway",
        courses["course_name"].dropna().unique()
    )

    course = courses[
        courses["course_name"] == pathway
    ].iloc[0].to_dict()

    try:
        roadmap = build_roadmap(course, profile)

        if roadmap:

            progress = st.slider(
                "Roadmap progress",
                0,
                len(roadmap),
                0
            )

            st.progress(
                progress / max(len(roadmap), 1),
                text=f"{progress} of {len(roadmap)} steps completed"
            )

            for i, step in enumerate(roadmap, 1):

                with st.container(border=True):

                    st.markdown(
                        f"### {'✅' if i <= progress else '🔹'} Step {i}"
                    )

                    st.write(step)

    except Exception as error:
        st.error(f"Roadmap error: {error}")

# ==========================================================
# ANALYTICS
# ==========================================================
elif page == "Analytics":

    st.header("📊 Analytics & Insights")

    # Student dataset analytics
    if not students.empty:

        st.subheader("👥 Student Sample Analytics")

        s1, s2, s3 = st.columns(3)

        s1.metric("Sample Students", len(students))
        s2.metric("Dataset Columns", len(students.columns))

        if "education_level" in students:

            s3.metric(
                "Education Stages",
                students["education_level"].nunique()
            )

            stage_counts = (
                students["education_level"]
                .value_counts()
                .reset_index()
            )

            stage_counts.columns = ["education_level", "students"]

            fig = px.bar(
                stage_counts,
                x="education_level",
                y="students",
                color="education_level",
                text="students",
                title="Sample Students by Education Level"
            )

            style_chart(fig)

            st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            students,
            use_container_width=True
        )

        st.download_button(
            "⬇️ Download Student Samples",
            students.to_csv(index=False).encode("utf-8"),
            "edupath_student_samples.csv"
        )

    # Fee distribution
    st.subheader("💰 Course Fee Distribution")

    fig = px.histogram(
        courses,
        x="estimated_fee",
        color="education_level",
        nbins=20,
        title="Distribution of Course Fees"
    )

    style_chart(fig)

    st.plotly_chart(fig, use_container_width=True)

    # Marks analysis
    st.subheader("🎯 Suggested Marks Insights")

    marks_cutoff = st.slider(
        "Your marks (%)",
        0,
        100,
        marks,
        key="analytics_marks"
    )

    eligible = courses[
        courses["suggested_min_marks"].fillna(101)
        <= marks_cutoff
    ]

    a, b = st.columns(2)

    a.metric("Courses at marks threshold", len(eligible))

    b.metric(
        "Share of catalog",
        f"{len(eligible) / max(len(courses), 1):.0%}"
    )

    st.dataframe(
        eligible,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Dataset-based suggested marks only. "
        "This is not official admission eligibility."
    )

# ==========================================================
# FOOTER
# ==========================================================
st.divider()
st.markdown("""
<div style="text-align:center;color:#8792a7;font-size:12px">
    EduPath AI · Career Guidance Platform · Student Project
    <br>
    Verify official course fees, eligibility, and admission requirements.
</div>
""", unsafe_allow_html=True)
