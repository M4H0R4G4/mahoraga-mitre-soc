def calculate_risk(techniques):
    score = 0

    for t in techniques:
        if t["detected"]:
            score += t["severity"]
        else:
            score += t["severity"] * 2  # penaliza falha de detecção

    if score <= 15:
        level = "Low"
    elif score <= 30:
        level = "Medium"
    else:
        level = "High"

    return score, level
