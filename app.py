import streamlit as st
from PIL import Image

from med_db import MED_DB
from risk_engine import find_medicine, check_interactions, calculate_risk
from ocr_utils import extract_text, parse_medicines_with_llm
from symptom import rule_based_symptom, ai_symptom_explanation


st.set_page_config(page_title="MedSafe AI", layout="wide")

st.title("💊 MedSafe AI – Intelligent Medicine Safety Assistant")

tabs = st.tabs([
    "Medicine Interaction Checker",
    "Prescription OCR",
    "Symptom & Doubt Solver",
    "Side-Effect Monitor",
    "Emergency Risk Predictor"
])

# ---------------- TAB 1 ----------------

with tabs[0]:

    med_input = st.text_input("Enter medicines (comma separated)", key="interaction_input")

    if st.button("Check Interaction", key="interaction_btn"):

        meds = []
        detected = []

        for m in med_input.split(","):

            med = find_medicine(m.strip())

            if med:
                meds.append(med)
                detected.append(med)

        if detected:
            st.success(f"Detected medicines: {', '.join(detected)}")
        else:
            st.warning("No valid medicines detected")

        if len(meds) >= 2:

            warnings = check_interactions(meds)

            if warnings:
                st.error(warnings)
            else:
                st.success("No interaction detected")


# ---------------- TAB 2 ----------------

with tabs[1]:

    file = st.file_uploader("Upload prescription image", key="ocr_upload")

    if file:

        image = Image.open(file)

        st.image(image)

        if st.button("Analyze Prescription", key="ocr_btn"):

            text = extract_text(image)

            st.subheader("Raw OCR Text")

            st.code(text)

            data = parse_medicines_with_llm(text)

            st.subheader("Detected Medicines")

            st.json(data)


# ---------------- TAB 3 ----------------

with tabs[2]:

    symptom_input = st.text_area("Describe your symptom", key="symptom_input")

    if st.button("Analyze Symptom", key="symptom_btn"):

        rule = rule_based_symptom(symptom_input)

        st.success(rule)

        ai = ai_symptom_explanation(symptom_input)

        st.info(ai)


# ---------------- TAB 4 ----------------

with tabs[3]:

    age = st.number_input("Age", min_value=1, key="age_side")

    meds_input = st.text_input("Medicines taken", key="side_meds")

    if st.button("Check Side Effects", key="side_btn"):

        meds = [find_medicine(m.strip()) for m in meds_input.split(",")]

        meds = [m for m in meds if m]

        if meds:

            for m in meds:

                if m in MED_DB:

                    st.warning(f"Possible side effects of {m}: {MED_DB[m]['side_effects']}")

        else:

            st.warning("No valid medicines detected")


# ---------------- TAB 5 ----------------

with tabs[4]:

    age = st.number_input("Enter age", min_value=1, key="age_risk")

    meds_input = st.text_input("Medicines taken", key="risk_meds")

    if st.button("Calculate Risk", key="risk_btn"):

        meds = [find_medicine(m.strip()) for m in meds_input.split(",")]

        meds = [m for m in meds if m]

        risk, warnings = calculate_risk(age, meds)

        st.metric("Risk Score (%)", risk)

        if warnings:

            st.error(warnings)