# Resume Screener

An automated resume screening system that uses machine learning to match resumes against job descriptions and rank candidates by relevance.

## Features

- Supports multiple file formats (PDF, DOCX, TXT)
- Uses TF-IDF vectorization and cosine similarity for matching
- Ranks resumes by similarity score
- Exports results to CSV for further analysis

## Installation

```bash
pip install pandas PyPDF2 python-docx scikit-learn
```

## Usage

1. Place resume files in the `resumes/` folder
2. Modify the job description in `resume_screener.py`
3. Run the script:

```bash
python resume_screener.py
```

## Libraries Used

- **pandas**: Data manipulation and CSV export
- **PyPDF2**: PDF text extraction
- **python-docx**: Word document processing
- **scikit-learn**: TF-IDF vectorization and cosine similarity
- **os**: File system operations

## How It Works

1. Extracts text from resume files
2. Converts job description and resumes to TF-IDF vectors
3. Calculates cosine similarity between job description and each resume
4. Ranks resumes by similarity score
5. Displays top matches and saves results to CSV

## Output

The system displays the top matching resumes with their similarity scores and saves all results to `resume_scores.csv`.