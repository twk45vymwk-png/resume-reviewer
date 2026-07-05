#utils.py

import PyPDF2
import io

def extract_text_from_pdf(uploaded_file):
    try:
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))

        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()

        if not text.strip():
            return None, "Could not extract text from this PDF. Try a different file."
        
        return text, None
    
    except Exception as e:
        return None, f"Error reading PDF: {str(e)}"

