import sys
import os

def extract_text(pdf_path):
    print(f"Opening file: {pdf_path}")
    if not os.path.exists(pdf_path):
        print(f"Error: File {pdf_path} does not exist.")
        return None
    
    try:
        import pypdf
        print("Using pypdf")
        reader = pypdf.PdfReader(pdf_path)
        text = ""
        for i, page in enumerate(reader.pages):
            print(f"Reading page {i+1}")
            text += page.extract_text() + "\n"
        return text
    except ImportError:
        print("pypdf not installed.")
        return None
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_pdf.py <pdf_path>")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    text = extract_text(pdf_path)
    if text:
        print("--- START TEXT ---")
        print(text)
        print("--- END TEXT ---")
    else:
        print("Failed to extract text.")
