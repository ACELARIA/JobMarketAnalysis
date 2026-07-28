# Job Market Skill Analyzer & AI Resume Matcher

## Overview

The **Job Market Skill Analyzer & AI Resume Matcher** is an AI-powered Python application that analyzes job market data to identify in-demand skills, visualize employment trends, and evaluate how well a candidate's resume matches a selected job description using a locally hosted Large Language Model (Qwen 3.5 via Ollama).

The project combines **data analysis**, **data visualization**, and **Generative AI** to help job seekers understand current market requirements and improve their resumes.

---

## Features

### Dataset Processing
- Loads job postings from a CSV dataset
- Cleans and preprocesses the dataset
- Displays dataset summary
- Handles missing values

### Job Market Analysis
- Extracts in-demand technical skills
- Identifies top job locations
- Analyzes experience requirements
- Visualizes salary distribution

### Data Visualization
Automatically generates:

- Top 15 Skills Chart
- Jobs by Location Chart
- Experience Distribution Chart
- Salary Distribution Chart

### AI Resume Matching
Using **Qwen 3.5 (4B)** running locally through **Ollama**, the application:

- Reads a resume
- Allows the user to choose a job posting
- Compares the resume with the selected job
- Generates:
  - Match Score
  - Candidate Strengths
  - Missing Skills
  - Resume Improvement Suggestions

### Report Generation

Creates a Markdown report summarizing:

- Dataset statistics
- Top skills
- Selected job
- AI matching results
- Resume recommendations

---

# Project Structure

```
JobMarketAnalyzer/
│
├── data/
│   ├── raw/
│   │   └── jobs.csv
│   └── resumes/
│       └── sample_resume.txt
│
├── output/
│   ├── report.md
│   └── charts/
│       ├── top_skills.png
│       ├── jobs_by_location.png
│       ├── experience_distribution.png
│       └── salary_distribution.png
│
├── src/
│   ├── loader.py
│   ├── cleaner.py
│   ├── models.py
│   ├── extractor.py
│   ├── analysis.py
│   ├── visualization.py
│   ├── ai_matcher.py
│   └── report.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Technologies Used

- Python 3
- Pandas
- Matplotlib
- Ollama
- Qwen 3.5 (4B)
- Markdown

---

# Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/JobMarketAnalyzer.git
```

Go to the project folder:

```bash
cd JobMarketAnalyzer
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

### Linux / WSL

```bash
source .venv/bin/activate
```

### Windows

```cmd
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Project

Start Ollama:

```bash
ollama serve
```

Ensure the Qwen model is available:

```bash
ollama run qwen3.5:4b
```

Run the application:

```bash
python3 main.py
```

---

# Sample Workflow

```
Load Dataset
      │
      ▼
Clean Dataset
      │
      ▼
Analyze Skills
      │
      ▼
Generate Charts
      │
      ▼
Load Resume
      │
      ▼
Select Job
      │
      ▼
Qwen AI Resume Matching
      │
      ▼
Generate Report
```

---

# Output Files

After execution, the project generates:

```
output/
│
├── report.md
│
└── charts/
    ├── top_skills.png
    ├── jobs_by_location.png
    ├── experience_distribution.png
    ├── salary_distribution.png
```

---

# Sample AI Output

```
Overall Match Score: 42%

Strengths
✓ Experience in Digital Marketing
✓ Social Media Strategy
✓ Content Creation

Missing Skills
• Twitter/X Management
• Social Media Calendar
• Required Qualification

Suggested Resume Improvements
• Added measurable achievements
• Improved marketing bullet points
• Enhanced ATS-friendly wording
```

---

# Future Improvements

- Support PDF resume upload
- Interactive dashboard using Streamlit
- Skill trend analysis over time
- Multiple resume comparison
- Advanced salary analytics
- Job recommendation system
- Export reports as PDF

---

# Author

**Arushi Sharma**

B.Tech Artificial Intelligence

SVNIT Surat

---

# License

This project is intended for educational and portfolio purposes.