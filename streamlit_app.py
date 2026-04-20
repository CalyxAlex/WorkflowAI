import streamlit as st

st.set_page_config(page_title="WorkflowAI", layout="centered")
st.title("WorkflowAI")
st.caption("Beskriv en arbejdsgang og få et forslag til automatisering")

prompt = st.text_area("Beskriv arbejdsgang", placeholder="F.eks. Valider internetfakturaer for medarbejdere")

if st.button("Generer forslag"):
    if prompt:
        st.session_state["show_proposal"] = True
        st.session_state["prompt"] = prompt

if st.session_state.get("show_proposal"):
    st.divider()
    st.subheader("Forslag til arbejdsgang")

if st.session_state.get("show_proposal"):
    st.divider()
    st.subheader("Forslag til workflow")

    steps = [
        "Modtag liste af regninger fra bruger",
        "Slå medarbejder op i HR-database",
        "Tjek ansættelsesstatus for regningsperiode",
        "Godkend eller afvis hver regning",
        "Send notifikation til bruger med resultat",
    ]

    for i, step in enumerate(steps, 1):
        st.markdown(f"**{i}.** {step}")

    st.divider()
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Godkend", type="primary", use_container_width=True):
            st.success("Workflow godkendt — agenter starter...")

    with col2:
        if st.button("Afvis", use_container_width=True):
            st.session_state["show_proposal"] = False
            st.session_state["rejected"] = True
            st.rerun()

if st.session_state.get("rejected"):
    st.warning("Forslag afvist — skriv en ny prompt eller juster beskrivelsen.")
    st.session_state["rejected"] = False