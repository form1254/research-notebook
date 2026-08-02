import streamlit as st


def show_summary(entry):

    st.subheader("Research Summary")

    st.markdown(f"### {entry['title']}")

    st.write("**Assumptions**")
    st.write(entry["assumptions"])

    st.write("**Observations**")
    st.write(entry["observations"])

    st.write("**Conclusions**")
    st.write(entry["conclusions"])