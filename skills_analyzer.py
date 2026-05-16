# Skills database organized by category
SKILLS_DATABASE = {
    "Backend": {
        "languages": ["Python", "Java", "C#", "Go", "Rust", "Ruby", "PHP"],
        "frameworks": ["Django", "Flask", "FastAPI", "Spring", "ASP.NET", "Express", "Laravel"],
        "databases": ["PostgreSQL", "MySQL", "MongoDB", "Redis", "Elasticsearch", "SQLite"],
        "tools": ["Git", "Docker", "Kubernetes", "Apache", "Nginx", "Jenkins"],
    },
    "Frontend": {
        "languages": ["JavaScript", "TypeScript", "HTML", "CSS"],
        "frameworks": ["React", "Vue", "Angular", "Next.js", "Svelte"],
        "tools": ["Webpack", "Babel", "npm", "yarn", "ESLint", "Sass"],
    },
    "Data Science": {
        "languages": ["Python", "R", "SQL"],
        "libraries": ["Pandas", "NumPy", "Scikit-learn", "TensorFlow", "PyTorch", "Matplotlib"],
        "tools": ["Jupyter", "Tableau", "Power BI", "Spark", "Hadoop"],
    },
    "DevOps": {
        "platforms": ["AWS", "Azure", "GCP", "Linux"],
        "tools": ["Docker", "Kubernetes", "Terraform", "Ansible", "Jenkins", "GitLab CI"],
        "languages": ["Python", "Bash", "PowerShell"],
    },
    "Cloud": {
        "aws": ["EC2", "S3", "Lambda", "RDS", "DynamoDB", "CloudFormation"],
        "azure": ["VMs", "App Service", "SQL Database", "Cosmos DB", "Functions"],
        "gcp": ["Compute Engine", "Cloud Storage", "Cloud SQL", "Cloud Functions"],
    },
}

# Job roles with required skills
JOB_ROLES = {
    "Backend Developer": {
        "required": ["Python", "Django", "PostgreSQL", "Git", "Docker"],
        "preferred": ["Redis", "Kubernetes", "AWS", "C#", "Java"],
        "description": "Build and maintain server-side applications"
    },
    "Frontend Developer": {
        "required": ["JavaScript", "React", "HTML", "CSS", "Git"],
        "preferred": ["TypeScript", "Next.js", "Redux", "npm", "Webpack"],
        "description": "Create responsive and interactive user interfaces"
    },
    "Full Stack Developer": {
        "required": ["Python", "JavaScript", "React", "PostgreSQL", "Docker"],
        "preferred": ["TypeScript", "Django", "AWS", "Git", "Linux"],
        "description": "Work on both frontend and backend development"
    },
    "Data Scientist": {
        "required": ["Python", "Pandas", "Scikit-learn", "SQL", "Jupyter"],
        "preferred": ["TensorFlow", "PyTorch", "R", "Tableau", "AWS"],
        "description": "Analyze data and build machine learning models"
    },
    "DevOps Engineer": {
        "required": ["Docker", "Kubernetes", "Linux", "Git", "AWS"],
        "preferred": ["Terraform", "Ansible", "Python", "Jenkins", "Azure"],
        "description": "Manage infrastructure and deployment pipelines"
    },
}

def extract_skills_from_resume(resume_text):
    """Extract skills from resume text by pattern matching"""
    resume_lower = resume_text.lower()
    found_skills = set()
    
    # Search through all skills
    for category, subcategories in SKILLS_DATABASE.items():
        for subcategory, skills in subcategories.items():
            for skill in skills:
                if skill.lower() in resume_lower:
                    found_skills.add(skill)
    
    return list(found_skills)

def analyze_resume_for_role(resume_text, job_role):
    """Analyze resume against a specific job role"""
    
    if job_role not in JOB_ROLES:
        return {"error": f"Job role '{job_role}' not found"}
    
    job_req = JOB_ROLES[job_role]
    found_skills = extract_skills_from_resume(resume_text)
    
    required_found = [s for s in job_req["required"] if s in found_skills]
    required_missing = [s for s in job_req["required"] if s not in found_skills]
    preferred_found = [s for s in job_req["preferred"] if s in found_skills]
    preferred_missing = [s for s in job_req["preferred"] if s not in found_skills]
    
    # Calculate match percentage
    total_required = len(job_req["required"])
    match_percentage = int((len(required_found) / total_required) * 100) if total_required > 0 else 0
    
    return {
        "job_role": job_role,
        "description": job_req["description"],
        "match_percentage": match_percentage,
        "required_skills": {
            "found": required_found,
            "missing": required_missing,
        },
        "preferred_skills": {
            "found": preferred_found,
            "missing": preferred_missing,
        },
        "all_found_skills": found_skills,
        "recommendations": generate_recommendations(required_missing, preferred_missing),
    }

def generate_recommendations(missing_required, missing_preferred):
    """Generate learning recommendations based on missing skills"""
    recommendations = []
    
    # Prioritize required skills
    for skill in missing_required:
        recommendations.append({
            "skill": skill,
            "priority": "HIGH",
            "reason": "This is a required skill for the position",
            "resources": f"Learn {skill} through online courses, documentation, or practice projects"
        })
    
    for skill in missing_preferred[:3]:  # Limit to top 3 preferred
        recommendations.append({
            "skill": skill,
            "priority": "MEDIUM",
            "reason": "This is a preferred skill that will boost your competitiveness",
            "resources": f"Explore {skill} to enhance your skillset"
        })
    
    return recommendations

def get_all_jobs():
    """Get list of all available job roles"""
    return list(JOB_ROLES.keys())
