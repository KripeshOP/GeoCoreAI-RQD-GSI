def calculate_rqd(
    total_detected_length,
    total_valid_length,
    analysis_mode="Estimated RQD (Fast)",
    run_length=None
):

    # -----------------------------------------
    # No Core Detected
    # -----------------------------------------

    if total_detected_length <= 0:

        return {

            "estimated_rqd": 0,
            "professional_rqd": None,
            "recovery": None,
            "quality": "No Core Detected"

        }

    # -----------------------------------------
    # Estimated RQD
    # -----------------------------------------

    estimated_rqd = (
        total_valid_length /
        total_detected_length
    ) * 100

    estimated_rqd = min(estimated_rqd, 100)

    # -----------------------------------------
    # Professional RQD
    # -----------------------------------------

    professional_rqd = None
    recovery = None

    if (
        analysis_mode == "Professional RQD (Field Mode)"
        and run_length is not None
        and run_length > 0
    ):

        # Convert run length from metres to centimetres
        run_length_cm = run_length * 100

        professional_rqd = (
            total_valid_length /
            run_length_cm
        ) * 100

        professional_rqd = min(professional_rqd, 100)

        recovery = (
            total_detected_length /
            run_length_cm
        ) * 100

        recovery = min(recovery, 100)

    # -----------------------------------------
    # Quality Classification
    # -----------------------------------------

    if analysis_mode == "Professional RQD (Field Mode)" and professional_rqd is not None:

        rqd_value = professional_rqd

    else:

        rqd_value = estimated_rqd

    if rqd_value < 25:
        quality = "Very Poor"

    elif rqd_value < 50:
        quality = "Poor"

    elif rqd_value < 75:
        quality = "Fair"

    elif rqd_value < 90:
        quality = "Good"

    else:
        quality = "Excellent"

    # -----------------------------------------
    # Return Results
    # -----------------------------------------

    return {

        "estimated_rqd": round(
            estimated_rqd,
            2
        ),

        "professional_rqd": (
            round(professional_rqd, 2)
            if professional_rqd is not None
            else None
        ),

        "recovery": (
            round(recovery, 2)
            if recovery is not None
            else None
        ),

        "quality": quality

    }


# -----------------------------------------
# Testing
# -----------------------------------------

if __name__ == "__main__":

    result = calculate_rqd(

        total_detected_length=557.64,
        total_valid_length=412.60,

        analysis_mode="Professional RQD (Field Mode)",

        run_length=6

    )

    print(result)