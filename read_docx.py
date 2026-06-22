import docx

def read_docx(file_path):
    doc = docx.Document(file_path)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return '\n'.join(full_text)

if __name__ == "__main__":
    text = read_docx("CEP AIEC 22ES057.docx")
    with open("report_text.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("Extracted text to report_text.txt")
