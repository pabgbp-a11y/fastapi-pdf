from fastapi import FastAPI
from pydantic import BaseModel
from reportlab.pdfgen import canvas

app = FastAPI()

class ClientData(BaseModel):
    nom_client: str
    ville_livre: str

@app.post("/generer-pdf")
def generer_pdf(data: ClientData):
    nom_client = data.nom_client
    ville_livre = data.ville_livre

    pdf = canvas.Canvas(f"Bonjour_{nom_client}.pdf")
    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawCentredString(300, 750, "Bon de retour")

    pdf.setFont("Helvetica-Bold", 12)
    pdf.setFillColorRGB(0, 0, 255)
    pdf.drawString(30, 725, "hello l'équipe")
    pdf.drawString(30, 700, f"Tu es {nom_client}")
    pdf.drawString(30, 675, f"Tu as été livré à {ville_livre}")
    pdf.drawImage("logo vqr Maroc.png", 440, 700, 120, 120)

    pdf.save()

    return {"message": f"PDF généré pour {nom_client}"}
