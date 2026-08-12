from src.crop_pieces import crop_pieces
from src.measure_cv import measure
from src.rqd import calculate_rqd
from src.gsi import estimate_gsi


def analyze(
    image_path,
    analysis_mode="Estimated RQD (Fast)",
    run_length=None,
    core_diameter=5.47,
    orientation="Horizontal",
    surface_condition="Good"
):

    # =====================================================
    # STEP 1 - CORE DETECTION AND CROPPING
    # =====================================================

    crop_result = crop_pieces(
        image_path
    )

    # =====================================================
    # STEP 2 - CORE MEASUREMENT
    # =====================================================

    measurement = measure(
        folder="output/pieces",
        core_diameter=core_diameter
    )

    # =====================================================
    # STEP 3 - RQD AND CORE RECOVERY
    # =====================================================

    rqd = calculate_rqd(
        total_detected_length=measurement[
            "total_detected_length"
        ],

        total_valid_length=measurement[
            "total_valid_length"
        ],

        analysis_mode=analysis_mode,

        run_length=run_length
    )

    # =====================================================
    # STEP 4 - AI-ASSISTED GSI
    # =====================================================

    gsi = estimate_gsi(

        average_piece_length=measurement[
            "average_piece_length"
        ],

        pieces_over_10cm=measurement[
            "pieces_over_10cm"
        ],

        total_pieces=measurement[
            "pieces"
        ],

        fracture_density=measurement[
            "fracture_density"
        ],

        surface_condition=surface_condition
    )

    # =====================================================
    # STEP 5 - RETURN COMPLETE ANALYSIS
    # =====================================================

    return {

        # -------------------------------------------------
        # Detection
        # -------------------------------------------------

        "detections":
            crop_result["detections"],

        "annotated_image":
            crop_result["annotated_image"],

        # -------------------------------------------------
        # Core Measurements
        # -------------------------------------------------

        "pieces":
            measurement["pieces"],

        "total_detected_length":
            measurement["total_detected_length"],

        "total_valid_length":
            measurement["total_valid_length"],

        "average_piece_length":
            measurement["average_piece_length"],

        "maximum_piece_length":
            measurement["maximum_piece_length"],

        "minimum_piece_length":
            measurement["minimum_piece_length"],

        "pieces_over_10cm":
            measurement["pieces_over_10cm"],

        "fracture_count":
            measurement["fracture_count"],

        "fracture_density":
            measurement["fracture_density"],

        # -------------------------------------------------
        # RQD
        # -------------------------------------------------

        "estimated_rqd":
            rqd["estimated_rqd"],

        "professional_rqd":
            rqd["professional_rqd"],

        "recovery":
            rqd["recovery"],

        "quality":
            rqd["quality"],

        # -------------------------------------------------
        # Input Parameters
        # -------------------------------------------------

        "run_length":
            run_length,

        "core_diameter":
            core_diameter,

        "orientation":
            orientation,

        "surface_condition":
            surface_condition,

        # -------------------------------------------------
        # GSI
        # -------------------------------------------------

        "structure":
            gsi["structure"],

        "structure_rating":
            gsi["structure_rating"],

        "surface_rating":
            gsi["surface_rating"],

        "gsi_min":
            gsi["gsi_min"],

        "gsi_max":
            gsi["gsi_max"],

        "gsi":
            gsi["gsi_representative"]

    }


# =====================================================
# DIRECT TEST
# =====================================================

if __name__ == "__main__":

    result = analyze(

        image_path="temp/input.jpg",

        analysis_mode="Professional RQD (Field Mode)",

        run_length=1.5,

        core_diameter=5.47,

        orientation="Horizontal",

        surface_condition="Good"
    )

    print(
        "\n========== GEOCORE AI PIPELINE OUTPUT ==========\n"
    )

    for key, value in result.items():

        print(
            f"{key} : {value}"
        )