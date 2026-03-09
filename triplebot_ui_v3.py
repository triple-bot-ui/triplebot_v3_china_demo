import streamlit as st
import pandas as pd

from master_engine_v3 import run_structural_validation
from sensitivity_engine import run_sensitivity_analysis
from scenario_engine import run_scenario_exploration
from pre_bim_validation_engine import run_prebim_validation
from engineering_intelligence_engine import generate_engineering_intelligence
from triplebot_report_generator import generate_engineering_report


st.set_page_config(layout="wide")

# =========================================
# CHINA DEMO HEADER
# =========================================

st.title("TRIPLE BOT ENGINEERING SYSTEM")

st.subheader("Deterministic Structural Validation Platform")

st.info(
    "Engineering Validation Demonstration (GB Structural Engineering Concept)"
)

st.write(
    "Structural Load Modeling • Deterministic Validation • Engineering Decision Support"
)


# ================================
# INPUT PARAMETERS
# ================================

st.header("Input Parameters")

foundation_width = st.number_input(
    "Foundation Width (m)",
    value=2.0,
    step=0.1
)

foundation_length = st.number_input(
    "Foundation Length (m)",
    value=2.0,
    step=0.1
)

column_capacity = st.number_input(
    "Column Capacity (kN)",
    value=500.0,
    step=10.0
)

load_per_storey = st.number_input(
    "Load per Storey (kN)",
    value=120.0,
    step=10.0
)

number_of_storeys = st.number_input(
    "Number of Storeys",
    value=1,
    step=1
)

soil_capacity = st.number_input(
    "Soil Bearing Capacity (kN/m²)",
    value=200.0,
    step=10.0
)


# ================================
# RUN BUTTON
# ================================

if st.button("Run Deterministic Structural Validation"):

    foundation_width_m = float(foundation_width)
    foundation_length_m = float(foundation_length)

    total_load = load_per_storey * number_of_storeys
    design_load = total_load * 1.2

    st.header("Structural Load Model")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Load (kN)", round(total_load, 2))
    col2.metric("Design Load (kN)", round(design_load, 2))
    col3.metric("Load Factor", 1.2)


    # ================================
    # STRUCTURAL VALIDATION
    # ================================

    result = run_structural_validation(
        foundation_width_m,
        foundation_length_m,
        column_capacity,
        total_load,
        soil_capacity
    )

    st.header("Deterministic Structural Validation")

    if result["status"] == "SAFE":
        st.success("Status: SAFE")
    else:
        st.error("Status: FAIL")

    col1, col2 = st.columns(2)

    col1.metric("Column Utilization", result["column_utilization"])
    col2.metric("Column Margin (kN)", result["column_margin"])

    col1.metric("Soil Utilization", result["soil_utilization"])
    col2.metric("Soil Margin (kN)", result["soil_margin"])

    st.write("Governing Mode:", result["governing_mode"])


    # ================================
    # ENGINEERING DECISION
    # ================================

    intelligence = generate_engineering_intelligence(result)

    st.header("Engineering Decision")

    st.info(intelligence["recommendation"])


    # ================================
    # SENSITIVITY ANALYSIS
    # ================================

    sensitivity = run_sensitivity_analysis(
        load_per_storey,
        number_of_storeys,
        foundation_width_m,
        foundation_length_m,
        column_capacity,
        soil_capacity
    )

    st.header("Sensitivity Analysis")

    df_sensitivity = pd.DataFrame(sensitivity)
    st.dataframe(df_sensitivity)


    # ================================
    # SCENARIO EXPLORATION
    # ================================

    scenario = run_scenario_exploration(
        load_per_storey,
        number_of_storeys,
        foundation_width_m,
        foundation_length_m,
        column_capacity,
        soil_capacity
    )

    st.header("Scenario Exploration")

    df_scenario = pd.DataFrame(scenario)
    st.dataframe(df_scenario)


    # ================================
    # PRE-BIM VALIDATION
    # ================================

    prebim = run_prebim_validation(
        load_per_storey,
        number_of_storeys,
        foundation_width_m,
        foundation_length_m,
        column_capacity,
        soil_capacity
    )

    st.header("Pre-BIM Feasibility Validation")

    df_prebim = pd.DataFrame([prebim])
    st.dataframe(df_prebim)


    # ================================
    # REPORT GENERATION
    # ================================

    report_path = generate_engineering_report(
        result,
        intelligence,
        prebim
    )

    st.header("Download Engineering Validation Report")

    with open(report_path, "rb") as file:
        st.download_button(
            label="Download Engineering Report",
            data=file,
            file_name="triplebot_engineering_report.pdf",
            mime="application/pdf"
        )
