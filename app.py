import os
import streamlit as st
from src.pipeline import analyze
from src.pdf_report import generate_report

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="GeoCore AI",
    page_icon="⛏️",
    layout="wide"
)

# =====================================================
# LOAD CSS
# =====================================================

with open("styles.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("⛏️ GeoCore AI")

st.sidebar.markdown("---")

st.sidebar.subheader("AI Model")

st.sidebar.write("YOLO11")

st.sidebar.write("Vision-Based Core Detection")

st.sidebar.markdown("---")

st.sidebar.subheader("Default Parameters")

st.sidebar.write("Confidence : 0.25")

st.sidebar.write("IoU : 0.40")

st.sidebar.markdown("---")

st.sidebar.subheader("Developer")
st.sidebar.write("Kripesh Kumar Karmakar")


st.sidebar.write("Department of Mining Engineering")

st.sidebar.write("NIT Rourkela")

st.sidebar.markdown("---")

st.sidebar.info(
    """
GeoCore AI v2.1

✔ Core Detection

✔ Estimated RQD

✔ Professional RQD

✔ AI-Assisted GSI
"""
)

# =====================================================
# TITLE
# =====================================================

st.title("⛏️ GeoCore AI")

st.markdown(
"""
<h3 style='text-align:center;'>
AI-Powered Rock Mass Characterization Platform
</h3>
""",
unsafe_allow_html=True
)

st.markdown("---")

# =====================================================
# ANALYSIS MODE
# =====================================================

st.subheader("Analysis Mode")

analysis_mode = st.radio(
    "",
    [
        "Estimated RQD (Fast)",
        "Professional RQD (Field Mode)"
    ],
    horizontal=True
)

# =====================================================
# PROFESSIONAL PARAMETERS
# =====================================================

run_length = None
core_diameter = 5.47
orientation = "Horizontal"

surface_condition = "Good"

if analysis_mode == "Professional RQD (Field Mode)":

    st.markdown("### Field Parameters")

    left, right = st.columns(2)

    with left:

        run_length = st.number_input(
            "Drill Run Length (m)",
            min_value=0.1,
            value=1.5,
            step=0.1
        )

        diameter = st.selectbox(
            "Core Diameter",
            [
                "NX",
                "BX",
                "HQ",
                "PQ",
                "Custom"
            ]
        )

        surface_condition = st.selectbox(
            "Joint Surface Condition",
            [
                "Very Good",
                "Good",
                "Fair",
                "Poor",
                "Very Poor"
            ]
        )

    with right:

        orientation = st.selectbox(
            "Photo Orientation",
            [
                "Horizontal",
                "Vertical"
            ]
        )

        if diameter == "NX":

            core_diameter = 5.47

        elif diameter == "BX":

            core_diameter = 4.36

        elif diameter == "HQ":

            core_diameter = 6.35

        elif diameter == "PQ":

            core_diameter = 8.50

        else:

            core_diameter = st.number_input(
                "Custom Diameter (cm)",
                min_value=1.0,
                value=5.47
            )

st.markdown("---")

# =====================================================
# IMAGE UPLOAD
# =====================================================

uploaded = st.file_uploader(
    "Upload Drill Core Tray Image",
    type=["jpg", "jpeg", "png"]
)
# =====================================================
# ANALYSIS
# =====================================================

if uploaded:

    os.makedirs("temp", exist_ok=True)

    image_path = "temp/input.jpg"

    with open(image_path, "wb") as f:
        f.write(uploaded.read())

    st.image(
        image_path,
        caption="Uploaded Drill Core Tray",
        use_container_width=True
    )

    st.markdown("")

    if st.button("🚀 Analyze Tray", use_container_width=True):

        with st.spinner("Running GeoCore AI..."):

            result = analyze(

                image_path=image_path,

                analysis_mode=analysis_mode,

                run_length=run_length,

                core_diameter=core_diameter,

                orientation=orientation,

                surface_condition=surface_condition

            )
            st.markdown("---")
            st.subheader("📄 Analysis Report")
            report_path = "temp/geocore_report.pdf"
            generate_report(
    output_path=report_path,
    original_image=image_path,
    annotated_image=result["annotated_image"],
    result=result,
    analysis_mode=analysis_mode,
    surface_condition=surface_condition
)
            with open(report_path, "rb") as pdf_file:
                st.download_button(
        label="📄 Download PDF Report",
        data=pdf_file,
        file_name="GeoCore_AI_Report.pdf",
        mime="application/pdf",
        use_container_width=True
    )

        st.success("Analysis Completed Successfully")

        st.markdown("---")

        # =====================================================
        # IMAGE RESULTS
        # =====================================================

        st.subheader("Detection Results")

        left, right = st.columns(2)

        with left:

            st.image(
                image_path,
                caption="Original Image",
                use_container_width=True
            )

        with right:

            st.image(
                result["annotated_image"],
                caption="Detected Core Pieces",
                use_container_width=True
            )

        st.markdown("---")

        # =====================================================
        # DETECTION STATISTICS
        # =====================================================

        st.subheader("Detection Statistics")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Detected Pieces",
            result["pieces"]
        )

        c2.metric(
            "Detected Length",
            f"{result['total_detected_length']:.2f} cm"
        )

        c3.metric(
            "Valid Length",
            f"{result['total_valid_length']:.2f} cm"
        )

        st.markdown("")

        c4, c5, c6 = st.columns(3)

        c4.metric(
            "Average Piece",
            f"{result['average_piece_length']:.2f} cm"
        )

        c5.metric(
            "Longest Piece",
            f"{result['maximum_piece_length']:.2f} cm"
        )

        c6.metric(
            "Fracture Density",
            f"{result['fracture_density']:.2f}"
        )

        st.markdown("---")
                # =====================================================
        # RQD ANALYSIS
        # =====================================================

        st.subheader("Rock Quality Designation (RQD)")

        if analysis_mode == "Estimated RQD (Fast)":

            r1, r2 = st.columns(2)

            r1.metric(
                "Estimated RQD",
                f"{result['estimated_rqd']:.2f}%"
            )

            quality = result["quality"]

            if quality == "Excellent":
                icon = "🟢"

            elif quality == "Good":
                icon = "🟡"

            elif quality == "Fair":
                icon = "🟠"

            elif quality == "Poor":
                icon = "🔴"

            else:
                icon = "⚫"

            r2.metric(
                "Rock Quality",
                f"{icon} {quality}"
            )

        else:

            r1, r2, r3 = st.columns(3)

            r1.metric(
                "Professional RQD",
                f"{result['professional_rqd']:.2f}%"
            )

            r2.metric(
                "Core Recovery",
                f"{result['recovery']:.2f}%"
            )

            quality = result["quality"]

            if quality == "Excellent":
                icon = "🟢"

            elif quality == "Good":
                icon = "🟡"

            elif quality == "Fair":
                icon = "🟠"

            elif quality == "Poor":
                icon = "🔴"

            else:
                icon = "⚫"

            r3.metric(
                "Rock Quality",
                f"{icon} {quality}"
            )

        st.markdown("---")

        # =====================================================
        # AI-ASSISTED GSI
        # =====================================================

        st.subheader("AI-Assisted Geological Strength Index")

        g1, g2 = st.columns(2)
        g1.metric(
    "Estimated Structure",
    result["structure"]
)
        if (
    result["gsi_min"] is not None
    and result["gsi_max"] is not None
):
            g2.metric(
        "AI-Assisted GSI Range",
        f"{result['gsi_min']} – {result['gsi_max']}"
    )
        else:
            g2.metric(
        "AI-Assisted GSI",
        "Not Available"
    )
            if result["gsi"] is not None:
                st.info(
        f"""
        **Representative GSI:** {result["gsi"]}

        **Joint Surface Condition:** {surface_condition}

        The reported GSI is an AI-assisted estimate based on
        image-derived structural characteristics and the selected
        discontinuity surface condition.
        """
    )
            st.markdown("")
            st.info(
            f"""
**Joint Surface Condition**

{surface_condition}

---

The GSI shown above is an **AI-assisted estimate**.

GeoCore AI estimates the **rock mass structure**
from drill core fragmentation and combines it
with the selected **joint surface condition**
to estimate the Geological Strength Index.
"""
        )

        st.markdown("---")

        # =====================================================
        # EXTRA STATISTICS
        # =====================================================

        st.subheader("Additional Statistics")

        s1, s2, s3 = st.columns(3)

        s1.metric(
            "Pieces >10 cm",
            result["pieces_over_10cm"]
        )

        s2.metric(
            "Fracture Count",
            result["fracture_count"]
        )

        s3.metric(
            "Shortest Piece",
            f"{result['minimum_piece_length']:.2f} cm"
        )

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "GeoCore AI v2.1 | Developed at NIT Rourkela | Department of Mining Engineering"
)
