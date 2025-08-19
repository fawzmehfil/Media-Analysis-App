# 🧠 AI Vision & CSV Regression App

A full-stack Flask-based web application that:

- Extracts transcripts from video files using Azure Speech Services
- Generates descriptions & hypotheses with Azure OpenAI
- Performs CSV analysis with linear regression and graph generation  
Supports both **video** and **CSV** uploads independently.

---

## 📦 Features

- 🎥 Upload MP4 video(s): extract transcript → describe & hypothesize using GPT
- 📊 Upload CSV: visualize data → perform linear regression → describe findings
- 🔗 Built with: Flask, Azure OpenAI, Azure Speech, Pandas, Matplotlib

---

## 🚀 Local Deployment Instructions

### 1. ✅ Prerequisites

- Python 3.11+
- `ffmpeg` installed and available in PATH (used to convert MP4 → WAV)
- Azure Subscription with:
  - **Azure OpenAI** resource
  - **Azure Speech** resource
- OpenAI deployment with model `gpt-4o` or compatible

---

### 2. 📁 Project Structure

```
ai-vision-hypothesis/
│
├── app.py                      # Main Flask app
├── analyze_with_gpt.py        # OpenAI API analysis logic
├── extract_transcript.py      # Video to text with Azure Speech
├── templates/
│   └── index.html             # Single page app frontend
├── static/
│   └── output.png             # Generated graph for CSV
├── uploads/                   # Where uploaded files are saved
├── prompt_template.json       # JSON prompt template (for extensions)
├── requirements.txt
├── .env                       # Your secret keys
```

---

### 3. 🔐 Environment Setup

Create a `.env` file at the root:

```
AZURE_SPEECH_KEY=your_speech_key
AZURE_SPEECH_REGION=your_speech_region
AZURE_OPENAI_API_KEY=your_openai_key
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=gpt4o-vision
```

---

### 4. 📦 Install Dependencies

Use a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate  # For Windows: venv\Scripts\activate
pip install -r requirements.txt
```

> Make sure you have `ffmpeg` installed:
```bash
brew install ffmpeg        # macOS
sudo apt install ffmpeg    # Ubuntu
```

---

### 5. ▶️ Run the App

```bash
python app.py
```

Open your browser and navigate to:

```
http://127.0.0.1:5000
```

---

## 📤 How to Use

### ➕ Video Analysis
1. Select one or more `.mp4` video files.
2. Click **Submit** under “Upload Multiple Videos”.
3. The app will:
   - Convert MP4 → WAV
   - Transcribe speech using Azure
   - Analyze transcript using GPT
4. It will display a description + hypothesis for each video and a combined hypothesis.

---

### ➕ CSV Regression
1. Upload a `.csv` file with two numeric columns.
2. Click the separate **Submit CSV** button.
3. The app will:
   - Perform linear regression
   - Generate a scatter plot with the regression line
   - Output a description of the data and graph

Example CSV:

```csv
X,Y
1,2
2,4
3,6
4,8
```

---

## 🖼️ Example Output

### Video:
> **Description**: A man walks into a room and begins to speak about cloud computing. He uses hand gestures to illustrate his points.

> **Hypothesis**: The video is likely a recorded lecture or tutorial explaining concepts in cloud architecture.

---

### CSV:
> **CSV Summary**: The data shows a strong linear relationship between X and Y.

> **Plot**:  
> _Check the generated output image in `/static/output.png`_

---

## ⚠️ Notes

- Matplotlib should run **without GUI**. On Mac, backend is set to `Agg` (already handled in code).
- Avoid calling `plt.show()` — we use `plt.savefig()` to ensure compatibility with servers.

---

## 🛡️ Security Reminder

- **Never commit your `.env` file** to a public repo.
- Add this to your `.gitignore`:

```gitignore
.env
uploads/
__pycache__/
*.pyc
```

---

## 📄 License

MIT License. Use freely but credit if inspired.
