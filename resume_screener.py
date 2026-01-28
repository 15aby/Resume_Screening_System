import pandas as pd
import PyPDF2
import docx
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

def extract_text_from_pdf(pdf_path):
    text = ""
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text()
    return text

def extract_text_from_docx(docx_path):
    doc = docx.Document(docx_path)
    return "\n".join([para.text for para in doc.paragraphs])

def extract_text_from_txt(txt_path):
    with open(txt_path, 'r', encoding='utf-8') as file:
        return file.read()

def extract_resume_text(file_path):
    if file_path.endswith('.pdf'):
        return extract_text_from_pdf(file_path)
    elif file_path.endswith('.docx'):
        return extract_text_from_docx(file_path)
    elif file_path.endswith('.txt'):
        return extract_text_from_txt(file_path)
    return ""

def screen_resumes(resumes_folder, job_description, top_n=5):
    resumes = []
    
    for filename in os.listdir(resumes_folder):
        file_path = os.path.join(resumes_folder, filename)
        if os.path.isfile(file_path):
            text = extract_resume_text(file_path)
            if text:
                resumes.append({'filename': filename, 'text': text})
    
    if not resumes:
        print("No resumes found!")
        return
    
    resume_texts = [r['text'] for r in resumes]
    all_texts = [job_description] + resume_texts
    
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(all_texts)
    
    similarities = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
    
    for i, resume in enumerate(resumes):
        resume['score'] = similarities[i] * 100
    
    ranked_resumes = sorted(resumes, key=lambda x: x['score'], reverse=True)
    
    print(f"\n{'='*60}")
    print(f"Top {top_n} Matching Resumes:")
    print(f"{'='*60}\n")
    
    for i, resume in enumerate(ranked_resumes[:top_n], 1):
        print(f"{i}. {resume['filename']}")
        print(f"   Match Score: {resume['score']:.2f}%\n")
    
    
    df = pd.DataFrame(ranked_resumes)
    df.to_csv('resume_scores.csv', index=False)
    print("Results saved to 'resume_scores.csv'")

if __name__ == "__main__":
    job_description = """
    Looking for a Python developer with experience in machine learning,
    pandas, scikit-learn, and data analysis. Must have strong programming skills.
    """
    
    resumes_folder = "resumes"
    screen_resumes(resumes_folder, job_description, top_n=5)
