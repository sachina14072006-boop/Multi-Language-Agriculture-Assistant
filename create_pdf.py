from reportlab.pdfgen import canvas
import os

def create_sample_pdf():
    file_path = "backend/documents/rice_cultivation.pdf"
    os.makedirs("backend/documents", exist_ok=True)
    
    c = canvas.Canvas(file_path)
    c.drawString(100, 800, "Rice Cultivation Guide for Indian Farmers")
    c.drawString(100, 780, "Temperature: Rice needs 20C to 35C temperature.")
    c.drawString(100, 760, "Water: It requires standing water of 5-10 cm.")
    c.drawString(100, 740, "Fertilizers: Apply NPK in 4:2:1 ratio.")
    c.drawString(100, 720, "Pests: Stem borer is a major pest. Use Neem oil.")
    c.drawString(100, 700, "Harvesting: Harvest when 80% grains turn golden.")
    c.save()
    print(f"Created {file_path}")

if __name__ == "__main__":
    create_sample_pdf()
