# ⛏️ GeoCore AI

### Automated Vision-Based Drill Core Analysis & RQD Estimation

GeoCore AI is a computer vision application developed for automated drill core analysis. It detects drill core pieces from tray images using a custom-trained YOLO model, estimates individual core lengths using OpenCV, and computes a **Vision-Based Rock Quality Designation (Estimated RQD)** through an interactive Streamlit web application.


## ✨ Features

- 🔍 Automatic drill core detection using YOLO
- 📏 Individual core length estimation using OpenCV
- 🪨 Vision-Based Estimated RQD calculation
- 📊 Automatic classification of rock quality
- 🖥️ Interactive Streamlit web interface
- 📄 CSV export of measured core lengths
- ⚡ End-to-end automated analysis pipeline

---

## 🛠 Tech Stack

- Python
- YOLO (Ultralytics)
- OpenCV
- NumPy
- Streamlit
- Pandas

---

## 📂 Project Structure

```
GeoCore-AI
│
├── app.py
├── README.md
├── requirements.txt
├── styles.css
│
├── src/
│   ├── pipeline.py
│   ├── crop_pieces.py
│   ├── measure_cv.py
│   ├── rqd.py
│   └── filter_boxes.py
│
├── images/
├── output/
├── temp/
└── runs/
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/GeoCore-AI.git
```

Move into the project folder

```bash
cd GeoCore-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📋 Workflow

```
Upload Core Tray Image
            │
            ▼
YOLO Core Detection
            │
            ▼
Duplicate Detection Removal
            │
            ▼
Core Piece Cropping
            │
            ▼
Core Length Measurement
            │
            ▼
Vision-Based Estimated RQD
            │
            ▼
Interactive Streamlit Dashboard
```

---

## 📊 Output

The application provides:

- Number of detected core pieces
- Individual core lengths
- Total detected core length
- Valid core length (>10 cm)
- Vision-Based Estimated RQD
- Rock quality classification

---

## ⚠️ Current Version

This project currently computes a **Vision-Based Estimated RQD**, where the denominator is the total detected core length within the analyzed tray image.

This differs from the standard geological RQD calculation, which requires the drill core run length. Support for standard RQD calculation using calibrated measurements is planned for a future release.

---

## 🔮 Future Work

- Improve detection accuracy using a larger annotated dataset.
- Add Standard RQD Mode using drill run length.
- Automatic tray length estimation.
- Perspective correction for improved measurement accuracy.
- PDF report generation.
- Batch image processing.
- Cloud deployment.

---

## 👨‍💻 Author

**Kripesh Kumar Karmakar**

Mining Engineering  
National Institute of Technology Rourkela

GitHub: https://github.com/KripeshOP/GeoCore-AI



---

## 📄 License

This project is released under the MIT License.

---

### ⭐ If you found this project interesting, consider giving it a star!