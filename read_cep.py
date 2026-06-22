import pypdf

def extract_to_txt(pdf_path, txt_path):
    try:
        reader = pypdf.PdfReader(pdf_path)
        with open(txt_path, "w", encoding="utf-8") as f:
            for page in reader.pages:
                f.write(page.extract_text() + "\n")
        print(f"Successfully extracted to {txt_path}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    extract_to_txt("CEP Assignment AIEC 22ES.pdf", "cep_content.txt")
