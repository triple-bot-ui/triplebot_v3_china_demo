# ============================================
# TRIPLE BOT V3
# Pre-BIM Validation Engine
# ============================================

def run_prebim_validation(
    load_per_storey,
    number_of_storeys,
    foundation_width,
    foundation_length,
    column_capacity,
    soil_capacity
):

    # total load
    total_load = load_per_storey * number_of_storeys

    # foundation area
    foundation_area = foundation_width * foundation_length

    # soil pressure
    soil_pressure = total_load / foundation_area

    # required foundation area
    required_area = total_load / soil_capacity

    # utilization
    utilization = soil_pressure / soil_capacity

    if utilization <= 1.0:
        status = "PASS"
    else:
        status = "FAIL"

    result = {
        "total_load": round(total_load, 2),
        "foundation_area": round(foundation_area, 3),
        "soil_pressure": round(soil_pressure, 3),
        "required_area": round(required_area, 3),
        "utilization": round(utilization, 3),
        "status": status
    }

    return result
