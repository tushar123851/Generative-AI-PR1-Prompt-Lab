<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:6C63FF,45:8E75B2,100:00C9A7&height=220&section=header&text=Generative%20AI%20%E2%80%94%20Prompt%20Lab&fontSize=38&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Explore%20Prompts%20%E2%80%A2%20Test%20Gemini%20%E2%80%A2%20Learn%20Generative%20AI&descAlignY=60&descSize=16" alt="Colorful animated Generative AI Prompt Lab banner" width="100%" />

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=22&pause=900&color=6C63FF&center=true&vCenter=true&width=800&lines=Welcome+to+my+Generative+AI+project!;Experiment+with+Prompt+Engineering;Classify+Airline+Tweet+Sentiment;Build%2C+Test%2C+Learn+with+Google+Gemini" alt="Animated project introduction" />

<p>
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Google-Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/Status-PR1%20Project-2EA44F?style=for-the-badge" alt="Project status" />
</p>

<p>
  <a href="https://github.com/tushar123851/Generative-AI-PR1-Prompt-Lab">GitHub Repository</a>
  &nbsp;•&nbsp;
  <a href="#-application-preview">Screenshots</a>
  &nbsp;•&nbsp;
  <a href="#-getting-started">Installation</a>
</p>

</div>

---

## 🌟 Project Overview

**Generative AI — PR1: Prompt Lab** is a hands-on project that explores how prompt engineering techniques and model settings influence Large Language Model (LLM) responses.

The project uses the **Google Gemini API** and a **Streamlit** interface. It brings together prompt experimentation, airline tweet sentiment classification, and user feedback analytics in one interactive application.

<div align="center">

| 🧪 Experiment | ✈️ Classify | ⭐ Review | 📊 Analyze |
|:---:|:---:|:---:|:---:|
| Test prompt techniques | Predict tweet sentiment | Collect user ratings | Explore feedback results |

</div>

---

### 🎯 Project Objectives

- Understand and compare different prompt engineering techniques.
- Explore how model parameters influence generated responses.
- Use Gemini API from a Python application.
- Build an interactive Generative AI application using Streamlit.
- Classify airline tweets by sentiment.
- Collect and analyze user feedback.

---


<div align="center">

## 🎬 Watch My Project Demonstration

<a href="https://drive.google.com/file/d/1bUmhUhs6D-lF7bOWpL7P7SJf7DrZbRoN/view?usp=sharing">
  <img src="https://img.shields.io/badge/▶%20WATCH%20PROJECT%20VIDEO-Google%20Drive-4285F4?style=for-the-badge&logo=googledrive&logoColor=white" alt="Watch Project Video" />
</a>

**Click the button above to watch my Generative AI PR1 project!**

</div>


---

## 🚀 Application Features

### 🧪 1. Prompt Playground
- Choose a prompting technique.
- Enter your own prompt.
- Generate a response using Google Gemini.
- Submit a rating and written feedback.

### ✈️ 2. Airline Tweet Sentiment Classifier
- Enter an airline-related tweet.
- Generate a sentiment prediction.
- View the predicted sentiment category.

### ⭐ 3. Feedback Dashboard
- View total feedback submissions.
- View average rating and positive-rating percentage.
- Compare average feedback ratings by prompting technique.
- Review submitted feedback.
- Download feedback records as a CSV file.

### ℹ️ 4. About
- View the project objective.
- Explore the prompting techniques.
- Review the main application features and technologies.

## 🧠 Prompt Engineering Techniques

| Technique | Description |
|---|---|
| **Zero-shot prompting** | Ask the model to perform a task without giving examples. |
| **One-shot prompting** | Provide one example to guide the response. |
| **Few-shot prompting** | Provide multiple examples to demonstrate the desired pattern. |
| **Role-based JSON prompting** | Give the model a role and request a structured JSON response. |
| **Structured rationale prompting** | Request a concise, task-relevant explanation in a structured format. |

## 🖼️ Application Preview

The repository includes **five screenshots**: two views of the Prompt Lab and one screenshot for each remaining application tab.

<div align="center">

### 🧪 Prompt Lab — Main View

<img src="screenshots/lab.png" alt="Prompt Lab main screen" width="95%" />

### 🧪 Prompt Lab — Experiment View

<img src="screenshots/task1_gemini_prompt_lab.png" alt="Prompt Lab experiment screenshot" width="95%" />

### ✈️ Tweet Classifier

<img src="screenshots/tweet_classifier.png" alt="Airline Tweet Classifier screen" width="95%" />

