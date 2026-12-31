# Système de recommandation des stages — StageFinder

StageFinder est une application web développée avec Python et Streamlit. Elle aide les étudiants et les candidats à rechercher des entreprises susceptibles de proposer un stage en fonction de leur profil.

## Objectif

Analyser automatiquement un CV, identifier les compétences et le domaine du candidat, puis recommander les entreprises les plus proches de son profil afin de faciliter sa recherche de stage.

## Fonctionnalités

- Importation d'un CV au format PDF ou DOCX.
- Extraction et normalisation du texte du CV.
- Détection automatique des compétences, du domaine et de la ville.
- Possibilité de vérifier et modifier les informations détectées.
- Comparaison du profil avec les entreprises présentes dans le fichier de données.
- Classement des entreprises selon un score de compatibilité.
- Affichage des entreprises recommandées dans un tableau et sur une carte.

## Méthode de recommandation

Le système calcule un score final à partir de trois critères :

| Critère | Pondération | Description |
|---|---:|---|
| Compétences | 60 % | Compare les compétences du candidat avec celles indiquées pour l'entreprise. |
| Domaine | 20 % | Vérifie si le domaine du candidat correspond à celui de l'entreprise. |
| Distance | 20 % | Favorise les entreprises situées à proximité de la ville du candidat. |

Les entreprises sont ensuite triées par score décroissant. Le score représente une compatibilité calculée par le système ; il ne garantit pas qu'une entreprise propose actuellement un stage.

## Technologies utilisées

- Python
- Streamlit
- Pandas
- PyDeck
- pdfplumber
- python-docx

## Structure du projet

```text
StageFinder/
├── app.py
├── lecture_cv.py
├── profil.py
├── score.py
├── villes.py
├── entreprises.csv
├── requirements.txt
└── README.md
```

## Installation et lancement

1. Cloner le dépôt :

```bash
git clone https://github.com/Imrane-Drihmi/StageFinder.git
cd StageFinder
```

2. Installer les dépendances :

```bash
python -m pip install -r requirements.txt
```

3. Lancer l'application :

```bash
streamlit run app.py
```

4. Importer un CV PDF ou DOCX dans la barre latérale pour commencer.

## Données

Le fichier `entreprises.csv` contient un jeu de données d'exemple utilisé pour tester le système. Les entreprises et leurs informations doivent être vérifiées et actualisées avant toute utilisation réelle.

## Limites actuelles

La version actuelle recommande des entreprises à partir du jeu de données CSV fourni. Elle n'effectue pas encore une recherche automatique en temps réel sur Internet et ne confirme pas la disponibilité effective d'offres de stage.
