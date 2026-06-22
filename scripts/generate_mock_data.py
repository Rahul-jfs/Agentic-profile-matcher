import os
from pathlib import Path

def generate_mock_data():
    """Generates mock resumes and job descriptions for testing."""
    
    # Create directories
    resumes_dir = Path("data/resumes")
    jd_dir = Path("data/job_descriptions")
    
    resumes_dir.mkdir(parents=True, exist_ok=True)
    jd_dir.mkdir(parents=True, exist_ok=True)
    
    # Mock Resumes
    resumes = {
        "cand_001": "John Doe. Senior Software Engineer with 5 years of experience in Python, Django, and PostgreSQL. Experienced in building scalable web applications. Familiar with AWS and Docker. Available in 2 weeks. Location: San Francisco, CA.",
        "cand_002": "Jane Smith. Machine Learning Engineer. 3 years experience. Skilled in Python, TensorFlow, PyTorch, and Data Science. Good understanding of Kubernetes.",
        "cand_003": "Bob Johnson. Junior Frontend Developer. 1 year experience with JavaScript, React, and HTML/CSS. Learning Python.",
        "cand_004": "Alice Williams. Full Stack Developer. 8 years experience. Expert in Python, Node.js, React, AWS, Docker, Kubernetes, and CI/CD pipelines. Strong leadership skills.",
        "cand_005": "Charlie Brown. DevOps Engineer with 4 years experience. Strong skills in AWS, Terraform, Kubernetes, Docker, and Python scripting."
    }
    
    for cand_id, text in resumes.items():
        with open(resumes_dir / f"{cand_id}.txt", "w", encoding="utf-8") as f:
            f.write(text)
            
    # Mock Job Descriptions
    jds = {
        "job_001": "We are looking for a Senior Python Developer with at least 5 years of experience. Must have strong skills in Python, Django, and PostgreSQL. Nice to have: AWS, Docker, Kubernetes. Location: Remote or San Francisco.",
        "job_002": "Machine Learning Engineer needed. 2+ years of experience required. Must know Python, PyTorch or TensorFlow. Experience with cloud platforms is a plus.",
        "job_003": "DevOps Engineer. Looking for someone with strong Kubernetes, Docker, and AWS experience. Python scripting is required. 3+ years experience."
    }
    
    for job_id, text in jds.items():
        with open(jd_dir / f"{job_id}.txt", "w", encoding="utf-8") as f:
            f.write(text)
            
    print(f"Generated {len(resumes)} mock resumes and {len(jds)} job descriptions.")

if __name__ == "__main__":
    generate_mock_data()
