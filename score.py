import math

import pandas as pd

from villes import VILLES


def distance_km(ville_a, ville_b):
    lat1, lon1 = map(math.radians, VILLES[ville_a])
    lat2, lon2 = map(math.radians, VILLES[ville_b])

    a = (
        math.sin((lat2 - lat1) / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        * math.sin((lon2 - lon1) / 2) ** 2
    )

    return 6371 * 2 * math.asin(math.sqrt(a))


def calculer_scores(profil, chemin_csv="entreprises.csv"):
    entreprises = pd.read_csv(chemin_csv)
    resultats = []

    for _, entreprise in entreprises.iterrows():
        demandees = entreprise["competences"].split(";")
        communes = set(profil["competences"]) & set(demandees)

        # Score des compétences
        s1 = len(communes) / len(demandees) if demandees else 0

        # Score du domaine
        s2 = int(profil["domaine"] == entreprise["domaine"])

        # Score de la distance
        km = distance_km(profil["ville"], entreprise["ville"])
        s3 = max(0, 1 - km / 300)

        # Score final
        score = (60 * s1 + 20 * s2 + 20 * s3) / 100

        lat, lon = VILLES[entreprise["ville"]]

        resultats.append({
            "Entreprise": entreprise["nom"],
            "Ville": entreprise["ville"],
            "Distance_km": round(km),
            "Communes": ", ".join(communes),
            "Score": round(score * 100),
            "lat": lat,
            "lon": lon
        })

    df = pd.DataFrame(resultats)

    return df.sort_values(
        "Score", ascending=False
    ).reset_index(drop=True)
