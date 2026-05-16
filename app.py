from flask import Flask, render_template, request, redirect, session
from db import SessionLocal
from models import User, Reports
import json
from skills_analyzer import analyze_resume_for_role, get_all_jobs
import PyPDF2
import docx

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

def extract_text_from_file(file):
    """Extract text from PDF or DOCX files"""
    try:
        if file.filename.endswith('.pdf'):
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() or ""
            return text
        elif file.filename.endswith('.docx'):
            doc = docx.Document(file)
            text = ""
            for para in doc.paragraphs:
                text += para.text + "\n"
            return text
        elif file.filename.endswith('.txt'):
            return file.read().decode('utf-8')
    except Exception as e:
        return None
    return None

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect('/dashboard')
    return redirect('/signup')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        
        db = SessionLocal()
        existing_user = db.query(User).filter(User.email == email).first()
        
        if existing_user:
            db.close()
            return "Email already registered", 400
        
        new_user = User(name=name, email=email, password=password)
        db.add(new_user)
        db.commit()
        db.close()
        
        return redirect('/login')
    
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        db = SessionLocal()
        user = db.query(User).filter(User.email == email, User.password == password).first()
        db.close()
        
        if user:
            session['user_id'] = user.id
            session['user_name'] = user.name
            return redirect('/dashboard')
        
        return "Invalid credentials", 401
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect('/login')
    
    jobs = get_all_jobs()
    return render_template('dashboard.html', user_name=session.get('user_name'), jobs=jobs)

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'user_id' not in session:
        return redirect('/login')
    
    resume_text = request.form.get('resume', '').strip()
    job_role = request.form.get('role', '').strip()
    
    # Try to extract from file if provided
    if 'file' in request.files and request.files['file'].filename != '':
        file = request.files['file']
        extracted_text = extract_text_from_file(file)
        if extracted_text:
            resume_text = extracted_text
    
    if not resume_text:
        return "Please provide resume text or upload a file", 400
    
    if not job_role:
        return "Please select a job role", 400
    
    # Analyze resume
    result = analyze_resume_for_role(resume_text, job_role)
    
    if 'error' in result:
        return result['error'], 400
    
    # Save to database
    db = SessionLocal()
    report = Reports(
        user_id=session['user_id'],
        resume_text=resume_text,
        result=json.dumps(result)
    )
    db.add(report)
    db.commit()
    db.close()
    
    return render_template('result.html', result=result)

@app.route('/history')
def history():
    if 'user_id' not in session:
        return redirect('/login')
    
    db = SessionLocal()
    reports = db.query(Reports).filter(
        Reports.user_id == session['user_id']
    ).order_by(Reports.created_at.desc()).all()
    
    # Parse results
    for report in reports:
        try:
            report.result_data = json.loads(report.result)
        except:
            report.result_data = {}
    
    db.close()
    
    return render_template('history.html', reports=reports)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/signup')

if __name__ == '__main__':
    app.run(debug=True)