### 📊 Feedback Dashboard

<img src="screenshots/feedback_dashboard.png" alt="Feedback Dashboard screen" width="95%" />

### ℹ️ About Project

<img src="screenshots/about_project.png" alt="About project screen" width="95%" />

</div>

> **Image paths:** Keep all five files in the `screenshots/` folder with exactly these names: `lab.png`, `task1_gemini_prompt_lab.png`, `tweet_classifier.png`, `feedback_dashboard.png`, and `about_project.png`.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and experiments |
| Streamlit | Interactive web application |
| Google Gemini API | Generative AI response generation |
| Pandas | Data handling and feedback analysis |
| Jupyter Notebook | Experiments and analysis |
| CSV / JSON / SQLite | Experiment outputs and sample data |

## 📂 Project Structure

```text
Generative-AI-PR1-Prompt-Lab/
│
├── app.py                         # Streamlit application
├── llm_utils.py                   # Gemini API helper functions
├── GenAI_PR1.ipynb                # PR1 notebook and experiments
├── requirements.txt               # Python dependencies
├── .gitignore                     # Excludes secrets and local files
├── Tweets.csv                     # Airline sentiment dataset
├── sample_image.jpg               # Sample image for multimodal experiment
│
├── results/
│   ├── task6/                     # AI tool evaluation and mini-labs
│   └── task7/                     # Feedback and robustness test data
│
└── screenshots/
    ├── lab.png
    ├── task1_gemini_prompt_lab.png
    ├── tweet_classifier.png
    ├── feedback_dashboard.png
    └── about_project.png
```

## ⚙️ Getting Started

Follow these steps to run the project on your computer.

### 1️⃣ Clone the repository

```bash
git clone https://github.com/tushar123851/Generative-AI-PR1-Prompt-Lab.git
cd Generative-AI-PR1-Prompt-Lab
```

### 2️⃣ Create a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, run the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
```

### 3️⃣ Install the required libraries

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4️⃣ Configure your Gemini API key

Create a file named `.env` in the root folder:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your own Gemini API key.

**🔐 Security rules**
- Never upload `.env` to GitHub.
- Never hard-code API keys in Python files.
- Do not share screenshots or notebook outputs that expose credentials.
- The repository `.gitignore` excludes `.env` files.
- If an API key is accidentally exposed, revoke it and generate a new one.

### 5️⃣ Run the Streamlit application

```bash
streamlit run app.py
```

Open the local URL shown in your terminal. Streamlit commonly uses:

```text
http://localhost:8501
```

## 📊 Experiments and Results

The `results/` directory contains saved outputs from the PR1 experiments, including:

- Prompt technique comparisons.
- Gemini model and parameter experiment outputs.
- Output consistency and diversity results.
- Prompt improvement comparisons and error analysis.
- AI tool evaluation and mini-lab files.
- Feedback records and robustness test cases.

**Evaluation note:** Interpret experiment files according to how they were produced. Any illustrative or synthetic values must be clearly labelled as sample data and must not be presented as genuine measurements. Replace sample results with actual observations before formal evaluation or submission.

## 🔒 Responsible Use and Data Safety

- Keep API credentials private.
- Do not commit `.env`, tokens, or passwords.
- Review Jupyter Notebook outputs before publishing.
- Keep virtual environments and cache folders out of Git.
- Follow the dataset's licence and usage terms.

## 🔮 Future Improvements

- Add more prompt templates and model configuration options.
- Gather additional genuine user feedback.
- Expand robustness testing.
- Improve error handling and input validation.
- Add more detailed evaluation visualizations.
- Deploy the Streamlit application for public access.

## 👨‍💻 Author

<div align="center">

**Tushar Vala**

<a href="https://github.com/tushar123851">
  <img src="https://img.shields.io/badge/GitHub-tushar123851-181717?style=for-the-badge&logo=github" alt="GitHub profile" />
</a>

<a href="https://github.com/tushar123851/Generative-AI-PR1-Prompt-Lab">
  <img src="https://img.shields.io/badge/Project-Generative--AI--PR1--Prompt--Lab-6C63FF?style=for-the-badge&logo=github" alt="Project repository" />
</a>

</div>

---

<div align="center">

### 💜 Thanks for visiting my project!

**Learn by experimenting. Improve by prompting. Build with Generative AI.**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:6C63FF,50:8E75B2,100:00C9A7&height=130&section=footer" alt="Colorful footer banner" width="100%" />

</div>
