# ⛏️ GeoCoreAI — RQD & GSI
![image alt](https://github.com/KripeshOP/GeoCoreAI-RQD-GSI/blob/524e98a88de1cedf8e75588264fb0c59fcb91311/Screenshot%202026-08-12%20110331.png)


### AI-Assisted Drill Core Analysis, RQD Estimation & GSI Characterization

GeoCoreAI is a computer-vision-based drill core analysis system developed for automated analysis of drill-core tray images.

The system combines a custom-trained **YOLO11 object detection model** with **OpenCV-based image processing** to detect individual core pieces, estimate their lengths, calculate vision-based RQD, estimate core recovery, and provide an AI-assisted Geological Strength Index (GSI) range.

The application is implemented as an interactive **Streamlit web application** and can generate a downloadable PDF analysis report.

> **Developed at the National Institute of Technology Rourkela, Department of Mining Engineering.**

---

## 🚀 Key Features
![image alt](https://github.com/KripeshOP/GeoCoreAI-RQD-GSI/blob/3b2a626242e992dda54c8b89990bf10aee251f59/Screenshot%202026-08-12%20110346.png)
### 🔍 Automated Core-Piece Detection
![image alt](https://github.com/KripeshOP/GeoCoreAI-RQD-GSI/blob/1e50fe49200703d2d1bbfb2915f3db6cab4e2ec4/Screenshot%202026-08-12%20110403.png)

A custom-trained YOLO11 model detects individual drill-core pieces from tray images.

The detection pipeline includes:

- YOLO11 inference
- Confidence-based filtering
- Duplicate detection suppression
- Bounding-box filtering
- Automatic core-piece cropping

---

### 📏 Computer-Vision-Based Length Measurement

Detected core pieces are processed using OpenCV.

The system estimates:

- Individual core-piece length
- Total detected core length
- Average piece length
- Maximum piece length
- Minimum piece length
- Number of pieces ≥ 10 cm

Core diameter can be specified to provide a pixel-to-centimetre scale.

Supported standard core diameters include:

| Core Type | Diameter |
|-----------|----------|
| BX | 4.36 cm |
| NX | 5.47 cm |
| HQ | 6.35 cm |
| PQ | 8.50 cm |

A custom diameter can also be supplied.

---

## 📊 RQD Analysis

GeoCoreAI provides two analysis modes:

### Estimated RQD — Fast Mode

A vision-based RQD estimate is calculated from the detected core pieces.

The system identifies pieces meeting the conventional **10 cm threshold** and compares their detected length with the total detected core length.

### Professional RQD — Field Mode

The user can provide:

- Drill run length
- Core diameter
- Photo orientation

This allows the application to incorporate field parameters into the analysis.

> The system is intended as an AI-assisted measurement and estimation tool. Engineering RQD assessment should be validated against physical core measurements and field records.

---

## 🌍 AI-Assisted GSI

GeoCoreAI also provides an **AI-assisted Geological Strength Index assessment**.

The GSI module considers image-derived structural indicators such as:

- Average core-piece length
- Number of pieces ≥ 10 cm
- Total detected pieces
- Fracture density

The user additionally provides the discontinuity surface-condition assessment.

The system produces:

- Estimated structural condition
- Structural rating
- Surface-condition rating
- GSI range
- Representative GSI value

### Example

```text
Estimated Structure:
Blocky / Disturbed

GSI Range:
45 – 60

Representative GSI:
52.5
The GSI result is intentionally presented as a range rather than as an artificially precise single value.

Important: The GSI module is an AI-assisted preliminary characterization tool and is not intended to replace geological or geotechnical field assessment.

📄 Automated PDF Report

After analysis, GeoCoreAI can generate a downloadable PDF report containing:

Original tray image
AI detection image
Detected core-piece count
Total detected length
Valid core length
Average piece length
Maximum piece length
Minimum piece length
Fracture statistics
Estimated RQD
Professional RQD, when applicable
Core recovery
Rock-quality classification
Estimated structural condition
GSI range
Representative GSI
Surface-condition assessment
Analysis date and time
Engineering-use disclaimer
🖥️ Application Workflow
                 Drill Core Tray Image
                         │
                         ▼
                  YOLO11 Detection
                         │
                         ▼
                Detection Filtering
                         │
                         ▼
               Duplicate Suppression
                         │
                         ▼
                 Core Piece Cropping
                         │
                         ▼
              OpenCV Length Measurement
                         │
             ┌───────────┴───────────┐
             ▼                       ▼
          RQD Analysis          GSI Analysis
             │                       │
             └───────────┬───────────┘
                         ▼
                  Rock Characterization
                         │
                         ▼
                    PDF Report
🛠️ Technology Stack
Python
YOLO11 / Ultralytics
OpenCV
NumPy
Streamlit
ReportLab
CSV
📂 Project Structure
GeoCoreAI-RQD-GSI/
│
├── app.py
├── styles.css
├── requirements.txt
├── README.md
│
├── src/
│   ├── pipeline.py
│   ├── crop_pieces.py
│   ├── filter_boxes.py
│   ├── measure_cv.py
│   ├── rqd.py
│   ├── gsi.py
│   └── pdf_report.py
│
└── runs/
    └── detect/
        └── core_detection_v3/
            └── weights/
                └── best.pt
⚙️ Installation
1. Clone the repository
git clone https://github.com/KripeshOP/GeoCoreAI-RQD-GSI.git
2. Enter the project directory
cd GeoCoreAI-RQD-GSI
3. Install dependencies
pip install -r requirements.txt
4. Run the application
streamlit run app.py

The application will open in your browser.

🧪 Analysis Parameters

The application provides configurable parameters including:

Core Diameter
NX
BX
HQ
PQ
Custom
Photo Orientation
Horizontal
Vertical
Drill Run Length

Used in Professional RQD / field analysis mode.

Discontinuity Surface Condition

Used as an input for the AI-assisted GSI assessment.

📈 Current System Outputs

For every analyzed tray, GeoCoreAI can provide:

Detected Core Pieces
Total Detected Length
Total Valid Length
Average Piece Length
Maximum Piece Length
Minimum Piece Length
Pieces ≥ 10 cm
Fracture Count
Fracture Density

Estimated RQD
Professional RQD
Core Recovery
Rock Quality

Estimated Structure
GSI Range
Representative GSI
⚠️ Limitations

GeoCoreAI is currently an AI-assisted research prototype.

Important limitations include:

Detection performance depends on image quality and training data.
Core pieces that are heavily occluded or visually ambiguous may be missed.
Perspective distortion can affect image-derived length measurements.
Vision-derived measurements should be calibrated against physical measurements.
GSI assessment requires geological interpretation and should not be treated as a fully automated replacement for expert assessment.
The current GSI module should be independently validated against expert geological assessments.
Standard field RQD requires appropriate drill-run information and physical core assessment.

The system should therefore be considered a decision-support and research tool, not a standalone engineering design system.

🔬 Validation

An important objective of the project is independent validation against manually measured drill-core data and expert geological assessment.

Validation can compare:

Manual Measurement
        vs
GeoCoreAI Measurement

for:

Core-piece lengths
Total recovered length
Valid core length
RQD

GSI outputs can additionally be compared against expert geological assessments.

Validation metrics may include:

Mean Absolute Error (MAE)
Root Mean Square Error (RMSE)
R²
Detection precision
Detection recall
mAP
🔮 Future Development

Potential future improvements include:

Automatic drill-core tray detection
Perspective correction
Automatic tray/channel segmentation
Improved calibration for physical length measurement
Larger and more diverse training datasets
Improved fracture/discontinuity recognition
Batch image processing
Expert-labelled GSI dataset
Quantitative/ML-based GSI prediction
Model performance benchmarking
Cloud deployment
Mobile/field image acquisition
🎓 Project Context

GeoCoreAI was developed as a mining-engineering-oriented computer vision project at:

National Institute of Technology Rourkela

Department of Mining Engineering

The project explores the application of artificial intelligence and computer vision to automate selected aspects of conventional drill-core characterization.

👨‍💻 Author

Kripesh Kumar Karmakar

Mining Engineering
National Institute of Technology Rourkela

GitHub:

https://github.com/KripeshOP/GeoCoreAI-RQD-GSI

📄 License

This project is released under the MIT License.


### One important change from your old README

I deliberately **removed claims like "standard RQD" and "accurate GSI"**. Your current system should be presented as **AI-assisted estimation**, especially because your professor is going to validate it. That's actually a strength: you're showing that the system is being developed and independently evaluated rather than overstating its accuracy.

Also, once you deploy it, we can add this near the top:

```markdown
## 🌐 Live Demo

[![Open GeoCoreAI](https://img.shields.io/badge/Live%20Demo-GeoCoreAI-brightgreen?style=for-the-badge)](https://geocoreai-rqd-gsi-zssvfdhzb5jrmcsodarbaw.streamlit.app/)
