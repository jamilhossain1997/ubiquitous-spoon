
from reportlab.pdfgen import canvas

pdf = canvas.Canvas("sample.pdf")

pdf.setFont("Helvetica-Bold", 18)
pdf.drawString(100, 750, "KnowledgeHub AI")

pdf.setFont("Helvetica", 12)
pdf.drawString(100, 710, "This is our first RAG project.")
pdf.drawString(100, 680, "RAG stands for Retrieval-Augmented Generation.")
pdf.drawString(100, 650, "AI systems retrieve relevant information from documents.")
pdf.drawString(100, 620, "Then they use that information to generate answers.")

pdf.save()

print("Sample PDF created successfully!")
