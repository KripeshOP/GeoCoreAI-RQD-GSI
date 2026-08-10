import os
import streamlit as st

from src.pipeline import analyze



st.set_page_config(
    page_title="GeoCore AI",
    page_icon="⛏️",
    layout="wide"
)



with open("styles.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )



st.sidebar.title("GeoCore AI")

st.sidebar.markdown("---")

st.sidebar.write("**Model** : YOLO11")

st.sidebar.write("**Core Type** : NX")

st.sidebar.write("**Confidence** : 0.65")

st.sidebar.write("**IoU** : 0.40")

st.sidebar.markdown("---")

st.sidebar.write("NIT Rourkela")

st.sidebar.write("Mining Engineering")



st.title("⛏ GeoCore AI")

st.markdown(
"<h3 style='text-align:center;'>Automated Drill Core Analysis System</h3>",
unsafe_allow_html=True
)

st.markdown("---")



uploaded = st.file_uploader(
    "Upload Drill Core Tray Image",
    type=["jpg","jpeg","png"]
)

if uploaded:

    os.makedirs("temp",exist_ok=True)

    image_path="temp/input.jpg"

    with open(image_path,"wb") as f:

        f.write(uploaded.read())

    if st.button("Analyze Tray"):

        with st.spinner("Running AI Analysis..."):

            result = analyze(image_path)

        st.success("Analysis Completed")

        st.markdown("---")

        col1,col2=st.columns(2)

        with col1:

            st.image(
                image_path,
                caption="Original Image",
                use_container_width=True
            )

        with col2:

            st.image(
                result["annotated_image"],
                caption="AI Detection",
                use_container_width=True
            )

        st.markdown("---")

        c1,c2,c3=st.columns(3)

        c1.metric(
            "Detected Pieces",
            result["pieces"]
        )

        c2.metric(
            "Detected Length",
            f'{result["total_detected_length"]:.2f} cm'
        )

        c3.metric(
            "Valid Length",
            f'{result["total_valid_length"]:.2f} cm'
        )

        st.markdown("---")

        c4,c5=st.columns(2)

        c4.metric(
            "Estimated RQD",
            f'{result["estimated_rqd"]:.2f}%'
        )

        quality=result["quality"]

        color="🟠"

        if quality=="Excellent":
            color="🟢"

        elif quality=="Good":
            color="🟡"

        elif quality=="Poor":
            color="🔴"

        c5.metric(
            "Rock Quality",
            f"{color} {quality}"
        )

st.markdown("---")

st.caption(
    "Developed at NIT Rourkela | Department of Mining Engineering"
)