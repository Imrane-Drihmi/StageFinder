import re

from villes import VILLES


COMPETENCES = {
    "python": ["python"],
    "sql": ["sql", "mysql", "postgresql"],
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "pandas": ["pandas"],
    "power bi": ["power bi", "powerbi"],
    "excel": ["excel"],
    "statistiques": ["statistiques", "statistics"]
}


DOMAINES = {
    "Data & IA": [
        "python", "sql", "machine learning",
        "deep learning", "pandas", "power bi",
        "statistiques"
    ],
    "Finance & Comptabilité": [
        "excel", "comptabilite"
    ]
}


def trouver_competences(texte):
    trouvees = []

    for competence, synonymes in COMPETENCES.items():
        for mot in synonymes:
            motif = r"(?<![a-z0-9])" + re.escape(mot) + r"(?![a-z0-9])"

            if re.search(motif, texte):
                trouvees.append(competence)
                break

    return trouvees


def trouver_domaine(competences):
    meilleur = "Data & IA"
    meilleur_score = 0

    for domaine, liste in DOMAINES.items():
        score = len(set(competences) & set(liste))

        if score > meilleur_score:
            meilleur = domaine
            meilleur_score = score

    return meilleur


def trouver_ville(texte):
    for ville in VILLES:
        if ville in texte:
            return ville

    return "rabat"


def creer_profil(texte):
    competences = trouver_competences(texte)

    return {
        "competences": competences,
        "domaine": trouver_domaine(competences),
        "ville": trouver_ville(texte)
    }
