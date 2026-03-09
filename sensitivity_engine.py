# ============================================
# TRIPLE BOT V3
# Sensitivity Analysis Engine
# ============================================

def run_sensitivity_analysis(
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

    load_factors = [0.6, 0.8, 1.0, 1.2, 1.4]
    soil_factors = [0.8, 1.0, 1.2, 1.4, 1.6]

    for lf in load_factors:
        for sf in soil_factors:

            total_load = base_total_load * lf
            soil_cap = soil_capacity * sf

            soil_pressure = total_load / foundation_area

            column_util = total_load / column_capacity
            soil_util = soil_pressure / soil_cap

            if soil_util > column_util:
                governing = "SOIL"
            else:
                governing = "COLUMN"

            results.append({
                "load": round(total_load, 2),
                "soil_capacity": round(soil_cap, 2),
                "column_utilization": round(column_util, 3),
                "soil_utilization": round(soil_util, 3),
                "governing_mode": governing
            })

    return results
