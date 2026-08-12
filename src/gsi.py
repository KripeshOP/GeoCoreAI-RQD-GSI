"""
GeoCore AI
AI-Assisted Geological Strength Index (GSI)

This module provides a transparent, engineering-oriented
GSI estimation framework based on:

1. Rock-mass structure / blockiness
2. Discontinuity surface condition

The image-processing system supplies structural indicators.
The user supplies geological surface-condition observations.

IMPORTANT:
This is an AI-assisted estimate and should be validated
against expert geological assessment before engineering use.
"""


# ============================================================
# STRUCTURE CLASSIFICATION
# ============================================================

def classify_structure(
    average_piece_length,
    pieces_over_10cm,
    total_pieces,
    fracture_density
):
    """
    Estimate the apparent rock-mass structure from
    drill-core fragmentation characteristics.

    This is an image-derived structural indicator,
    NOT a direct replacement for field GSI assessment.
    """

    if total_pieces <= 0:
        return "No Core Detected"

    # Percentage of detected pieces longer than 10 cm
    proportion_over_10cm = (
        pieces_over_10cm / total_pieces
    ) * 100

    # --------------------------------------------------------
    # Structural interpretation
    # --------------------------------------------------------

    if (
        average_piece_length >= 30
        and proportion_over_10cm >= 70
        and fracture_density < 5
    ):

        return "Blocky / Massive"

    elif (
        average_piece_length >= 20
        and proportion_over_10cm >= 55
        and fracture_density < 8
    ):

        return "Blocky"

    elif (
        average_piece_length >= 12
        and proportion_over_10cm >= 35
        and fracture_density < 12
    ):

        return "Very Blocky"

    elif (
        average_piece_length >= 6
        and fracture_density < 20
    ):

        return "Blocky / Disturbed"

    else:

        return "Disintegrated"


# ============================================================
# STRUCTURE RATING
# ============================================================

def structure_rating(structure):
    """
    Convert the qualitative structural category into
    an ordinal structural rating.

    Higher value = better interlocking / blockiness.
    """

    ratings = {

        "Blocky / Massive": 5,

        "Blocky": 4,

        "Very Blocky": 3,

        "Blocky / Disturbed": 2,

        "Disintegrated": 1,

        "No Core Detected": 0

    }

    return ratings.get(
        structure,
        0
    )


# ============================================================
# SURFACE CONDITION RATING
# ============================================================

def surface_condition_rating(surface_condition):

    """
    Convert user geological observation into an
    ordinal surface-condition rating.

    Higher value = better discontinuity condition.
    """

    ratings = {

        "Very Good": 5,

        "Good": 4,

        "Fair": 3,

        "Poor": 2,

        "Very Poor": 1

    }

    return ratings.get(
        surface_condition,
        0
    )


# ============================================================
# GSI RANGE
# ============================================================

def estimate_gsi_range(
    structure,
    surface_condition
):
    """
    Return a conservative GSI range based on the
    structural category and discontinuity condition.

    The range is intentionally broader than a single
    point estimate because GSI assessment contains
    geological uncertainty.
    """

    structure_ranges = {

        "Blocky / Massive": {
            "Very Good": (75, 90),
            "Good": (65, 85),
            "Fair": (55, 75),
            "Poor": (45, 65),
            "Very Poor": (35, 55)
        },

        "Blocky": {
            "Very Good": (65, 80),
            "Good": (55, 70),
            "Fair": (45, 60),
            "Poor": (35, 50),
            "Very Poor": (25, 40)
        },

        "Very Blocky": {
            "Very Good": (55, 70),
            "Good": (45, 60),
            "Fair": (35, 50),
            "Poor": (25, 40),
            "Very Poor": (15, 30)
        },

        "Blocky / Disturbed": {
            "Very Good": (45, 60),
            "Good": (35, 50),
            "Fair": (25, 40),
            "Poor": (15, 30),
            "Very Poor": (10, 20)
        },

        "Disintegrated": {
            "Very Good": (30, 45),
            "Good": (25, 40),
            "Fair": (20, 35),
            "Poor": (10, 25),
            "Very Poor": (5, 15)
        }
    }

    if structure not in structure_ranges:
        return None

    if surface_condition not in structure_ranges[structure]:
        return None

    return structure_ranges[
        structure
    ][
        surface_condition
    ]


# ============================================================
# COMPLETE GSI ESTIMATION
# ============================================================

def estimate_gsi(
    average_piece_length,
    pieces_over_10cm,
    total_pieces,
    fracture_density,
    surface_condition
):
    """
    Complete AI-assisted GSI estimation.

    Returns:
        structure
        structure_rating
        surface_rating
        gsi_min
        gsi_max
        gsi_representative
    """

    structure = classify_structure(

        average_piece_length=
            average_piece_length,

        pieces_over_10cm=
            pieces_over_10cm,

        total_pieces=
            total_pieces,

        fracture_density=
            fracture_density
    )

    if structure == "No Core Detected":

        return {

            "structure":
                "No Core Detected",

            "structure_rating":
                0,

            "surface_rating":
                0,

            "gsi_min":
                None,

            "gsi_max":
                None,

            "gsi_representative":
                None

        }

    s_rating = structure_rating(
        structure
    )

    c_rating = surface_condition_rating(
        surface_condition
    )

    gsi_range = estimate_gsi_range(
        structure,
        surface_condition
    )

    if gsi_range is None:

        return {

            "structure":
                structure,

            "structure_rating":
                s_rating,

            "surface_rating":
                c_rating,

            "gsi_min":
                None,

            "gsi_max":
                None,

            "gsi_representative":
                None

        }

    gsi_min, gsi_max = gsi_range

    representative_gsi = (
        gsi_min + gsi_max
    ) / 2

    return {

        "structure":
            structure,

        "structure_rating":
            s_rating,

        "surface_rating":
            c_rating,

        "gsi_min":
            gsi_min,

        "gsi_max":
            gsi_max,

        "gsi_representative":
            round(
                representative_gsi,
                1
            )

    }


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    result = estimate_gsi(

        average_piece_length=18,

        pieces_over_10cm=30,

        total_pieces=45,

        fracture_density=7,

        surface_condition="Good"

    )

    print("\nGeoCore AI - GSI Test\n")

    for key, value in result.items():

        print(
            f"{key}: {value}"
        )