# ============================================
# TRIPLE BOT V3
# Scenario Exploration Engine
# ============================================

def run_scenario_exploration(
    load_per_storey,
    number_of_storeys,
    foundation_width,
    foundation_length,
    column_capacity,
    soil_capacity
):

    results = []

    foundation_area = foundation_width * foundation_length
    base_total_load = load_per_storey * number_of_storeys

    scenarios = {
        "LOW_LOAD": 0.8,
        "BASE_LOAD": 1.0,
        "HIGH_LOAD": 1.2
    }

    for name, factor in scenarios.items():

        total_load = base_total_load * factor

        soil_pressure = total_load / foundation_area

        column_util = total_load / column_capacity
        soil_util = soil_pressure / soil_capacity

        if soil_util > column_util:
            governing = "SOIL"
        else:
            governing = "COLUMN"

        if column_util <= 1.0 and soil_util <= 1.0:
            status = "SAFE"
        else:
            status = "FAIL"

        results.append({
            "scenario": name,
            "total_load": round(total_load, 2),
            "column_utilization": round(column_util, 3),
            "soil_utilization": round(soil_util, 3),
            "governing_mode": governing,
            "status": status
        })

    return results
