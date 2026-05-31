import re
from pathlib import Path
from langchain_core.tools import tool
import pypdf 
# import docx
from langchain_ollama import ChatOllama


_llm = ChatOllama(model="gemma4:31b-cloud",temperature=0,num_gpu=1)
def call_llm(prompt:str)->str:
    response = _llm.invoke(prompt)
    return response.content

@tool
def extract_resume_text(file_path:str) -> str:
    """_summary_

    Args:
        file_path (str): _description_

    Returns:
        str: _description_
    """
    path = Path(file_path)
    if not path.exists():
        return f"File {file_path} does not exist."
    
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        print("Extracting text from PDF...")
        try:
            from pypdf import PdfReader
            reader =PdfReader(str(path))
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
            print(text[:50])
            return text.strip()
        except Exception as e:
            return f"Error reading PDF: {e}"
    elif suffix == ".docx":
        try:
            from docx import Document
            doc = Document(str(path))
            text = "\n".join(paragraph.text for paragraph in doc.paragraphs)
            return text.strip()
        except Exception as e:
            return f"Error reading DOCX: {e}"
    else:
        return f"Unsupported file type: {suffix}. Please upload a PDF or DOCX file."
        
@tool
def classify_resume(resume_text:str) -> str:
    """
    Classifies the resume into a predefined category based on keyword matching.
    """
    categories = {
            "Data Scientist": [
                "machine learning", "deep learning", "tensorflow", "pytorch", 
                "data analysis", "model training", "nlp", "scikit-learn", "python"
            ],
            "Data Analyst": [
                "sql", "tableau", "power bi", "data visualization", 
                "excel", "reporting", "dashboards", "etl processes"
            ],
            "Backend Engineer": [
                "python", "java", "node.js", "go", "apis", 
                "databases", "system design", "microservices", "graphql"
            ],
            "Frontend Engineer": [
                "javascript", "typescript", "react", "vue", 
                "html", "css", "next.js", "tailwind css", "ui/ux"
            ],
            "Full Stack Developer": [
                "react", "node.js", "databases", "javascript", 
                "apis", "deployment", "html", "css", "system architecture"
            ],
            "DevOps Engineer": [
                "ci/cd", "docker", "kubernetes", "jenkins", 
                "linux", "infrastructure as code", "terraform", "monitoring"
            ],
            "Mobile Developer": [
                "swift", "kotlin", "flutter", "react native", 
                "ios", "android", "mobile architecture", "app store deployment"
            ],
            "Product Manager": [
                "agile", "scrum", "product roadmap", "user stories", 
                "market research", "jira", "wireframing", "stakeholder management"
            ],
            "QA Engineer": [
                "automation testing", "selenium", "playwright", "manual testing", 
                "bug tracking", "regression testing", "jest", "postman"
            ],
            "Cloud Engineer": [
                
                "networking", "iam", "cloud security"
            ]
        }
    
    text_lower = resume_text.lower()
    scores ={}
    
    for category , keywords in categories.items():
        score = sum(1 for keyword in keywords if keyword in text_lower)
        scores[category] = score
        
    best_category = max(scores, key=scores.get)
    best_score = scores[best_category]
    
    if best_score == 0:
        return "Category: General/Unclear \n Reasoning:No strong technical keywords found. The resume may be more general or not focused on a specific role."
    
    matched_keywords = [keyword for keyword in categories[best_category] if keyword in text_lower]
    return(
        f"Category: {best_category}\n"
        f"Keyword matches : {best_score}\n"
        f"Matched keywords: {', '.join(matched_keywords)}\n"
    )

@tool
def extract_key_skills(resume_text:str) -> str:
    """
    Extracts key skills from the resume text using a simple keyword matching approach.
    """
    technical_skills = [
        "python", "java", "sql", "javascript", "react", "node.js", "docker", "kubernetes",
        "machine learning", "data analysis", "cloud computing", "ci/cd", "terraform", "linux", 
        "agile", "scrum", "automation testing", "selenium" , "playwright", "power bi", "tableau", "tensorflow", "pytorch",
        "git", "html", "css", "flutter", "react native", "swift", "kotlin", "next.js", "tailwind css"
        "graphql", "apis", "system design", "microservices", "ui/ux", "wireframing", "market research"
    ]
    
    soft_skills = [
        "communication", "teamwork", "problem-solving", "leadership", "time management",
        "adaptability", "critical thinking", "creativity", "collaboration", "empathy", "work ethic", "interpersonal skills", "conflict resolution", "decision making"
    ]
    
    text_lower = resume_text.lower()
    found_technical_skills = [skill for skill in technical_skills if skill in text_lower]
    found_soft_skills = [skill for skill in soft_skills if skill in text_lower]
    
    result =[]
    if found_technical_skills:
        result.append(f"Technical Skills: {', '.join(found_technical_skills)}")
    if found_soft_skills:
        result.append(f"Soft Skills: {', '.join(found_soft_skills)}")
    
    return "\n".join(result) if result else "No key skills found."
    
@tool
def score_candidate(resume_text:str) -> str:
    """
    Scores the candidate based on the presence of key skills and relevant experience.
    """
    text_lower = resume_text.lower()
    job_descripttion = file_path = Path("job_description.txt")
    if not job_descripttion.exists():
        return f"Job description file does not exist."
    with open(job_descripttion, "r") as f:
        Job_description = f.read()
        
    score = call_llm(f"""You are a strict hiring manager evaluating a candidate's resume for a specific job. Based on the following
    Resume Text: {text_lower}
    Job Description: {Job_description}
    Scoring Rules:
    -No relevant skills or experience: 0-20 points
    -Few skills , no experience: 21-40 points
    -Some relevant skills and weak experience: 41-55 points
    -Good skills and decent experience: 56-75 points
    -Strong skills and relevant experience: 76-90 points
    -Exceptional skills and extensive experience: 91-100 points
    Please provide a score between 0 and 100 based on the above criteria, along with a brief explanation for the score.""")
        
    try:
        score_value = int(re.search(r'\d+', score).group())
        return f"Candidate Score: {score_value}"
    except Exception as e:
        return score