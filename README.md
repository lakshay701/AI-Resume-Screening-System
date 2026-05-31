# AI Resume Screening System

## Overview

This project is an AI-powered Resume Screening System built using LangGraph, LangChain, Ollama, and a Large Language Model (LLM). It automatically analyzes resumes, extracts skills, classifies candidates, compares them with a job description, and generates a detailed evaluation report.

---

## Features

* Extract text from PDF and DOCX resumes
* Classify candidate profiles based on skills
* Extract technical and soft skills
* Compare resumes against a job description
* Generate candidate scores and evaluations
* Agentic workflow using LangGraph ReAct Agent
* Local LLM execution using Ollama

---

## Project Structure

```text
resume_agentic/
│
├── main.py
├── graph.py
├── tools.py
├── prompt2.md
├── job_description.txt
├── pyproject.toml
├── langgraph.json
├── README.md
├── .env
│
└── resumes/
    ├── candidate1.pdf
    ├── candidate2.pdf
```

---

## Prerequisites

Install:

* Python 3.10+
* Ollama
* Required Python dependencies

Install Ollama and pull the model:

```bash
ollama pull gemma4:31b-cloud
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd resume_agentic
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

or

```bash
pip install .
```

---

## Configure Job Description

Open:

```text
job_description.txt
```

Replace the contents with the job description you want to evaluate candidates against.

Example:

```text
Looking for a Python Developer with experience in:
- Python
- SQL
- LangChain
- Machine Learning
- REST APIs
```

---

## Running the Application

Place the resume file in your project folder or provide its path.

Run:

```bash
python main.py path/to/resume.pdf
```

Example:

```bash
python main.py resumes/john_doe.pdf
```

For DOCX files:

```bash
python main.py resumes/john_doe.docx
```

---

## Workflow

```text
Resume
   ↓
Text Extraction
   ↓
Resume Classification
   ↓
Skill Extraction
   ↓
Job Description Matching
   ↓
Candidate Scoring
   ↓
Final AI Evaluation
```

---

## Example Output

```text
Candidate Category: Data Scientist

Technical Skills:
- Python
- SQL
- Machine Learning

Soft Skills:
- Communication
- Leadership

Candidate Score: 88/100

Evaluation:
Strong match for the position with relevant technical skills and project experience.
```

---

## Technologies Used

* Python
* LangChain
* LangGraph
* Ollama
* Gemma LLM
* PyPDF
* Python-Docx

---

## Troubleshooting

### File Not Found

Ensure the resume path is correct:

```bash
python main.py resumes/sample_resume.pdf
```

### Ollama Not Running

Start Ollama before running the project:

```bash
ollama serve
```

### Model Not Found

Pull the required model:

```bash
ollama pull gemma4:31b-cloud
```

---

## Future Improvements

* Candidate ranking dashboard
* Resume recommendation system
* ATS score generation
---

## Author

Lakshay Sain

AI Resume Screening System using LangGraph and Ollama.
