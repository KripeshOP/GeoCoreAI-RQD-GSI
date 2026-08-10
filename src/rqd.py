def calculate_rqd(total_detected_length, total_valid_length):

    if total_detected_length == 0:
        return {
            "estimated_rqd": 0,
            "quality": "No Core Detected"
        }

    estimated_rqd = (total_valid_length / total_detected_length) * 100

    if estimated_rqd < 25:
        quality = "Very Poor"
    elif estimated_rqd < 50:
        quality = "Poor"
    elif estimated_rqd < 75:
        quality = "Fair"
    elif estimated_rqd < 90:
        quality = "Good"
    else:
        quality = "Excellent"

    return {
        "estimated_rqd": round(estimated_rqd, 2),
        "quality": quality
    }