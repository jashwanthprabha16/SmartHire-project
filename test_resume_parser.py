from src.parsing.resume_parser import extract_text

resume_path = "sample_resume.pdf"   # Change this to your resume filename

text = extract_text(resume_path)

print(text[:1000])