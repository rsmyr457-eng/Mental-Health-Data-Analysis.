import streamlit as st
import pandas as pd

# layout 
st.set_page_config(
    page_title="Workplace Mental Health",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
  --app-bg: #f8fafc;
  --app-grad: linear-gradient(135deg, #6366f1, #8b5cf6);
  --glass-bg: rgba(255,255,255,0.72);
  --glass-border: rgba(99,102,241,0.14);
  --text-main: #1f2937;
  --text-soft: #4b5563;
  --text-muted: #6b7280;
  --success: #10b981;
  --highlight: #6366f1;
  --shadow-soft: 0 10px 30px rgba(99, 102, 241, 0.10);
}

.stApp {
  font-family: 'Inter', system-ui, sans-serif;
  background: radial-gradient(circle at 14% 8%, rgba(99,102,241,0.09), transparent 40%),
              radial-gradient(circle at 86% 2%, rgba(139,92,246,0.08), transparent 40%),
              var(--app-bg);
  color: var(--text-main);
}

.main .block-container {
  max-width: 1200px;
  padding-top: 1.6rem;
  padding-bottom: 2.2rem;
}

@keyframes fadeUp {
  from { opacity: 0; transform: translateY(8px) scale(0.988); }
  to { opacity: 1; transform: translateY(0) scale(1); }
}

[data-testid="stMetric"], [data-testid="stTable"], [data-testid="stExpander"], [data-testid="stAlert"] {
  background: var(--glass-bg);
  border: 1px solid var(--glass-border);
  border-radius: 16px;
  backdrop-filter: blur(15px);
  -webkit-backdrop-filter: blur(15px);
  box-shadow: var(--shadow-soft);
  animation: fadeUp 0.45s ease both;
}

[data-testid="stMetric"]:hover, [data-testid="stExpander"]:hover {
  transform: translateY(-3px);
  transition: all 0.25s ease-in-out;
  box-shadow: 0 18px 34px rgba(99,102,241,0.14), 0 0 0 1px rgba(129,140,248,0.24) inset;
}

h1, h2, h3 {
  margin-bottom: 0.3rem;
  color: #1f2937 !important;
  -webkit-text-fill-color: #1f2937;
  opacity: 1 !important;
  letter-spacing: -0.02em;
}

[data-testid="stSidebar"] {
  background: rgba(255,255,255,0.80);
  border-right: 1px solid rgba(99,102,241,0.18);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
}

[data-testid="stSidebarNav"] a[aria-current="page"] {
  border-left: 3px solid #6366f1;
  background: rgba(99,102,241,0.12);
  box-shadow: inset 0 0 0 1px rgba(99,102,241,0.28), 0 8px 20px rgba(99,102,241,0.10);
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p:hover {
  color: var(--highlight);
  transition: color 0.24s ease-in-out;
}

[data-testid="stMarkdownContainer"] p, .st-emotion-cache-10trblm, .st-emotion-cache-16txtl3 {
  color: var(--text-soft);
}

[data-testid="stMetricLabel"], [data-testid="stMetricValue"], [data-testid="stExpander"] p, [data-testid="stTable"] {
  color: #4b5563;
}

[data-testid="stMetricValue"], [data-testid="stSidebarNav"] a {
  color: #1f2937 !important;
}

[data-testid="stSidebarNav"] svg, [data-testid="stSidebar"] [data-testid="stIconMaterial"] {
  color: #6366f1 !important;
  fill: #6366f1 !important;
}

[data-testid="stAlert"] {
  border-left: 2px solid var(--success);
}

div[data-testid="stHorizontalBlock"] > div {
  gap: 1rem;
}

[data-testid="stButton"] > button, [data-testid="stFormSubmitButton"] > button {
  border-radius: 12px;
  border: 1px solid rgba(99,102,241,0.22);
  background: linear-gradient(135deg, #6366f1, #7c83f9);
  color: #ffffff;
  font-weight: 600;
  transition: transform 0.24s ease-in-out, box-shadow 0.24s ease-in-out, filter 0.24s ease-in-out;
  box-shadow: 0 10px 24px rgba(99,102,241,0.24);
}

[data-testid="stButton"] > button:hover, [data-testid="stFormSubmitButton"] > button:hover {
  transform: translateY(-2px);
  filter: brightness(1.03);
  box-shadow: 0 14px 28px rgba(99,102,241,0.32);
}

[data-testid="stTextInput"] input, [data-testid="stNumberInput"] input, [data-testid="stTextArea"] textarea,
[data-testid="stSelectbox"] > div > div, [data-testid="stMultiSelect"] > div > div {
  border-radius: 10px !important;
  border: 1px solid rgba(148,163,184,0.38) !important;
  background: rgba(255,255,255,0.86) !important;
  color: #374151 !important;
  transition: border-color .24s ease-in-out, box-shadow .24s ease-in-out;
}

[data-testid="stTextInput"] input:focus, [data-testid="stNumberInput"] input:focus, [data-testid="stTextArea"] textarea:focus {
  border-color: rgba(99,102,241,0.45) !important;
  box-shadow: 0 0 0 3px rgba(99,102,241,0.16) !important;
}

[data-testid="stTabs"] [role="tablist"] {
  gap: 0.4rem;
}

[data-testid="stTabs"] [role="tab"] {
  border-radius: 10px;
  color: #6b7280;
  transition: all 0.24s ease-in-out;
}

[data-testid="stTabs"] [aria-selected="true"] {
  background: rgba(99,102,241,0.12) !important;
  color: #312e81 !important;
}

@media (max-width: 900px) {
  .main .block-container {
    padding-top: 1.1rem;
    padding-left: 0.9rem;
    padding-right: 0.9rem;
  }
}
</style>
""", unsafe_allow_html=True)

# load dataframe
@st.cache_data # عشان يحمل الداتا مرة واحدة بس ويبقى سريع
def load_data():
    df = pd.read_csv('mental_health_cleaned.csv')
    return df

try:
    df = load_data()

    # title and intro
    st.title("📊 Workplace Mental Health Analysis")
    st.markdown("---")

    # (Overview)
    st.subheader("Welcome to the Employee Well-being Dashboard")
    st.write("""
    This dashboard provides a clear look into how daily habits and work environments 
    affect mental health. By analyzing data from **10,000 employees**, we aim to understand 
    the link between work stress, digital habits, and psychological well-being.
    """)

    st.write("") #space 

    # (Metrics Section)
  
    total_employees = len(df)
    avg_sleep = round(df['Sleep_Hours_Night'].mean(), 1)
    avg_stress = round(df['Work_Stress_Level'].mean(), 1)
    issue_rate = f"{(df['Has_Mental_Health_Issue'].sum() / total_employees) * 100:.1f}%"

    # columns
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(label="Total Employees", value=f"{total_employees:,}")
    
    with col2:
        st.metric(label="Avg Sleep Hours", value=f"{avg_sleep} hrs")
    
    with col3:
        st.metric(label="Avg Stress Level", value=f"{avg_stress}/10")
    
    with col4:
        st.metric(label="Issue Prevalence", value=issue_rate)

    st.markdown("---")

    # column descriptions
   
    with st.expander("🔍 Click here to view all analyzed features (17 Columns)"):
        st.write("Detailed explanation of the dataset used in this analysis:")
        
        full_guide = {
            "Feature Category": [
                "Personal", "Personal", "Personal",
                "Work Environment", "Work Environment", "Work Environment", "Work Environment", "Work Environment",
                "Health & Habits", "Health & Habits", "Health & Habits", "Health & Habits",
                "Psychological", "Psychological", "Psychological", "Psychological",
                "Target"
            ],
            "Column Name": [
                "Age", "Gender", "Income_Level",
                "Work_Hours_Per_Week", "Remote_Work", "Work_Stress_Level", "Work_Life_Balance", "Job_Satisfaction",
                "Sleep_Hours_Night", "Screen_Time_Hours_Day", "Social_Media_Hours_Day", "Company_Mental_Health_Support",
                "Family_History_Mental_Illness", "Trauma_History", "Anxious_Nervous", "Loneliness",
                "Has_Mental_Health_Issue"
            ],
            "Description": [
                "Age of the employee (18-75)", "Gender identity of the respondent", "Approximate income bracket[cite: 1]",
                "Total working hours per week[cite: 1]", "Work setting (Remote, Office, or Hybrid)[cite: 1]", "Self-reported stress (Scale 1-10)[cite: 1]", "Satisfaction with work-life balance (Scale 1-10)[cite: 1]", "Overall job satisfaction (Scale 1-10)[cite: 1]",
                "Average hours of sleep per night[cite: 1]", "Daily hours in front of screens[cite: 1]", "Daily hours on social media platforms[cite: 1]", "Availability of employer-provided resources[cite: 1]",
                "History of mental illness in the family[cite: 1]", "Experience of significant past trauma[cite: 1]", "Intensity of feeling anxious or nervous[cite: 1]", "Level of feeling isolated (Scale 1-10)[cite: 1]",
                "Presence of a diagnosed mental health issue[cite: 1]"
            ]
        }
        
        st.table(pd.DataFrame(full_guide))

    # tip 
    st.info("💡 Tip: Use the **sidebar on the left** to explore detailed statistics and deep insights.")

except FileNotFoundError:
    st.error("❌ Error: 'mental_health_cleaned.csv' not found. Please make sure the file is in the project folder.")