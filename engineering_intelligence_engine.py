# ============================================
# TRIPLE BOT V3
# Engineering Intelligence Engine
# ============================================

def generate_engineering_intelligence(structural_validation):

    column_util = structural_validation.get("column_utilization", 0)
    soil_util = structural_validation.get("soil_utilization", 0)

    if column_util < 0.5 and soil_util < 0.5:
        recommendation = "STRUCTURE IS VERY SAFE — Foundation size can potentially be reduced."

    elif column_util < 0.8 and soil_util < 0.8:
        recommendation = "STRUCTURE IS SAFE — Design is within normal engineering limits."

    elif column_util < 1.0 and soil_util < 1.0:
        recommendation = "STRUCTURE NEAR LIMIT — Consider increasing foundation size."

    else:
        recommendation = "STRUCTURE UNSAFE — Redesign required."

    return {
        "recommendation": recommendation
    }
