from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image
)
from reportlab.lib.enums import TA_CENTER
from datetime import datetime
import os


def generate_report(
    output_path,
    original_image,
    annotated_image,
    result,
    analysis_mode,
    surface_condition="Good"
):

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleCustom",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=22,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        "SubtitleCustom",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=11,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "HeadingCustom",
        parent=styles["Heading2"],
        fontSize=14,
        spaceBefore=12,
        spaceAfter=8
    )

    story = []

    # -------------------------------------------------
    # HEADER
    # -------------------------------------------------

    story.append(
        Paragraph(
            "⛏ GeoCore AI",
            title_style
        )
    )

    story.append(
        Paragraph(
            "Drill Core Analysis & Rock Mass Characterization Report",
            subtitle_style
        )
    )

    story.append(
        Paragraph(
            f"Generated: {datetime.now().strftime('%d %B %Y, %H:%M')}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 12))

    # -------------------------------------------------
    # ANALYSIS INFORMATION
    # -------------------------------------------------

    story.append(
        Paragraph(
            "Analysis Information",
            heading_style
        )
    )

    info_data = [
        ["Analysis Mode", analysis_mode],
        ["Core Pieces Detected", str(result["pieces"])],
        [
            "Detected Length",
            f'{result["total_detected_length"]:.2f} cm'
        ],
        [
            "Valid Length",
            f'{result["total_valid_length"]:.2f} cm'
        ],
        [
            "Average Piece Length",
            f'{result["average_piece_length"]:.2f} cm'
        ],
        [
            "Longest Piece",
            f'{result["maximum_piece_length"]:.2f} cm'
        ],
        [
            "Shortest Piece",
            f'{result["minimum_piece_length"]:.2f} cm'
        ],
        [
            "Fracture Count",
            str(result["fracture_count"])
        ],
        [
            "Fracture Density",
            f'{result["fracture_density"]:.2f}'
        ]
    ]

    table = Table(
        info_data,
        colWidths=[8 * cm, 8 * cm]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
            ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("PADDING", (0, 0), (-1, -1), 6),
        ])
    )

    story.append(table)

    # -------------------------------------------------
    # IMAGES
    # -------------------------------------------------

    story.append(
        Paragraph(
            "Image Analysis",
            heading_style
        )
    )

    if os.path.exists(original_image):

        img = Image(
            original_image,
            width=8 * cm,
            height=6 * cm
        )

        story.append(img)

    story.append(Spacer(1, 10))

    if os.path.exists(annotated_image):

        img = Image(
            annotated_image,
            width=8 * cm,
            height=6 * cm
        )

        story.append(img)

    # -------------------------------------------------
    # RQD
    # -------------------------------------------------

    story.append(
        Paragraph(
            "Rock Quality Designation",
            heading_style
        )
    )

    rqd_data = [
        [
            "Parameter",
            "Value"
        ],
        [
            "Estimated RQD",
            f'{result["estimated_rqd"]:.2f}%'
        ]
    ]

    if result.get("professional_rqd") is not None:

        rqd_data.append(
            [
                "Professional RQD",
                f'{result["professional_rqd"]:.2f}%'
            ]
        )

    if result.get("recovery") is not None:

        rqd_data.append(
            [
                "Core Recovery",
                f'{result["recovery"]:.2f}%'
            ]
        )

    rqd_data.append(
        [
            "Rock Quality",
            result["quality"]
        ]
    )

    rqd_table = Table(
        rqd_data,
        colWidths=[8 * cm, 8 * cm]
    )

    rqd_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("PADDING", (0, 0), (-1, -1), 6),
        ])
    )

    story.append(rqd_table)

    # -------------------------------------------------
    # GSI
    # -------------------------------------------------

    story.append(
        Paragraph(
            "AI-Assisted Geological Strength Index",
            heading_style
        )
    )

    gsi_data = [
    ["Parameter", "Value"],
    [
        "Estimated Structure",
        result["structure"]
    ],
    [
        "AI-Assisted GSI Range",
        f"{result['gsi_min']} – {result['gsi_max']}"
        if result["gsi_min"] is not None
        and result["gsi_max"] is not None
        else "Not Available"
    ],
    [
        "Representative GSI",
        str(result["gsi"])
        if result["gsi"] is not None
        else "Not Available"
    ],
    [
        "Joint Surface Condition",
        surface_condition
    ]
]

    gsi_table = Table(
        gsi_data,
        colWidths=[8 * cm, 8 * cm]
    )

    gsi_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("PADDING", (0, 0), (-1, -1), 6),
        ])
    )

    story.append(gsi_table)

    story.append(Spacer(1, 20))

    # -------------------------------------------------
    # DISCLAIMER
    # -------------------------------------------------

    story.append(
        Paragraph(
            "<b>Note:</b> GeoCore AI provides AI-assisted estimates "
            "based on image-derived measurements and user-provided "
            "field parameters. Results should be validated against "
            "field measurements and engineering judgement before "
            "use in engineering decisions.",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Developed at NIT Rourkela | Department of Mining Engineering",
            subtitle_style
        )
    )

    doc.build(story)

    return output_path