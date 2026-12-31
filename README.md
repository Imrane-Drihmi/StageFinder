# Système de recommandation des stages — StageFinder

StageFinder est une application web développée avec **Python** et **Streamlit**. Elle accompagne les étudiants et les candidats dans leur recherche de stage en analysant leur CV et en recommandant des entreprises dont les domaines et les compétences correspondent à leur profil.

## Objectif du projet

L'objectif est de faciliter la recherche de stage : le candidat importe son CV, le système extrait les informations utiles, construit un profil de compétences, puis compare ce profil aux entreprises enregistrées dans la base de données afin de proposer les correspondances les plus pertinentes.

## Fonctionnalités

- Importation d'un CV au format **PDF** ou **DOCX**.
- Extraction et normalisation du texte du CV.
- Détection automatique des compétences, du domaine professionnel et de la ville.
- Vérification et modification manuelle des informations détectées.
- Comparaison du profil avec les entreprises du fichier `entreprises.csv`.
- Classement des entreprises par score de compatibilité.
- Affichage de la ville, de la distance, des compétences communes et du score.
- Visualisation de la localisation des entreprises sur une carte.

## Comment fonctionne la recommandation ?

Le système compare le profil du candidat avec les informations de chaque entreprise. Le score final est calculé à partir de trois critères :

| Critère | Pondération | Explication |
|---|---:|---|
| Correspondance des compétences | 60 % | Mesure la part des compétences demandées par l'entreprise qui sont présentes dans le profil du candidat. |
| Correspondance du domaine | 20 % | Vérifie si le domaine sélectionné par le candidat correspond au domaine de l'entreprise. |
| Proximité géographique | 20 % | Favorise les entreprises situées à proximité de la ville du candidat. |

Les entreprises sont ensuite triées du score le plus élevé au plus faible. Le score indique une **compatibilité calculée**, et non une probabilité d'obtenir un stage.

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

4. Importer un CV PDF ou DOCX, vérifier les informations extraites et consulter les entreprises recommandées.

## Données et limites actuelles

Le fichier `entreprises.csv` contient les entreprises de démonstration utilisées par la version actuelle. Les recommandations sont donc limitées aux entreprises présentes dans ce fichier. Le projet ne réalise pas encore de recherche automatique en temps réel sur Internet et ne vérifie pas si une entreprise dispose actuellement d'une offre de stage. Il est nécessaire de contacter les entreprises pour confirmer les possibilités de stage.

## Auteur

Projet réalisé dans le cadre d'une formation en Intelligence Artificielle et Data Analysis.
