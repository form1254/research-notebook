import streamlit as st


def show_research_notes():

    st.subheader("Research Entry")

    title = st.text_input(
        "Experiment Title"
    )

    assumptions = st.text_area(
        "Assumptions"
    )

    observations = st.text_area(
        "Observations"
    )

    conclusions = st.text_area(
        "Conclusions"
    )

    return {
        "title": title,
        "assumptions": assumptions,
        "observations": observations,
        "conclusions": conclusions
    }