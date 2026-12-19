
import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from pdf_report import generate_english_pdf

# ---------------------------------------------------------
# 1. Page Configuration & Styling
# ---------------------------------------------------------
st.set_page_config(
    page_title="Masar Al-Tamayuz | Academic AI Platform",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .stMetric {
        background-color: #f8f9fa;
        padding: 12px;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
    }
    .decision-card {
        background-color: #ffffff;
        border: 1px solid #e0e0e0;
        border-left: 5px solid #d9534f;
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 12px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    </style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# 2. Role-Based Access Codes (No Emails / No Notifications)
# ---------------------------------------------------------
ACCESS_CODES = {
    "DEAN-2026": {"ar": "ALL", "en": "Entire College (Dean View)"},
    "IS-2026": {"ar": "نظم المعلومات التطبيقية", "en": "Applied Information Systems"},
    "DS-2026": {"ar": "علم البيانات", "en": "Data Science"},
    "ACC-2026": {"ar": "المحاسبة والمصارف", "en": "Banking & Accounting"},
    "PHIL-2026": {"ar": "فلسفة وعلم الاجتماع", "en": "Philosophy & Sociology"},
    "BUS-2026": {"ar": "إدارة الأعمال والتجارة الإلكترونية", "en": "Business & E-Commerce"}
}

# ---------------------------------------------------------
# 3. Load, Translate & Process Data
# ---------------------------------------------------------
@st.cache_data
def load_and_process_data():
        file_path = "استبيان_وعي_الطلاب_مدى_إدراك_طلبة_المرحلة_الأولى_لقيمة_تخصصاتهم (1).xlsx"

    df = pd.read_excel(file_path, sheet_name="ردود النموذج 1")

    col_map = {
        df.columns[0]: "timestamp",
        df.columns[1]: "department_ar",
        df.columns[2]: "gender",
        df.columns[3]: "high_school_branch",
        df.columns[4]: "admission_reason",
        df.columns[5]: "prior_knowledge",
        df.columns[6]: "market_awareness",
        df.columns[7]: "dept_role",
        df.columns[8]: "study_style",
        df.columns[9]: "info_source",
        df.columns[10]: "main_challenge",
        df.columns[11]: "skills_awareness",
        df.columns[12]: "open_feedback"
    }
    df = df.rename(columns=col_map)
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()

    dept_map = {
        "نظم المعلومات التطبيقية": "Applied Information Systems",
        "علم البيانات": "Data Science",
        "المحاسبة والمصارف": "Banking & Accounting",
        "فلسفة وعلم الاجتماع": "Philosophy & Sociology",
        "إدارة الأعمال والتجارة الإلكترونية": "Business & E-Commerce"
    }
    df["department"] = df["department_ar"].map(dept_map).fillna(df["department_ar"])

    challenge_map = {
        "صعوبة استيعاب طبيعة المواد الدراسية أو المصطلحات الإنجليزية الجديدة": "English Terms & Course Difficulty",
        "الشعور بالتشتت وعدم وضوح الرؤية المستقبلية للتخصص": "Unclear Vision / Confusion",
        "أواجه تحديات تُذكر، أموري تسير بشكل جيد": "No Major Challenges"
    }
    df["challenge_en"] = df["main_challenge"].map(challenge_map).fillna("Other")

    score_prior = {
        "معرفة جيدة وواضحة": 3,
        "معرفة سطحية وبسيطة": 2,
        "لم تكن لدي أي فكرة مسبقة": 1
    }
    score_market = {
        "أدرك ذلك بوضوح وأرى لتخصصي فرصاً حقيقية ومهمة في سوق العمل": 3,
        "أدرك وجود علاقة، لكنني ما زلت أحتاج لفهم مجالات العمل المتاحة بدقة": 2,
        "أشعر بوجود فجوة ولا أرى ارتباطاً واضحاً بين دراستي وسوق العمل": 1
    }
    score_study = {
        "أدرك أن الجامعة تعتمد على البحث والفهم الذاتي، وقد تكيفت مع ذلك": 3,
        "أدرك الفارق، لكنني ما زلت أواجه صعوبة في التخلص من أسلوب الحفظ والتلقين": 2,
        "لا أرى فرقاً جوهرياً بين المرحلتين": 1
    }
    score_skills = {
        "واعٍ تماماً وأعمل على تطوير مهاراتي منذ الآن": 3,
        "أدرك أهميتها لكنني أؤجلها للمراحل الدراسية القادمة": 2,
        "أعتقد أن الدراسة الأكاديمية والدرجات الجامعية كافية وحدها": 1
    }

    df["s_prior"] = df["prior_knowledge"].map(score_prior).fillna(2)
    df["s_market"] = df["market_awareness"].map(score_market).fillna(2)
    df["s_study"] = df["study_style"].map(score_study).fillna(2)
    df["s_skills"] = df["skills_awareness"].map(score_skills).fillna(2)

    df["awareness_index"] = ((df["s_prior"] + df["s_market"] + df["s_study"] + df["s_skills"]) / 12.0 * 100).round(1)

    features = df[["s_prior", "s_market", "s_study", "s_skills"]]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(features)
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    df["cluster_id"] = kmeans.fit_predict(X_scaled)

    cluster_means = df.groupby("cluster_id")["awareness_index"].mean().sort_values()
    labels_map = {
        cluster_means.index[0]: "High Support Needed",
        cluster_means.index[1]: "Moderate (Adapting)",
        cluster_means.index[2]: "Proactive & High Awareness"
    }
    df["student_persona"] = df["cluster_id"].map(labels_map)
    return df

# ---------------------------------------------------------
# 4. Automated Academic Intervention Engine
# ---------------------------------------------------------
def generate_interventions(sub_df):
    n = len(sub_df)
    interventions = []

    eng_rate = (sub_df["main_challenge"].str.contains("المصطلحات الإنجليزية").sum() / n) * 100
    study_rate = (sub_df["study_style"].str.contains("الحفظ والتلقين").sum() / n) * 100
    lost_rate = (sub_df["main_challenge"].str.contains("التشتت").sum() / n) * 100

    if eng_rate >= 40:
        interventions.append({
            "title": "Remedial Lectures & Terminology Support",
            "priority": "CRITICAL",
            "diagnosis": f"{eng_rate:.1f}% of students struggle with English terminology and core subjects.",
            "action": "Schedule weekly foundational remedial lectures focusing on English academic terms and core basics."
        })
    if study_rate >= 40:
        interventions.append({
            "title": "Peer Mentoring & Active Learning Groups",
            "priority": "HIGH",
            "diagnosis": f"{study_rate:.1f}% face difficulties transitioning from memorization to self-directed learning.",
            "action": "Establish peer mentoring groups pairing first-year students with senior high-achievers."
        })
    if lost_rate >= 20:
        interventions.append({
            "title": "Career Vision & Applied Workshops",
            "priority": "MEDIUM-HIGH",
            "diagnosis": f"{lost_rate:.1f}% feel confused about the future career path of their major.",
            "action": "Organize hands-on workshops and industry talks clarifying real-world job roles."
        })

    return interventions, eng_rate, study_rate, lost_rate

# ---------------------------------------------------------
# 5. Sidebar: Role-Based Login
# ---------------------------------------------------------
st.sidebar.title("🔐 Institutional Portal")
st.sidebar.caption("On-demand system | No emails or notifications required")

code_input = st.sidebar.text_input("Enter Department Access Code:", value="DEAN-2026").strip().upper()

if code_input not in ACCESS_CODES:
    st.sidebar.error("Invalid Access Code. Try: DEAN-2026, DS-2026, IS-2026, ACC-2026, PHIL-2026, or BUS-2026")
    st.stop()

role_info = ACCESS_CODES[code_input]
role_en = role_info["en"]
st.sidebar.success(f"Logged in as: **{role_en}**")
st.sidebar.info("🔒 All displayed data is strictly anonymized for academic decision support.")

# ---------------------------------------------------------
# 6. Main Dashboard
# ---------------------------------------------------------
df = load_and_process_data()
if code_input == "DEAN-2026":
    view_df = df.copy()
else:
    view_df = df[df["department_ar"] == role_info["ar"]].copy()

st.title(f"🎓 Masar Al-Tamayuz — {role_en}")
st.markdown("AI-Powered First-Year Awareness & Academic Intervention Platform | **Al-Tamayuz College**")
st.markdown("---")

# KPIs
interventions, eng_rate, study_rate, lost_rate = generate_interventions(view_df)
college_avg = df["awareness_index"].mean()
current_avg = view_df["awareness_index"].mean()
diff = current_avg - college_avg

c1, c2, c3, c4 = st.columns(4)
c1.metric("Surveyed Students", f"{len(view_df)}")
c2.metric("Awareness Index", f"{current_avg:.1f}%")
c3.metric("English / Course Gap", f"{eng_rate:.1f}%")
c4.metric("vs. College Average", f"{college_avg:.1f}%", f"{diff:+.1f}%")

# Automated Intervention Decision Cards
st.subheader("📋 Automated Decision Cards & Intervention Plan")
if interventions:
    for item in interventions:
        st.markdown(f"""
        <div class="decision-card">
            <h4>{item['title']} | <span style="color:#d9534f;">Priority: {item['priority']}</span></h4>
            <p><strong>Diagnosis:</strong> {item['diagnosis']}</p>
            <p><strong>Recommended Action:</strong> {item['action']}</p>
        </div>
        """, unsafe_allow_html=True)
else:
    st.success("All key indicators are currently within stable thresholds. No urgent intervention required.")

# Interactive Charts & K-Means Clustering
st.subheader("📊 Interactive Analytics & AI Clustering (K-Means)")
col_left, col_right = st.columns(2)

with col_left:
    fig_challenge = px.pie(
        view_df,
        names="challenge_en",
        title="Distribution of Primary Student Challenges",
        hole=0.4
    )
    st.plotly_chart(fig_challenge, use_container_width=True)

with col_right:
    if code_input == "DEAN-2026":
        dept_summary = df.groupby("department")["awareness_index"].mean().reset_index().sort_values("awareness_index")
        fig_dept = px.bar(
            dept_summary,
            x="awareness_index",
            y="department",
            orientation="h",
            title="Average Awareness Index by Department",
            labels={"awareness_index": "Awareness Index (%)", "department": "Department"},
            color="awareness_index",
            color_continuous_scale="Blues"
        )
        st.plotly_chart(fig_dept, use_container_width=True)
    else:
        fig_persona = px.histogram(
            view_df,
            x="student_persona",
            color="student_persona",
            title="AI Student Personas (K-Means Clustering)",
            labels={"student_persona": "Persona", "count": "Number of Students"}
        )
        st.plotly_chart(fig_persona, use_container_width=True)

# Raw Open-Ended Student Feedback
st.subheader("💬 Raw Open-Ended Student Feedback")
st.caption("Showing original responses submitted by students (filtered to remove empty entries).")
valid_feedback = view_df[~view_df["open_feedback"].isin(["nan", ".", "ً", "Hgcgjn", ""])][["department", "open_feedback"]]
st.dataframe(
    valid_feedback.rename(columns={"department": "Department", "open_feedback": "Student Needs & Feedback"}),
    use_container_width=True
)

# Official English PDF Report Download
pdf_bytes = generate_english_pdf(
    role_en=role_en,
    total_students=len(view_df),
    avg_awareness=current_avg,
    college_avg=college_avg,
    eng_rate=eng_rate,
    study_rate=study_rate,
    lost_rate=lost_rate,
    interventions_en=interventions
)

st.download_button(
    label="📄 Download Official Report (PDF - English)",
    data=pdf_bytes,
    file_name=f"Masar_AlTamayuz_Report_{code_input}.pdf",
    mime="application/pdf"
)
