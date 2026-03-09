# 💊 MedSafe AI – Intelligent Medicine Safety Assistant

MedSafe AI is a modular AI-assisted healthcare safety prototype that helps users analyze medicines, prescriptions, symptoms, and potential drug risks.
The system combines rule-based safety logic, fuzzy medicine recognition, OCR prescription analysis, and AI-generated explanations to assist users in understanding medication safety.

> ⚠️ **Disclaimer:** This tool is for educational and informational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment.

---

# 🚀 Features

### 1. Medicine Interaction Checker

* Detects potential drug–drug interactions.
* Uses fuzzy matching to recognize medicines even with spelling errors.
* Provides warnings for risky combinations.

### 2. Prescription OCR Analyzer

* Extracts text from prescription images using **Tesseract OCR**.
* Uses AI to identify medicines and salts from extracted text.
* Displays structured JSON results for transparency.

### 3. Symptom & Doubt Solver

* Provides rule-based health guidance for common symptoms.
* Generates AI explanations including causes, remedies, and when to consult a doctor.

### 4. Side-Effect Monitor

* Displays possible side effects for selected medicines.
* Helps users understand potential reactions.

### 5. Emergency Risk Predictor

* Calculates a simple risk score based on:

  * Age
  * Medicine combinations
  * Drug interactions

---

# 🧠 System Architecture

User Input
↓
Streamlit Interface
↓
OCR Processing (Tesseract)
↓
AI Parsing (Ollama – Phi Model)
↓
Fuzzy Medicine Detection (RapidFuzz)
↓
Interaction & Risk Analysis
↓
Safety Guidance + UI Output

---

# 📂 Project Structure

```
MedSafe-AI
│
├── streamlit_app.py        # Main Streamlit UI application
├── med_db.py               # Medicine database & metadata
├── risk_engine.py          # Fuzzy matching + interaction detection + risk scoring
├── ocr_utils.py            # OCR extraction and AI parsing utilities
├── symptom.py              # Symptom advice logic + AI explanations
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```

---

# ⚙️ Installation

## 1. Clone the repository

```
git clone https://github.com/Lucky-Faujdar/MedSafe-AI.git
cd MedSafe-AI
```

## 2. Create a virtual environment

```
python -m venv medsafe_env
```

Activate it:

**Windows**

```
medsafe_env\Scripts\activate
```

**Mac / Linux**

```
source medsafe_env/bin/activate
```

---

## 3. Install dependencies

```
pip install -r requirements.txt
```

---

## 4. Install Tesseract OCR

Download and install:

https://github.com/tesseract-ocr/tesseract

Make sure the path is configured:

```
C:\Program Files\Tesseract-OCR\tesseract.exe
```

---

## 5. Install Ollama

Download from:

https://ollama.com

Pull the lightweight model used in this project:

```
ollama pull phi
```

---

# ▶️ Running the Application

Start the Streamlit app:

```
streamlit run streamlit_app.py
```

Then open in browser:

```
http://localhost:8501
```

---

# 🧪 Testing the System

Example test cases:

### Medicine Interaction

```
aspirin, ibuprofen
```

Expected result: interaction warning.

### Fuzzy Matching

```
paracetmol
```

Expected result: recognized as **paracetamol**.

### Symptom Advice

```
back pain
```

Expected result: home remedies and AI explanation.

### Risk Prediction

```
Age: 65
Medicines: aspirin, ibuprofen
```

Expected result: higher risk score.

---

# 🛠 Technologies Used

* **Python**
* **Streamlit** – UI framework
* **RapidFuzz** – fuzzy string matching
* **Tesseract OCR** – text extraction from images
* **Ollama (Phi Model)** – AI explanations
* **Pillow** – image processing

---

# 📈 Future Improvements

Possible enhancements for a production system:

* Integrate a large medical drug dataset (DrugBank / FDA).
* Add dosage analysis.
* Improve OCR accuracy with preprocessing.
* Deploy as a web service with scalable backend.
* Integrate cloud AI APIs for improved reliability.

---

# 👨‍💻 Author

Developed as an AI-assisted healthcare safety prototype.

---

# 📜 License

This project is for educational and research purposes.
