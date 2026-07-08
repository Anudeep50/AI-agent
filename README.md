# 🤖 AI Job Agent

An AI-powered job application assistant built using **Python**, **Playwright**, **FastAPI**, and **Google Gemini**.

The project automates repetitive tasks involved in applying for jobs by opening job application pages, filling candidate information, uploading resumes, and using AI to answer open-ended application questions.

> ⚠️ This project is an MVP (Minimum Viable Product) created for learning browser automation and AI integration. It is designed to stop before the final **Submit Application** action.

---

## 🚀 Features

- 🌐 Open any job application URL
- 🤖 Browser automation using Playwright
- 👤 Auto-fill personal information from `profile.json`
- 📄 Automatically upload resume
- 🧠 AI-generated answers using Google Gemini
- ⚡ FastAPI backend
- 🔒 Stops before clicking the final Submit button

---

## 🛠 Tech Stack

- Python 3.11+
- FastAPI
- Playwright
- Google Gemini API
- Git & GitHub

---

## 📂 Project Structure

```
AI-Job-Agent/
│
├── backend/
│   ├── browser.py
│   ├── run_agent.py
│   ├── main.py
│   ├── auto_fill.py
│   ├── field_matcher.py
│   ├── question_handler.py
│   ├── gemini_service.py
│   ├── navigation.py
│   ├── page_analyzer.py
│   ├── profile_loader.py
│   ├── profile.json
│   ├── requirements.txt
│   └── ...
│
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/Anudeep50/AI-agent.git
cd AI-agent
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate

Windows

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r backend/requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file inside the `backend` folder.

```env
GEMINI_API_KEY=YOUR_API_KEY
MODEL=gemini-2.5-flash
```

---

## 👤 Candidate Profile

Update your information in:

```
backend/profile.json
```

Example

```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@example.com",
  "phone": "9876543210"
}
```

---

## ▶️ Run the Project

```bash
cd backend

python run_agent.py
```

Enter the Job URL when prompted.

Example

```
https://company.com/careers/job-id
```

---

## Workflow

```
User enters Job URL
        │
        ▼
Open Browser
        │
        ▼
Read profile.json
        │
        ▼
Auto Fill Personal Details
        │
        ▼
Upload Resume
        │
        ▼
Generate AI Answers
        │
        ▼
Fill Remaining Fields
        │
        ▼
Stop Before Final Submit
```

---

## Current Limitations

- Supports basic form automation.
- Some websites use dynamic React components that require additional handling.
- AI-generated answers depend on the structure of the application form.
- The project intentionally does **not** submit applications automatically.

---

## Future Improvements

- MCP Integration
- Better form understanding
- Multi-page applications
- Support for Greenhouse, Lever, Workday, and other ATS platforms
- Better field detection using AI
- React frontend

---

## Learning Outcomes

This project helped me learn:

- Browser Automation
- Playwright
- FastAPI
- REST APIs
- AI Integration
- Prompt Engineering
- Git & GitHub
- Python Project Structure

---

## Author

**Anudeep Veggalam**

GitHub: https://github.com/Anudeep50

---

## ⭐ If you found this project interesting, consider giving it a star!
