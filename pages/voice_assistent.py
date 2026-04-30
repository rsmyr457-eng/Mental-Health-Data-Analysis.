import streamlit as st
import pandas as pd


@st.cache_data
def load_assistant_data():
    try:
        return pd.read_csv("mental_health_cleaned.csv")
    except Exception:
        return pd.DataFrame()


def safe_dataframe_answer(query: str, df: pd.DataFrame) -> str:
    """
    Cloud-safe assistant logic.
    We intentionally avoid exec/eval to prevent arbitrary code execution.
    """
    if df.empty:
        return "Dataset not found. Please make sure `mental_health_cleaned.csv` exists in the project root."

    q = query.lower().strip()
    if not q:
        return "Please type a question about your dataset."

    total = len(df)
    avg_sleep = round(df["Sleep_Hours_Night"].mean(), 2) if "Sleep_Hours_Night" in df.columns else None
    avg_stress = round(df["Work_Stress_Level"].mean(), 2) if "Work_Stress_Level" in df.columns else None
    issue_rate = None
    if "Has_Mental_Health_Issue" in df.columns and total > 0:
        issue_rate = round((df["Has_Mental_Health_Issue"].sum() / total) * 100, 2)

    if any(k in q for k in ["summary", "overview", "describe", "dataset"]):
        lines = [
            f"- Rows: **{total:,}**",
            f"- Columns: **{len(df.columns)}**",
        ]
        if avg_sleep is not None:
            lines.append(f"- Average sleep hours: **{avg_sleep}**")
        if avg_stress is not None:
            lines.append(f"- Average work stress: **{avg_stress}/10**")
        if issue_rate is not None:
            lines.append(f"- Mental health issue prevalence: **{issue_rate}%**")
        return "### Dataset Summary\n" + "\n".join(lines)

    if "sleep" in q and avg_sleep is not None:
        return f"Average sleep duration is **{avg_sleep} hours/night**."

    if "stress" in q and avg_stress is not None:
        return f"Average work stress level is **{avg_stress}/10**."

    if any(k in q for k in ["issue", "mental health", "prevalence"]) and issue_rate is not None:
        return f"Mental health issue prevalence is **{issue_rate}%** of employees."

    if "gender" in q and "Gender" in df.columns:
        gender_stats = df["Gender"].value_counts(normalize=True).mul(100).round(1)
        rows = [f"- {name}: **{pct}%**" for name, pct in gender_stats.items()]
        return "### Gender Distribution\n" + "\n".join(rows)

    if any(k in q for k in ["remote", "office", "hybrid"]) and "Remote_Work" in df.columns:
        rw_stats = df["Remote_Work"].value_counts(normalize=True).mul(100).round(1)
        rows = [f"- {name}: **{pct}%**" for name, pct in rw_stats.items()]
        return "### Work Location Distribution\n" + "\n".join(rows)

    # Graceful fallback with suggestions.
    return (
        "I can answer safe dataset questions such as:\n"
        "- `Give me a summary`\n"
        "- `What is the average sleep?`\n"
        "- `What is the average stress?`\n"
        "- `What is mental health issue prevalence?`\n"
        "- `Show gender distribution`\n"
        "- `Remote vs office distribution`"
    )


df_global = load_assistant_data()

# --- 4. واجهة المستخدم والتنسيق ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
  --app-bg: #f8fafc;
  --text-main: #1f2937;
  --accent: #6366f1;
}

.stApp {
  font-family: 'Inter', system-ui, sans-serif;
  background: radial-gradient(circle at 15% 8%, rgba(99,102,241,0.09), transparent 44%),
              radial-gradient(circle at 86% 8%, rgba(139,92,246,0.08), transparent 40%),
              var(--app-bg);
}

h1 {
  color: #1e293b !important;
  -webkit-text-fill-color: #1e293b;
}

.voice-shell {
  margin: 0 auto 0.9rem auto;
  width: min(100%, 420px);
  border-radius: 24px;
  padding: 24px 20px;
  background: rgba(255, 255, 255, 0.78);
  border: 1px solid rgba(99, 102, 241, 0.16);
  box-shadow: 0 14px 34px rgba(99, 102, 241, 0.12);
  backdrop-filter: blur(12px);
  animation: fadeUp 0.4s ease both;
}

.voice-orb {
  width: 110px;
  height: 110px;
  margin: 0 auto;
  border-radius: 50%;
  background: linear-gradient(135deg, #6366f1 0%, #7c83f9 100%);
  box-shadow: 0 10px 24px rgba(99, 102, 241, 0.28);
  display: flex;
  align-items: center;
  justify-content: center;
  animation: pulseOrb 2.2s ease-in-out infinite;
}

.voice-sub {
  text-align: center;
  color: #4b5563;
  font-weight: 500;
  margin-top: 12px;
}

@keyframes pulseOrb {
  0% { transform: scale(1); }
  50% { transform: scale(1.04); }
  100% { transform: scale(1); }
}

@keyframes fadeUp {
  from { opacity: 0; transform: translateY(8px) scale(0.99); }
  to { opacity: 1; transform: translateY(0) scale(1); }
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
    <div style="text-align: center; padding: 22px 12px 8px 12px;">
        <h1 style="margin: 0; font-size: 2.85rem; font-weight: 800;">🎙️ AI Voice Assistant</h1>
        <p style="margin-top: 12px; color: #4b5563; font-size: 1.05rem;">Talk to your data naturally</p>
    </div>
""", unsafe_allow_html=True)

st.markdown(
    """
    <div class="voice-shell">
      <div class="voice-orb">
        <svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2">
          <path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"></path>
          <path d="M19 10v2a7 7 0 0 1-14 0v-2"></path>
          <line x1="12" y1="19" x2="12" y2="23"></line>
          <line x1="8" y1="23" x2="16" y2="23"></line>
        </svg>
      </div>
      <div class="voice-sub">Cloud-safe assistant mode</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Why deployment broke (for maintainers):
# 1) `HTTPServer(('127.0.0.1', port))` runs inside Streamlit Cloud container, not in the end user's browser network.
# 2) Browser-side `fetch("http://127.0.0.1:PORT/execute")` targets the user's own machine, so it cannot reach server container localhost.
# 3) `api_port` can be None if no free port is found, which breaks fetch URLs.
# 4) Microphone access inside `components.html` iframe is inconsistent across browsers/security policies.
# 5) Running model-generated code via `exec()` is unsafe in production (remote code execution risk).
# This refactor removes all localhost networking and dynamic code execution.

st.info("Use text prompts for stable cloud deployment. Optional browser audio capture is available below.")

user_query = st.text_input(
    "Ask about your dataset",
    placeholder="e.g. Give me a summary, average sleep, stress level, or gender distribution",
)

audio_blob = st.audio_input("Optional: record voice note (browser-safe fallback)")

if audio_blob is not None:
    st.caption("Audio captured successfully. For reliability in cloud, analysis currently uses text prompts.")

if st.button("Analyze", use_container_width=True):
    response = safe_dataframe_answer(user_query, df_global)
    st.markdown(response)