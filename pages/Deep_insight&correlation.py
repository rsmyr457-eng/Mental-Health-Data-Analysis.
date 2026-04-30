import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Deep Insights", layout="wide")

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
  background: radial-gradient(circle at 14% 10%, rgba(99,102,241,0.09), transparent 44%),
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

[data-testid="stForm"], [data-testid="stPlotlyChart"], [data-testid="stAlert"], [data-testid="stTabs"] {
  background: var(--glass-bg);
  border: 1px solid var(--glass-border);
  border-radius: 16px;
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  box-shadow: 0 10px 30px rgba(99, 102, 241, 0.10);
  animation: fadeUp 0.45s ease both;
}

[data-testid="stForm"] {
  padding: 0.75rem;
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

[data-testid="stMultiSelect"] > div > div {
  border-radius: 10px !important;
  border: 1px solid rgba(148,163,184,0.38) !important;
  background: rgba(255,255,255,0.86) !important;
  transition: border-color .24s ease-in-out, box-shadow .24s ease-in-out;
}

[data-testid="stMultiSelect"] > div > div:focus-within {
  border-color: rgba(99,102,241,0.45) !important;
  box-shadow: 0 0 0 3px rgba(99,102,241,0.16) !important;
}

[data-testid="stTabs"] [role="tab"] {
  border-radius: 10px;
  color: #6b7280;
  transition: all .24s ease-in-out;
}

[data-testid="stTabs"] [aria-selected="true"] {
  background: rgba(99,102,241,0.12) !important;
  color: #312e81 !important;
}

@media (max-width: 900px) {
  .main .block-container {
    padding-top: 1rem;
    padding-left: 0.9rem;
    padding-right: 0.9rem;
  }
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv('mental_health_cleaned.csv') 

try:
    df = load_data()

    st.title("🧠 Deep Insights & Hidden Patterns")
    st.write("In this section, we explore the complex relationships between life experiences, digital habits, and mental well-being.")

    with st.sidebar.form("deep_filters"):
        st.header("🎯 Filter Your Analysis")
        work_place = st.multiselect(
            "Select Work Location:", 
            options=df['Remote_Work'].unique(), 
            default=df['Remote_Work'].unique()
        )
        submit = st.form_submit_button("Update Insights")

    # تطبيق الفلتر
    df_filtered = df[df['Remote_Work'].isin(work_place)] if submit else df

    # tabs
    tab1, tab2, tab3 = st.tabs(["🏥 Medical & Trauma", "🏠 Workspace & Loneliness", "📱 Digital Usage & Anxiety"])

    # tab 1: trauma and family history analysis
    with tab1:
        st.subheader("The Impact of History & Trauma")
        col1, col2 = st.columns(2)
        
        with col1:
            df_impact = df_filtered.groupby('Has_Mental_Health_Issue')[['Family_History_Mental_Illness', 'Trauma_History']].mean().reset_index()
            fig_family = px.bar(
                df_impact,
                x='Has_Mental_Health_Issue',
                y=['Family_History_Mental_Illness'],
                barmode='group',
                title='Impact of Family History',
                labels={'Has_Mental_Health_Issue': 'Mental Health Status', 'value': 'Average Score'},
                text_auto='.2f',
                template='plotly_white'
            )
            st.plotly_chart(fig_family, use_container_width=True)

        with col2:
            df_impact_trauma = df_filtered.groupby('Has_Mental_Health_Issue')[['Trauma_History']].mean().reset_index()
            fig_trauma = px.bar(
                df_impact_trauma,
                x='Has_Mental_Health_Issue',
                y='Trauma_History',
                title='Focused Impact of Trauma History',
                labels={'Has_Mental_Health_Issue': 'Status', 'Trauma_History': 'Average Trauma Score'},
                text_auto='.2f',
                color_discrete_sequence=['#E74C3C']
            )
            st.plotly_chart(fig_trauma, use_container_width=True)

    # tab 2: loneliness and workspace connection
    with tab2:
        st.subheader("Loneliness & Workspace Connection")
        df_lonely = df_filtered.groupby('Remote_Work')['Loneliness'].mean().reset_index()
        fig_lonely = px.bar(
            df_lonely, 
            x="Remote_Work", 
            y="Loneliness", 
            title="Average Loneliness Score by Work Location",
            color="Remote_Work", 
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        st.plotly_chart(fig_lonely, use_container_width=True)
        st.info("💡 Insight: Notice how different work environments can influence the feeling of isolation.")

        # --- الجزء الجديد: تحليل مخاطر الصحة النفسية بنسب مئوية ---
        st.markdown("---")
        st.subheader("📊 Mental Health Risk Analysis (Probability)")
        
        # حساب النسب المئوية للإصابة حسب نوع العمل
        risk_data = df_filtered.groupby('Remote_Work')['Has_Mental_Health_Issue'].value_counts(normalize=True).reset_index(name='Percentage')
        risk_data['Percentage'] *= 100
        
        # تصفية البيانات لإظهار "نسبة الخطر" (المصابين فقط القيمة 1)
        only_sick = risk_data[risk_data['Has_Mental_Health_Issue'] == 1]
        
        fig_risk = px.bar(
            only_sick,
            x='Remote_Work',
            y='Percentage',
            title='<b>Risk Percentage of Mental Health Issues by Workspace</b>',
            labels={'Remote_Work': 'Remote Work Status', 'Percentage': 'Risk Percentage (%)'},
            text_auto='.1f',
            color='Remote_Work',
            color_discrete_sequence=['#6366f1', '#8b5cf6', '#fb7185'],
            template='plotly_white'
        )
        
        fig_risk.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        
        st.plotly_chart(fig_risk, use_container_width=True)
        st.success("✅ **Fair Comparison:** Using percentages ensures a fair analysis regardless of the total number of employees in each category.")

    # tab 3: digital life and mental health correlation
    with tab3:
        st.subheader("Digital Life & Mental Health")
        
        df_plot = df_filtered.copy()
        df_plot['Social_Media_Group'] = df_plot['Social_Media_Hours_Day'].round()
        df_plot['Screen_Time_Group'] = df_plot['Screen_Time_Hours_Day'].round()

        social_trend = df_plot.groupby('Social_Media_Group')['Anxious_Nervous'].mean().reset_index()
        screen_trend = df_plot.groupby('Screen_Time_Group')['Anxious_Nervous'].mean().reset_index()

        fig_anxiety = px.line(
            title="<b>Effect of Digital Usage on Anxiety Levels</b>",
            labels={"value": "Mean Anxiety Score", "index": "Hours per Day", "variable": "Category"},
            template="plotly_white"
        )
        
        fig_anxiety.add_scatter(x=social_trend['Social_Media_Group'], y=social_trend['Anxious_Nervous'], 
                                name="Social Media Time", mode='lines+markers', line=dict(color='#FF4B4B'))
        
        fig_anxiety.add_scatter(x=screen_trend['Screen_Time_Group'], y=screen_trend['Anxious_Nervous'], 
                                name="Total Screen Time", mode='lines+markers', line=dict(color='#1C83E1'))
        
        st.plotly_chart(fig_anxiety, use_container_width=True)

        st.markdown("---")
        
        fig_digital = px.scatter(
            df_filtered, 
            x="Social_Media_Hours_Day", 
            y="Sleep_Hours_Night", 
            color="Has_Mental_Health_Issue", 
            size="Screen_Time_Hours_Day",
            opacity=0.4, 
            title="Social Media Usage vs. Sleep Hours",
            labels={"Social_Media_Hours_Day": "Social Media (Hrs)", "Sleep_Hours_Night": "Sleep (Hrs)"},
            color_continuous_scale="RdYlGn_r"
        )
        
        fig_digital.update_layout(coloraxis_showscale=False) 
        st.plotly_chart(fig_digital, use_container_width=True)

except Exception as e:
    st.error(f"Please check your data file: {e}")