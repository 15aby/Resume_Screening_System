from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from docx import Document
import os

def create_pdf_resume(filename, content):
    c = canvas.Canvas(f"resumes/{filename}", pagesize=letter)
    width, height = letter
    
    y_position = height - 50
    for line in content.split('\n'):
        if y_position < 50:
            c.showPage()
            y_position = height - 50
        c.drawString(50, y_position, line)
        y_position -= 20
    
    c.save()

def create_docx_resume(filename, content):
    doc = Document()
    for line in content.split('\n'):
        if line.strip():
            doc.add_paragraph(line)
    doc.save(f"resumes/{filename}")

# High match resume
high_match_content = """JOHN SMITH
Senior Python Developer

EXPERIENCE:
• 5+ years Python development with pandas, scikit-learn
• Machine learning engineer at Tech Corp (2020-2024)
• Built data analysis pipelines using Python and pandas
• Developed ML models with scikit-learn for predictive analytics
• Strong programming skills in Python, SQL, and data visualization

SKILLS:
Python, pandas, scikit-learn, machine learning, data analysis, NumPy, matplotlib, TensorFlow

EDUCATION:
MS Computer Science, Stanford University"""

# Medium match resume
medium_match_content = """SARAH JOHNSON
Software Developer

EXPERIENCE:
• 3 years software development experience
• Python developer at StartupXYZ (2022-2024)
• Built web applications using Django and Flask
• Some experience with data processing and pandas
• Good programming fundamentals

SKILLS:
Python, Django, Flask, JavaScript, HTML/CSS, Git, some pandas experience

EDUCATION:
BS Computer Science, UC Berkeley"""

# Low match resume
low_match_content = """MIKE WILSON
Frontend Developer

EXPERIENCE:
• 4 years frontend development
• JavaScript/React developer at WebCorp (2021-2024)
• Built responsive web applications
• Experience with modern frontend frameworks
• Strong UI/UX design skills

SKILLS:
JavaScript, React, Angular, HTML, CSS, Node.js, MongoDB

EDUCATION:
BS Web Development, State University"""

# Create PDF resumes
create_pdf_resume("john_smith_python_ml.pdf", high_match_content)
create_pdf_resume("sarah_johnson_dev.pdf", medium_match_content)

# Create DOCX resumes
create_docx_resume("mike_wilson_frontend.docx", low_match_content)
create_docx_resume("alex_chen_data_scientist.docx", """ALEX CHEN
Data Scientist

EXPERIENCE:
• 4 years data science experience
• Senior Data Scientist at DataTech (2021-2024)
• Expert in Python, pandas, scikit-learn, and machine learning
• Built predictive models and performed statistical analysis
• Strong programming and analytical skills

SKILLS:
Python, pandas, scikit-learn, machine learning, statistics, data analysis, R, SQL

EDUCATION:
PhD Statistics, MIT""")

print("Sample resumes generated successfully!")
print("Created:")
print("- john_smith_python_ml.pdf (High match)")
print("- sarah_johnson_dev.pdf (Medium match)")  
print("- mike_wilson_frontend.docx (Low match)")
print("- alex_chen_data_scientist.docx (High match)")