import streamlit as st
from src.notes import show_research_notes
from src.findings import show_summary
st.set_page_config(
    page_title="Research Notebook",
    page_icon="📒",
    layout="wide"
)

st.title("📒 Research Notebook")

entry = show_research_notes()

st.divider()

show_summary(entry)