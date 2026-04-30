import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="General Statistics", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
  --app-bg: #f8fafc;
  --glass-bg: rgba(255,255,255,0.72);
  --glass-border: rgba(99,102,241,0.14);
  --text-main: #1f2937;
  --text-soft: #4b5563;
  --accent: #6366f1;
}

.stApp {
  font-family: 'Inter', system-ui, sans-serif;
  background: radial-gradient(circle at 12% 10%, rgba(99,102,241,0.09), transparent 44%),
              radial-gradient(circle at 88% 4%, rgba(139,92,246,0.08), transparent 42%),
              var(--app-bg);
}

.main .block-container {
  max-width: 1200px;
  padding-top: 1.5rem;
  padding-bottom: 2rem;
}

h1, h2, h3 {
  color: #1f2937 !important;
  -webkit-text-fill-color: #1f2937;
  letter-spacing: -0.02em;
}

[data-testid="stMarkdownContainer"] p, label, .st-emotion-cache-16txtl3 {
  color: var(--text-soft);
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
  box-shadow: inset 0 0 0 1px rgba(99,102,241,0.28);
}

[data-testid="stSidebarNav"] svg {
  color: #6366f1 !important;
  fill: #6366f1 !important;
}

[data-testid="stForm"], [data-testid="stVerticalBlock"] > [data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stPlotlyChart"], [data-testid="stAlert"], [data-testid="stTabs"] {
  background: var(--glass-bg);
  border: 1px solid var(--glass-border);
  border-radius: 16px;
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  box-shadow: 0 10px 30px rgba(99, 102, 241, 0.10);
  animation: fadeUp 0.45s ease both;
}

@keyframes fadeUp {
  from { opacity: 0; transform: translateY(8px) scale(0.988); }
  to { opacity: 1; transform: translateY(0) scale(1); }
}

[data-testid="stButton"] > button, [data-testid="stFormSubmitButton"] > button {
  border-radius: 12px;
  border: 1px solid rgba(99,102,241,0.22);
  background: linear-gradient(135deg, #6366f1, #7c83f9);
  color: #ffffff;
  font-weight: 600;
  box-shadow: 0 10px 24px rgba(99,102,241,0.24);
  transition: transform .24s ease-in-out, box-shadow .24s ease-in-out, filter .24s ease-in-out;
}

[data-testid="stButton"] > button:hover, [data-testid="stFormSubmitButton"] > button:hover {
  transform: translateY(-2px);
  filter: brightness(1.03);
  box-shadow: 0 14px 28px rgba(99,102,241,0.32);
}

[data-testid="stTabs"] [aria-selected="true"] {
  background: rgba(99,102,241,0.12) !important;
  color: #312e81 !important;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv('mental_health_cleaned.csv')

df = load_data()

with st.sidebar.form("my_filters"):
    st.header("🎯 Filter Your Settings")
    age_range = st.slider("Select Age Range:", int(df['Age'].min()), int(df['Age'].max()), (18, 60))
    selected_gender = st.multiselect("Select Gender:", options=df['Gender'].unique(), default=df['Gender'].unique())
    submit_button = st.form_submit_button(label='Apply Filters')

# تطبيق الفلترة
df_filtered = df[(df['Age'] >= age_range[0]) & (df['Age'] <= age_range[1]) & (df['Gender'].isin(selected_gender))] if submit_button else df

st.title("📊 General Employee Statistics")

tab1, tab2, tab3 = st.tabs(["👥 People Info", "🏢 Work Details", "🌙 Health Habits"])

with tab1:
    st.subheader("Employee Demographics")
    col1, col2 = st.columns(2)
    with col1:
        fig_age = px.histogram(df_filtered, x="Age", title="Age Distribution", color_discrete_sequence=['#6366f1'])
        st.plotly_chart(fig_age, use_container_width=True)
    with col2:
        fig_gender = px.pie(df_filtered, names="Gender", title="Gender Mix", hole=0.3, color_discrete_sequence=px.colors.sequential.RdBu)
        st.plotly_chart(fig_gender, use_container_width=True)

    st.markdown("---")
    st.subheader("📈 Age vs. Mental Health Issues")
    df_age_trend = df_filtered.groupby('Age')['Has_Mental_Health_Issue'].mean().reset_index(name='Issue_Probability')
    
    fig_age_line = px.line(
        df_age_trend,
        x='Age',
        y='Issue_Probability',
        title='<b>Average Probability of Mental Health Issues by Age</b>',
        labels={'Age': 'Age', 'Issue_Probability': 'Issue Probability (0-1)'},
        template='plotly_white',
        markers=True
    )
    fig_age_line.update_traces(line_color='#fb7185', marker=dict(size=8))
    st.plotly_chart(fig_age_line, use_container_width=True)

with tab2:
    st.subheader("Work Environment")
    fig_remote = px.bar(
        df_filtered, 
        x="Remote_Work", 
        title="Work From Home vs Office", 
        color="Remote_Work", 
        color_discrete_sequence=['#6366f1', '#8b5cf6', '#fb7185']
    )
    st.plotly_chart(fig_remote, use_container_width=True)
    st.markdown("---")
    st.subheader("Stress vs. Work-Life Balance")
    df_grouped = df_filtered.groupby('Work_Stress_Level')['Work_Life_Balance'].mean().reset_index()
    fig_stress = px.bar(
        df_grouped, x='Work_Stress_Level', y='Work_Life_Balance',
        color='Work_Life_Balance', color_continuous_scale='RdYlGn',
        title='Average Work-Life Balance by Stress Level',
        labels={'Work_Life_Balance': 'Avg Balance', 'Work_Stress_Level': 'Stress (1-10)'},
        template='plotly_white', range_y=[5, 6]
    )
    st.plotly_chart(fig_stress, use_container_width=True)

with tab3:
    st.subheader("🌙 Sleep & Health Habits")
    col_a, col_b = st.columns(2)
    with col_a:
        fig_sleep = px.histogram(
            df_filtered, 
            x="Sleep_Hours_Night", 
            title="Sleep Hours Distribution", 
            nbins=10,
            color_discrete_sequence=['#FFD700']
        )
        fig_sleep.update_layout(bargap=0.1)
        st.plotly_chart(fig_sleep, use_container_width=True)
        st.write("Most employees sleep around 6-8 hours.")
    with col_b:
        fig_support = px.pie(
            df_filtered, 
            names="Company_Mental_Health_Support", 
            title="Does the company support them?",
            hole=0.4,
            color_discrete_sequence=px.colors.sequential.Blues_r
        )
        st.plotly_chart(fig_support, use_container_width=True)

    st.info("💡 Research shows that sleeping less than 7 hours can increase work stress levels.")