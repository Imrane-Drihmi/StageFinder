import unicodedata

import pdfplumber
from docx import Document


def lire_pdf(fichier):
    """Lit un PDF et renvoie tout le texte."""
    morceaux = []

    with pdfplumber.open(fichier) as pdf:
        for page in pdf.pages:
            texte = page.extract_text()
            if texte:
                morceaux.append(texte)

    return "\n".join(morceaux)


def lire_docx(fichier):
    """Lit un DOCX et renvoie tout le texte."""
    document = Document(fichier)
    return "\n".join(p.text for p in document.paragraphs)


def lire_cv(fichier):
    """Choisit la fonction selon le format du fichier."""
    if fichier.name.lower().endswith(".pdf"):
        return lire_pdf(fichier)

    if fichier.name.lower().endswith(".docx"):
        return lire_docx(fichier)

    raise ValueError("Format non supporté : PDF ou DOCX uniquement")


def normaliser(texte):
    """Convertit en minuscules et supprime les accents."""
    texte = texte.lower()
    texte = unicodedata.normalize("NFD", texte)

    return "".join(
        caractere
        for caractere in texte
        if unicodedata.category(caractere) != "Mn"
    )
