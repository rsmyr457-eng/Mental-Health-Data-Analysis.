# Workplace Mental Health Dashboard

A multi-page Streamlit application for exploring workplace mental health data with interactive charts, filters, and an AI voice assistant.

## Overview

This project analyzes employee well-being patterns using a cleaned dataset (`mental_health_cleaned.csv`).  
The app is designed as a dashboard with multiple pages to help users explore:

- General employee demographics and work patterns
- Deep insights into trauma, loneliness, and digital habits
- Key summary metrics and dataset feature descriptions
- Voice-driven AI interaction for asking questions about the dataset

## Pages

- `Home.py`  
  Main landing page with high-level metrics, project introduction, and feature table.

- `pages/general_statistic.py`  
  General statistics page with filters (age, gender) and visual summaries (histograms, pie charts, bars).

- `pages/Deep_insight&correlation.py`  
  Deep analysis page for hidden patterns and correlations across mental health indicators.

- `pages/voice_assistent.py`  
  AI voice assistant page that connects speech interaction with data analysis.

## Tech Stack

- **Python**
- **Streamlit**
- **Pandas**
- **Plotly Express**
- **HTML/CSS (embedded in Streamlit markdown/components)**

## Project Structure

```text
project analysis/
├── Home.py
├── mental_health_cleaned.csv
├── pages/
│   ├── general_statistic.py
│   ├── Deep_insight&correlation.py
│   └── voice_assistent.py
└── README.md
```

## Setup

1. Clone or download this project.
2. Ensure Python 3.9+ is installed.
3. Install dependencies:

```bash
pip install streamlit pandas plotly
```

## Run the App

From the project root:

```bash
streamlit run Home.py
```

Then open the local URL shown in your terminal (usually `http://localhost:8501`).

## Data

The app expects:

- `mental_health_cleaned.csv` in the project root.

If the file is missing, the app will show an error message on relevant pages.

## Notes

- The dashboard uses cached loading for faster performance (`@st.cache_data`).
- The voice assistant page includes an internal local HTTP server for executing safe dataframe queries.
- UI styling is implemented with custom CSS blocks for a modern dashboard experience.

## Future Improvements

- Add export options (CSV/PDF snapshots)
- Add model-driven prediction page
- Add authentication for multi-user deployment
- Deploy to Streamlit Community Cloud or a private server
