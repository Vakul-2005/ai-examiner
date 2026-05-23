# 📔 AI Examiner Pro

AI Examiner Pro is an industrial-level AI-powered handwritten answer sheet evaluation system built using Streamlit, PaddleOCR, OpenCV, and Gemini/OpenAI AI models.

The system extracts text from question papers and handwritten answer sheets using OCR, evaluates answers using AI, and generates detailed student analytics and reports.

---

# 🚀 Features

- 📄 Upload Question & Answer Images
- ✍️ Handwritten OCR Extraction
- 🤖 AI-based Answer Evaluation
- 📊 Analytics Dashboard
- 📜 Student History Tracking
- 🧠 Gemini/OpenAI Feedback
- 🎨 Modern Glassmorphism UI
- 📈 Student Score Trends
- 🏫 Student Roll No & Class Management
- 📑 AI Report Generation

---

# 🧠 Technologies Used

- Streamlit
- PaddleOCR
- OpenCV
- Pandas
- Matplotlib
- Pillow
- Gemini AI / OpenAI API

---

# 📂 Project Structure

```bash
AI-Examiner-Pro/
│
├── app.py
├── utils.py
├── gpt_engine.py
├── database.csv
├── requirements.txt
│
├── assets/
│   └── bg.png
│
└── reports/
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/AI-Examiner-Pro.git

cd AI-Examiner-Pro
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3️⃣ Install Requirements

```bash
pip install -r requirements.txt
```

---

# 📦 Required Packages

Create a `requirements.txt` file:

```txt
streamlit
pandas
matplotlib
opencv-python
numpy
pillow
paddleocr
paddlepaddle
pdfplumber
google-generativeai
python-dotenv
```

---

# 🔑 Gemini API Setup

## 1️⃣ Get API Key

Visit:

https://aistudio.google.com/app/apikey

Generate your Gemini API key.

---

## 2️⃣ Create `.env` File

```env
GOOGLE_API_KEY=your_api_key_here
```

---

# ▶️ Run Application

```bash
streamlit run app.py
```

---

# 🖼️ OCR Pipeline

Question Image  
⬇️  
PaddleOCR Extraction  
⬇️  
AI Evaluation  
⬇️  
Gemini/OpenAI Feedback  
⬇️  
Analytics + Reports

---

# 📊 Dashboard Includes

- Student Information
- OCR Visualization
- Extracted Question Text
- Extracted Answer Text
- AI Evaluation
- Score Metrics
- Student History
- Analytics Charts

---

# 🔥 Future Improvements

- Multi-page PDF OCR
- Voice Feedback
- AI Plagiarism Detection
- Online Exam Mode
- Teacher Dashboard
- Cloud Database
- Login Authentication
- Real-time Evaluation

---

# 🧑‍💻 Developer

Developed using Python + AI + OCR technologies.

---

# 📜 License

This project is for educational and research purposes.