from app.services.pdf_service import PDFservice

text=PDFservice.extract_text(".backend/uploads/94bdc91d-a9cd-4813-9e41-174a5ce2edc4.pdf")
print(text)