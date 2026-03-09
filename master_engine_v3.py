# ============================================
# TRIPLE BOT V3
# Master Structural Validation Engine
# ============================================

from sensitivity_engine import run_sensitivity_analysis
from scenario_engine import run_scenario_exploration
from pre_bim_validation_engine import run_prebim_validation
from engineering_intelligence_engine import generate_engineering_intelligence


# ============================================
# MAIN VALIDATION
# ============================================

def run_structural_validation(
    foundation_width,
    foundation_length,
    column_capacity,
    total_load,
    soil_capacity
):

    foundation_area = foundation_width * foundation_length

    soil_pressure = total_load / foundation_area

    column_utilization = total_load / column_capacity
    soil_utilization = soil_pressure / soil_capacity

    utilization_ratio = max(column_utilization, soil_utilization)

    if utilization_ratio <= 1.0:
        status = "SAFE"
    else:
        status = "FAIL"

    if soil_utilization > column_utilization:
        governing_mode = "SOIL"
    else:
        governing_mode = "COLUMN"

    column_margin = column_capacity - total_load
    soil_margin = soil_capacity - soil_pressure

    result = {
        "status": status,
        "column_utilization": round(column_utilization, 3),
        "soil_utilization": round(soil_utilization, 3),
        "utilization_ratio": round(utilization_ratio, 3),
        "governing_mode": governing_mode,
        "column_margin": round(column_margin, 2),
        "soil_margin": round(soil_margin, 2),
        "foundation_area": foundation_area,
        "soil_pressure": round(soil_pressure, 2)
    }

    return result


# ============================================
# MASTER ENGINE
# ============================================

def run_master_engine(
    foundation_width,
    foundation_length,
    column_capacity,
    load_per_storey,
    number_of_storeys,
    soil_capacity
):

    total_load = load_per_storey * number_of_storeys

    structural_validation = run_structural_validation(
        foundation_width,
        foundation_length,
        column_capacity,
        total_load,
        soil_capacity
    )

    sensitivity = run_sensitivity_analysis(
        foundation_width,
        foundation_length,
        column_capacity,
        load_per_storey,
        number_of_storeys,
        soil_capacity
    )

    scenario = run_scenario_exploration(
        foundation_width,
        foundation_length,
        column_capacity,
        load_per_storey,
        number_of_storeys,
        soil_capacity
    )

    prebim = run_prebim_validation(
        foundation_width,
        foundation_length,
        column_capacity,
        load_per_storey,
        number_of_storeys,
        soil_capacity
    )

    intelligence = generate_engineering_intelligence(structural_validation)

    return {
        "structural_validation": structural_validation,
        "sensitivity": sensitivity,
        "scenario": scenario,
        "prebim": prebim,
        "intelligence": intelligence
    }
